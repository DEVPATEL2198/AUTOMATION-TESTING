import json
from dataclasses import dataclass, field

from app.models.enums import FailureCategory, TestRunStatus

MINIMAL_PNG = bytes.fromhex(
    "89504E470D0A1A0A0000000D49484452000000010000000108060000001F15C489"
    "0000000D49444154789C6360000000020001E221BC330000000049454E44AE426082"
)


@dataclass(frozen=True)
class ExecutionArtifact:
    artifact_type: str
    file_name: str
    content_type: str
    payload: bytes
    metadata: dict = field(default_factory=dict)


@dataclass(frozen=True)
class ExecutionOutcome:
    final_status: str
    failure_category: str | None
    failure_message: str | None
    summary: dict
    artifacts: list[ExecutionArtifact]


class LocalSimulatorScriptedExecutor:
    """Simulates the Appium execution contract while the real infra is phased in."""

    def execute(
        self,
        *,
        build_package_name: str,
        entry_command: str,
        timeout_seconds: int,
        simulation_profile: dict,
    ) -> ExecutionOutcome:
        scenario = (simulation_profile.get("outcome") or "success").strip().lower()
        requested_duration_seconds = int(simulation_profile.get("requested_duration_seconds", 6))
        step_count = int(simulation_profile.get("step_count", 8))

        if requested_duration_seconds > timeout_seconds:
            scenario = "timeout"

        category_map = {
            "app_defect": FailureCategory.app_defect.value,
            "test_script_error": FailureCategory.test_script_error.value,
            "infra_error": FailureCategory.infra_error.value,
            "timeout": FailureCategory.infra_error.value,
        }
        final_status = TestRunStatus.completed.value if scenario == "success" else TestRunStatus.failed.value
        failure_message_map = {
            "app_defect": "The AUT crashed during the scripted test flow.",
            "test_script_error": "The scripted test failed because the test code or assertions were invalid.",
            "infra_error": "The emulator or Appium infrastructure failed during execution.",
            "timeout": f"The scripted run exceeded the hard timeout of {timeout_seconds} seconds.",
        }
        failure_category = category_map.get(scenario)
        failure_message = failure_message_map.get(scenario)

        step_report = {
            "build_package_name": build_package_name,
            "entry_command": entry_command,
            "requested_duration_seconds": requested_duration_seconds,
            "step_results": [
                {
                    "index": index + 1,
                    "name": f"Step {index + 1}",
                    "status": "passed" if scenario == "success" else "failed" if index == step_count - 1 else "passed",
                    "screenshot_file": "final-state.png",
                }
                for index in range(step_count)
            ],
        }
        device_log_lines = [
            "I/ActivityManager: Starting scripted test session",
            f"I/QualityForge: Executing {entry_command}",
        ]
        if failure_message:
            device_log_lines.append(f"E/QualityForge: {failure_message}")
        else:
            device_log_lines.append("I/QualityForge: Scripted run completed successfully")

        appium_log_lines = [
            "[Appium] Session created",
            f"[Appium] Entry command: {entry_command}",
            f"[Appium] Package: {build_package_name}",
        ]
        if failure_message:
            appium_log_lines.append(f"[Appium] Failure: {failure_message}")
        else:
            appium_log_lines.append("[Appium] Finished without failures")

        video_placeholder = (
            "Simulated screen recording placeholder.\n"
            "Replace this artifact with adb screenrecord output in the real executor.\n"
        ).encode("utf-8")

        summary = {
            "requested_duration_seconds": requested_duration_seconds,
            "step_count": step_count,
            "passed_steps": step_count if scenario == "success" else max(step_count - 1, 0),
            "failed_steps": 0 if scenario == "success" else 1,
            "simulated": True,
        }

        artifacts = [
            ExecutionArtifact(
                artifact_type="step_report",
                file_name="step-report.json",
                content_type="application/json",
                payload=json.dumps(step_report, indent=2).encode("utf-8"),
                metadata={"simulated": True, "step_count": step_count},
            ),
            ExecutionArtifact(
                artifact_type="device_log",
                file_name="logcat.txt",
                content_type="text/plain",
                payload="\n".join(device_log_lines).encode("utf-8"),
                metadata={"simulated": True},
            ),
            ExecutionArtifact(
                artifact_type="appium_log",
                file_name="appium.log",
                content_type="text/plain",
                payload="\n".join(appium_log_lines).encode("utf-8"),
                metadata={"simulated": True},
            ),
            ExecutionArtifact(
                artifact_type="session_video",
                file_name="session-video-placeholder.txt",
                content_type="text/plain",
                payload=video_placeholder,
                metadata={"simulated": True, "replacement": "adb screenrecord"},
            ),
            ExecutionArtifact(
                artifact_type="screenshot",
                file_name="final-state.png",
                content_type="image/png",
                payload=MINIMAL_PNG,
                metadata={"simulated": True},
            ),
        ]

        return ExecutionOutcome(
            final_status=final_status,
            failure_category=failure_category,
            failure_message=failure_message,
            summary=summary,
            artifacts=artifacts,
        )
