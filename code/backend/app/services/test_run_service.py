from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.build import Build
from app.models.base import utcnow
from app.models.enums import ExecutorBackend, TestRunStatus, TestRunType
from app.models.test_run import TestRun
from app.models.test_run_artifact import TestRunArtifact
from app.models.test_run_event import TestRunEvent
from app.schemas.test_run import (
    ScriptedTestRunCreateRequest,
    TestRunArtifactResponse,
    TestRunEventResponse,
    TestRunResponse,
)
from app.services.artifact_storage import guess_script_suffix, hash_text_payload, persist_run_artifact
from app.services.audit_service import write_audit_log
from app.services.scripted_executor import LocalSimulatorScriptedExecutor


class TestRunError(Exception):
    """Raised for invalid test-run orchestration requests."""


@dataclass(frozen=True)
class RunSnapshot:
    run: TestRun
    artifacts: list[TestRunArtifact]
    events: list[TestRunEvent]


def _append_event(
    db: Session,
    *,
    org_id: str,
    test_run_id: str,
    status: str,
    message: str,
    payload: dict | None = None,
) -> TestRunEvent:
    event = TestRunEvent(
        org_id=org_id,
        test_run_id=test_run_id,
        status=status,
        message=message,
        payload_json=payload or {},
    )
    db.add(event)
    db.flush()
    return event


def _get_build_for_org(db: Session, *, org_id: str, build_id: str) -> Build:
    build = db.scalar(select(Build).where(Build.id == build_id, Build.org_id == org_id))
    if build is None:
        raise TestRunError("Build was not found for this organization.")
    return build


def _get_test_run_for_org(db: Session, *, org_id: str, test_run_id: str) -> TestRun:
    test_run = db.scalar(select(TestRun).where(TestRun.id == test_run_id, TestRun.org_id == org_id))
    if test_run is None:
        raise TestRunError("Test run was not found for this organization.")
    return test_run


def _create_artifact_record(
    db: Session,
    *,
    org_id: str,
    test_run_id: str,
    artifact_type: str,
    file_name: str,
    content_type: str,
    payload: bytes,
    metadata: dict | None = None,
) -> TestRunArtifact:
    storage_url, byte_size = persist_run_artifact(
        org_id=org_id,
        test_run_id=test_run_id,
        artifact_type=artifact_type,
        file_name=file_name,
        payload=payload,
    )
    artifact = TestRunArtifact(
        org_id=org_id,
        test_run_id=test_run_id,
        artifact_type=artifact_type,
        file_name=file_name,
        content_type=content_type,
        storage_url=storage_url,
        byte_size=byte_size,
        metadata_json=metadata or {},
    )
    db.add(artifact)
    db.flush()
    return artifact


def _snapshot_test_run(db: Session, *, test_run: TestRun) -> RunSnapshot:
    artifacts = list(
        db.scalars(
            select(TestRunArtifact)
            .where(TestRunArtifact.test_run_id == test_run.id)
            .order_by(TestRunArtifact.created_at.asc())
        )
    )
    events = list(
        db.scalars(
            select(TestRunEvent).where(TestRunEvent.test_run_id == test_run.id).order_by(TestRunEvent.created_at.asc())
        )
    )
    return RunSnapshot(run=test_run, artifacts=artifacts, events=events)


def _to_response(snapshot: RunSnapshot) -> TestRunResponse:
    return TestRunResponse(
        id=snapshot.run.id,
        org_id=snapshot.run.org_id,
        build_id=snapshot.run.build_id,
        run_type=snapshot.run.run_type,
        status=snapshot.run.status,
        executor_backend=snapshot.run.executor_backend,
        device_profile=snapshot.run.device_profile,
        platform_version=snapshot.run.platform_version,
        script_name=snapshot.run.script_name,
        script_language=snapshot.run.script_language,
        framework=snapshot.run.framework,
        entry_command=snapshot.run.entry_command,
        timeout_seconds=snapshot.run.timeout_seconds,
        failure_category=snapshot.run.failure_category,
        failure_message=snapshot.run.failure_message,
        execution_summary_json=snapshot.run.execution_summary_json or {},
        created_at=snapshot.run.created_at,
        started_at=snapshot.run.started_at,
        completed_at=snapshot.run.completed_at,
        artifacts=[
            TestRunArtifactResponse(
                id=artifact.id,
                artifact_type=artifact.artifact_type,
                file_name=artifact.file_name,
                content_type=artifact.content_type,
                storage_url=artifact.storage_url,
                byte_size=artifact.byte_size,
                metadata_json=artifact.metadata_json or {},
                created_at=artifact.created_at,
            )
            for artifact in snapshot.artifacts
        ],
        events=[
            TestRunEventResponse(
                id=event.id,
                status=event.status,
                message=event.message,
                payload_json=event.payload_json or {},
                created_at=event.created_at,
            )
            for event in snapshot.events
        ],
    )


def _get_scripted_executor(executor_backend: str) -> LocalSimulatorScriptedExecutor:
    if executor_backend == ExecutorBackend.local_simulator.value:
        return LocalSimulatorScriptedExecutor()
    raise TestRunError(
        "The requested executor backend is not available in this environment yet. "
        "Use local_simulator for now or wire a real Appium worker next."
    )


def create_scripted_test_run(
    db: Session,
    *,
    org_id: str,
    build_id: str,
    user_id: str,
    payload: ScriptedTestRunCreateRequest,
) -> TestRunResponse:
    build = _get_build_for_org(db, org_id=org_id, build_id=build_id)
    if build.status != "accepted":
        raise TestRunError("Only accepted builds can be queued for scripted execution.")
    if build.platform != "android":
        raise TestRunError("Phase 2 currently supports Android scripted execution only.")

    timeout_seconds = min(payload.timeout_seconds, settings.max_run_timeout_seconds)
    test_run = TestRun(
        org_id=org_id,
        build_id=build_id,
        created_by_user_id=user_id,
        run_type=TestRunType.scripted.value,
        status=TestRunStatus.queued.value,
        executor_backend=payload.executor_backend or settings.default_executor_backend,
        device_profile=payload.device_profile,
        platform_version=payload.platform_version,
        script_name=payload.script_name,
        script_language=payload.script_language,
        framework=payload.framework,
        entry_command=payload.entry_command,
        timeout_seconds=timeout_seconds,
        metadata_json={
            "capabilities": payload.capabilities,
            "simulation_profile": payload.simulation_profile,
        },
        execution_summary_json={"queued_via": "api"},
    )
    db.add(test_run)
    db.flush()

    _append_event(
        db,
        org_id=org_id,
        test_run_id=test_run.id,
        status=TestRunStatus.queued.value,
        message="Scripted test run queued.",
        payload={"executor_backend": test_run.executor_backend},
    )
    script_suffix = guess_script_suffix(payload.script_language)
    script_storage = _create_artifact_record(
        db,
        org_id=org_id,
        test_run_id=test_run.id,
        artifact_type="script_source",
        file_name=f"script{script_suffix}",
        content_type="text/plain",
        payload=payload.script_source.encode("utf-8"),
        metadata={"language": payload.script_language, "framework": payload.framework},
    )
    test_run.script_storage_url = script_storage.storage_url
    test_run.script_checksum_sha256 = hash_text_payload(payload.script_source)

    write_audit_log(
        db,
        action="test_run.scripted.queued",
        resource_type="test_run",
        resource_id=test_run.id,
        actor_user_id=user_id,
        org_id=org_id,
        metadata={"build_id": build_id, "executor_backend": test_run.executor_backend},
    )
    db.commit()

    if settings.inline_execution:
        return execute_scripted_test_run(db, org_id=org_id, test_run_id=test_run.id, actor_user_id=user_id)

    db.refresh(test_run)
    return _to_response(_snapshot_test_run(db, test_run=test_run))


def execute_scripted_test_run(
    db: Session,
    *,
    org_id: str,
    test_run_id: str,
    actor_user_id: str | None = None,
) -> TestRunResponse:
    test_run = _get_test_run_for_org(db, org_id=org_id, test_run_id=test_run_id)
    build = _get_build_for_org(db, org_id=org_id, build_id=test_run.build_id)

    if test_run.status not in {TestRunStatus.queued.value, TestRunStatus.failed.value}:
        raise TestRunError("This test run is not eligible for execution.")

    test_run.status = TestRunStatus.provisioning.value
    test_run.started_at = test_run.started_at or utcnow()
    _append_event(
        db,
        org_id=org_id,
        test_run_id=test_run.id,
        status=TestRunStatus.provisioning.value,
        message="Provisioning emulator and Appium session.",
        payload={"device_profile": test_run.device_profile},
    )

    test_run.status = TestRunStatus.running.value
    _append_event(
        db,
        org_id=org_id,
        test_run_id=test_run.id,
        status=TestRunStatus.running.value,
        message="Executing scripted test steps.",
        payload={"entry_command": test_run.entry_command},
    )

    executor = _get_scripted_executor(test_run.executor_backend)
    outcome = executor.execute(
        build_package_name=build.package_name,
        entry_command=test_run.entry_command,
        timeout_seconds=test_run.timeout_seconds,
        simulation_profile=(test_run.metadata_json or {}).get("simulation_profile", {}),
    )

    for artifact in outcome.artifacts:
        _create_artifact_record(
            db,
            org_id=org_id,
            test_run_id=test_run.id,
            artifact_type=artifact.artifact_type,
            file_name=artifact.file_name,
            content_type=artifact.content_type,
            payload=artifact.payload,
            metadata=artifact.metadata,
        )

    test_run.status = outcome.final_status
    test_run.failure_category = outcome.failure_category
    test_run.failure_message = outcome.failure_message
    test_run.execution_summary_json = outcome.summary
    test_run.completed_at = utcnow()

    terminal_message = "Scripted run completed successfully."
    if outcome.final_status == TestRunStatus.failed.value:
        terminal_message = outcome.failure_message or "Scripted run failed."

    _append_event(
        db,
        org_id=org_id,
        test_run_id=test_run.id,
        status=test_run.status,
        message=terminal_message,
        payload={"failure_category": test_run.failure_category},
    )
    write_audit_log(
        db,
        action="test_run.scripted.executed",
        resource_type="test_run",
        resource_id=test_run.id,
        actor_user_id=actor_user_id,
        org_id=org_id,
        metadata={"status": test_run.status, "failure_category": test_run.failure_category},
    )
    db.commit()
    db.refresh(test_run)
    return _to_response(_snapshot_test_run(db, test_run=test_run))


def list_build_test_runs(db: Session, *, org_id: str, build_id: str) -> list[TestRunResponse]:
    _get_build_for_org(db, org_id=org_id, build_id=build_id)
    test_runs = list(
        db.scalars(
            select(TestRun)
            .where(TestRun.org_id == org_id, TestRun.build_id == build_id)
            .order_by(TestRun.created_at.desc())
        )
    )
    return [_to_response(_snapshot_test_run(db, test_run=test_run)) for test_run in test_runs]


def get_test_run_detail(db: Session, *, org_id: str, test_run_id: str) -> TestRunResponse:
    test_run = _get_test_run_for_org(db, org_id=org_id, test_run_id=test_run_id)
    return _to_response(_snapshot_test_run(db, test_run=test_run))
