from datetime import datetime

from pydantic import BaseModel, Field


class ScriptedTestRunCreateRequest(BaseModel):
    script_name: str = Field(min_length=1, max_length=255)
    script_language: str = Field(min_length=2, max_length=64)
    framework: str = Field(default="appium", min_length=2, max_length=64)
    entry_command: str = Field(min_length=3, max_length=400)
    script_source: str = Field(min_length=1, max_length=500_000)
    capabilities: dict = Field(default_factory=dict)
    device_profile: str = Field(default="android-emulator-api-34", min_length=3, max_length=120)
    platform_version: str | None = Field(default="14")
    timeout_seconds: int = Field(default=1200, ge=30, le=7200)
    executor_backend: str = Field(default="local_simulator", min_length=3, max_length=64)
    simulation_profile: dict = Field(default_factory=dict)


class TestRunArtifactResponse(BaseModel):
    id: str
    artifact_type: str
    file_name: str
    content_type: str
    storage_url: str
    byte_size: int
    metadata_json: dict
    created_at: datetime


class TestRunEventResponse(BaseModel):
    id: str
    status: str
    message: str
    payload_json: dict
    created_at: datetime


class TestRunResponse(BaseModel):
    id: str
    org_id: str
    build_id: str
    run_type: str
    status: str
    executor_backend: str
    device_profile: str
    platform_version: str | None
    script_name: str
    script_language: str
    framework: str
    entry_command: str
    timeout_seconds: int
    failure_category: str | None
    failure_message: str | None
    execution_summary_json: dict
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    artifacts: list[TestRunArtifactResponse] = Field(default_factory=list)
    events: list[TestRunEventResponse] = Field(default_factory=list)
