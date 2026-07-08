from enum import Enum


class OrgRole(str, Enum):
    org_admin = "org_admin"
    developer = "developer"
    qa_viewer = "qa_viewer"


class BuildPlatform(str, Enum):
    android = "android"
    ios = "ios"


class BuildStatus(str, Enum):
    accepted = "accepted"
    rejected = "rejected"
    queued = "queued"


class ScanStatus(str, Enum):
    clean = "clean"
    infected = "infected"
    skipped = "skipped"


class SignatureStatus(str, Enum):
    verified = "verified"
    missing = "missing"


class TestRunType(str, Enum):
    exploratory = "exploratory"
    scripted = "scripted"


class TestRunStatus(str, Enum):
    queued = "queued"
    provisioning = "provisioning"
    running = "running"
    completed = "completed"
    failed = "failed"


class FailureCategory(str, Enum):
    app_defect = "app_defect"
    test_script_error = "test_script_error"
    infra_error = "infra_error"


class ArtifactType(str, Enum):
    script_source = "script_source"
    step_report = "step_report"
    device_log = "device_log"
    appium_log = "appium_log"
    session_video = "session_video"
    screenshot = "screenshot"


class ExecutorBackend(str, Enum):
    local_simulator = "local_simulator"
    appium_docker = "appium_docker"
