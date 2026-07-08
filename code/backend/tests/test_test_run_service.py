from datetime import datetime, timedelta, timezone
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.models.base import Base
from app.models.build import Build
from app.models.membership import OrganizationMembership
from app.models.organization import Organization
from app.models.user import User
from app.schemas.test_run import ScriptedTestRunCreateRequest
from app.services.test_run_service import create_scripted_test_run


def _seed_org_with_build(db: Session) -> tuple[Organization, User, Build]:
    organization = Organization(name="Forge Labs", slug="forge-labs")
    user = User(email="dev@example.com", password_hash="hashed")
    db.add_all([organization, user])
    db.flush()
    db.add(OrganizationMembership(org_id=organization.id, user_id=user.id, role="developer"))

    build = Build(
        org_id=organization.id,
        created_by_user_id=user.id,
        platform="android",
        package_name="com.example.app",
        version_name="1.0.0",
        version_code="1",
        status="accepted",
        file_name="sample.apk",
        storage_url="local://builds/sample.apk",
        checksum_sha256="abc123",
        permissions_json=["android.permission.INTERNET"],
        manifest_json={"manifest_present": True},
        scan_status="clean",
        signature_status="verified",
        created_at=datetime.now(timezone.utc) - timedelta(minutes=5),
    )
    db.add(build)
    db.commit()
    db.refresh(organization)
    db.refresh(user)
    db.refresh(build)
    return organization, user, build


def _session_factory() -> sessionmaker[Session]:
    engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, class_=Session, autoflush=False, autocommit=False)


def test_scripted_run_completes_and_persists_phase2_artifacts(monkeypatch, tmp_path):
    monkeypatch.setenv("QF_LOCAL_STORAGE_ROOT", str(tmp_path))
    session_factory = _session_factory()

    with session_factory() as db:
        organization, user, build = _seed_org_with_build(db)
        response = create_scripted_test_run(
            db,
            org_id=organization.id,
            build_id=build.id,
            user_id=user.id,
            payload=ScriptedTestRunCreateRequest(
                script_name="smoke.py",
                script_language="python",
                framework="appium",
                entry_command="pytest tests/smoke.py",
                script_source="def test_login():\n    assert True\n",
                simulation_profile={"outcome": "success", "step_count": 5},
            ),
        )

        assert response.status == "completed"
        assert response.failure_category is None
        assert len(response.artifacts) >= 5
        assert [event.status for event in response.events] == ["queued", "provisioning", "running", "completed"]
        persisted_files = list(Path(tmp_path).rglob("*"))
        assert any(path.name == "step-report.json" for path in persisted_files)
        assert any(path.name == "final-state.png" for path in persisted_files)


def test_scripted_run_maps_failures_to_exact_supported_categories(monkeypatch, tmp_path):
    monkeypatch.setenv("QF_LOCAL_STORAGE_ROOT", str(tmp_path))
    session_factory = _session_factory()
    expected = {
        "app_defect": "app_defect",
        "test_script_error": "test_script_error",
        "infra_error": "infra_error",
    }

    with session_factory() as db:
        organization, user, build = _seed_org_with_build(db)
        for outcome, expected_category in expected.items():
            response = create_scripted_test_run(
                db,
                org_id=organization.id,
                build_id=build.id,
                user_id=user.id,
                payload=ScriptedTestRunCreateRequest(
                    script_name=f"{outcome}.py",
                    script_language="python",
                    framework="appium",
                    entry_command="pytest tests/script.py",
                    script_source="def test_flow():\n    assert False\n",
                    simulation_profile={"outcome": outcome, "step_count": 4},
                ),
            )

            assert response.status == "failed"
            assert response.failure_category == expected_category


def test_scripted_run_timeout_is_categorized_as_infra_error(monkeypatch, tmp_path):
    monkeypatch.setenv("QF_LOCAL_STORAGE_ROOT", str(tmp_path))
    session_factory = _session_factory()

    with session_factory() as db:
        organization, user, build = _seed_org_with_build(db)
        response = create_scripted_test_run(
            db,
            org_id=organization.id,
            build_id=build.id,
            user_id=user.id,
            payload=ScriptedTestRunCreateRequest(
                script_name="timeout.py",
                script_language="python",
                framework="appium",
                entry_command="pytest tests/timeout.py",
                script_source="def test_hang():\n    pass\n",
                timeout_seconds=45,
                simulation_profile={"outcome": "success", "requested_duration_seconds": 999},
            ),
        )

        assert response.status == "failed"
        assert response.failure_category == "infra_error"
        assert "timeout" in (response.failure_message or "").lower()
