from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, utcnow
from app.models.enums import BuildPlatform, BuildStatus, ScanStatus, SignatureStatus


class Build(Base):
    __tablename__ = "builds"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    org_id: Mapped[str] = mapped_column(ForeignKey("organizations.id"), nullable=False, index=True)
    created_by_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    platform: Mapped[str] = mapped_column(String(16), nullable=False, default=BuildPlatform.android.value)
    package_name: Mapped[str] = mapped_column(String(255), nullable=False)
    version_name: Mapped[str] = mapped_column(String(64), nullable=False)
    version_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default=BuildStatus.accepted.value)
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_url: Mapped[str] = mapped_column(String(512), nullable=False)
    checksum_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    permissions_json: Mapped[list] = mapped_column(JSON, nullable=False, default=list)
    manifest_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    scan_status: Mapped[str] = mapped_column(String(32), nullable=False, default=ScanStatus.clean.value)
    signature_status: Mapped[str] = mapped_column(
        String(32), nullable=False, default=SignatureStatus.verified.value
    )
    rejected_reason: Mapped[str | None] = mapped_column(String(512), nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)
