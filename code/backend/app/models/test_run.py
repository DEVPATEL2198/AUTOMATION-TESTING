from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, utcnow
from app.models.enums import ExecutorBackend, TestRunStatus, TestRunType


class TestRun(Base):
    __tablename__ = "test_runs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    org_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    build_id: Mapped[str] = mapped_column(ForeignKey("builds.id"), nullable=False, index=True)
    created_by_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
    run_type: Mapped[str] = mapped_column(String(32), nullable=False, default=TestRunType.scripted.value)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default=TestRunStatus.queued.value)
    executor_backend: Mapped[str] = mapped_column(
        String(32), nullable=False, default=ExecutorBackend.local_simulator.value
    )
    device_profile: Mapped[str] = mapped_column(String(120), nullable=False)
    platform_version: Mapped[str | None] = mapped_column(String(64), nullable=True)
    script_name: Mapped[str] = mapped_column(String(255), nullable=False)
    script_language: Mapped[str] = mapped_column(String(64), nullable=False)
    framework: Mapped[str] = mapped_column(String(64), nullable=False, default="appium")
    entry_command: Mapped[str] = mapped_column(Text, nullable=False)
    script_storage_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    script_checksum_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    timeout_seconds: Mapped[int] = mapped_column(nullable=False, default=1200)
    failure_category: Mapped[str | None] = mapped_column(String(32), nullable=True)
    failure_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    metadata_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    execution_summary_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    started_at: Mapped[DateTime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[DateTime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
