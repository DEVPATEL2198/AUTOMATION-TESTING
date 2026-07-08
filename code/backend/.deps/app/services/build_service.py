import io
import plistlib
import re
import zipfile
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from uuid import uuid4

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.build import Build
from app.models.enums import BuildPlatform, BuildStatus, ScanStatus, SignatureStatus
from app.services.audit_service import write_audit_log

EICAR_MARKER = b"EICAR-STANDARD-ANTIVIRUS-TEST-FILE"


class BuildValidationError(Exception):
    """Raised when a mobile build fails intake validation."""


@dataclass(frozen=True)
class BuildInspection:
    platform: str
    package_name: str
    version_name: str
    version_code: str | None
    permissions: list[str]
    manifest: dict
    checksum_sha256: str
    scan_status: str
    signature_status: str


def _guess_package_name(filename: str) -> str:
    base = Path(filename).stem.strip().lower()
    base = re.sub(r"[^a-z0-9]+", ".", base).strip(".")
    return base or f"unknown.{uuid4().hex[:8]}"


def _extract_android_permissions(manifest_bytes: bytes) -> list[str]:
    decoded = manifest_bytes.decode("utf-8", errors="ignore")
    return sorted(set(re.findall(r'uses-permission[^>]*android:name="([^"]+)"', decoded)))


def inspect_build(filename: str, payload: bytes) -> BuildInspection:
    if not filename:
        raise BuildValidationError("Uploaded file must have a filename.")
    if len(payload) == 0:
        raise BuildValidationError("Uploaded file is empty.")
    if len(payload) > settings.file_size_limit_mb * 1024 * 1024:
        raise BuildValidationError("Uploaded file exceeds the configured size limit.")
    if EICAR_MARKER in payload:
        raise BuildValidationError("Malware scan failed for the uploaded file.")

    suffix = Path(filename).suffix.lower()
    checksum = sha256(payload).hexdigest()

    try:
        archive = zipfile.ZipFile(io.BytesIO(payload))
    except zipfile.BadZipFile as exc:
        raise BuildValidationError("Uploaded mobile build is not a valid archive.") from exc

    names = archive.namelist()

    if suffix == ".apk":
        if "AndroidManifest.xml" not in names:
            raise BuildValidationError("APK is missing AndroidManifest.xml.")
        manifest_bytes = archive.read("AndroidManifest.xml")
        signature_ok = any(
            name.startswith("META-INF/") and name.upper().endswith((".RSA", ".DSA", ".EC"))
            for name in names
        )
        if not signature_ok:
            raise BuildValidationError("APK is missing signature marker files.")

        permissions = _extract_android_permissions(manifest_bytes)
        return BuildInspection(
            platform=BuildPlatform.android.value,
            package_name=_guess_package_name(filename),
            version_name="unknown",
            version_code=None,
            permissions=permissions,
            manifest={
                "manifest_present": True,
                "manifest_format": "binary_or_text_axml",
                "entries": len(names),
            },
            checksum_sha256=checksum,
            scan_status=ScanStatus.clean.value,
            signature_status=SignatureStatus.verified.value,
        )

    if suffix == ".ipa":
        plist_paths = [name for name in names if name.startswith("Payload/") and name.endswith(".app/Info.plist")]
        if not plist_paths:
            raise BuildValidationError("IPA is missing Info.plist inside Payload/*.app.")
        plist_data = plistlib.loads(archive.read(plist_paths[0]))
        signature_ok = any(
            "_CodeSignature/CodeResources" in name or name.endswith("embedded.mobileprovision")
            for name in names
        )
        if not signature_ok:
            raise BuildValidationError("IPA is missing code signature artifacts.")

        return BuildInspection(
            platform=BuildPlatform.ios.value,
            package_name=plist_data.get("CFBundleIdentifier") or _guess_package_name(filename),
            version_name=plist_data.get("CFBundleShortVersionString", "unknown"),
            version_code=str(plist_data.get("CFBundleVersion")) if plist_data.get("CFBundleVersion") else None,
            permissions=[],
            manifest={
                "bundle_name": plist_data.get("CFBundleName"),
                "minimum_os_version": plist_data.get("MinimumOSVersion"),
                "entries": len(names),
            },
            checksum_sha256=checksum,
            scan_status=ScanStatus.clean.value,
            signature_status=SignatureStatus.verified.value,
        )

    raise BuildValidationError("Only .apk and .ipa uploads are supported.")


def _persist_file(org_id: str, build_id: str, filename: str, payload: bytes) -> str:
    target_dir = settings.local_storage_root / "uploads" / org_id / build_id
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / filename
    target_file.write_bytes(payload)
    return target_file.resolve().as_posix()


def create_build_record(
    db: Session,
    *,
    org_id: str,
    user_id: str,
    filename: str,
    payload: bytes,
) -> Build:
    inspection = inspect_build(filename, payload)
    build_id = str(uuid4())
    storage_path = _persist_file(org_id, build_id, filename, payload)

    build = Build(
        id=build_id,
        org_id=org_id,
        created_by_user_id=user_id,
        platform=inspection.platform,
        package_name=inspection.package_name,
        version_name=inspection.version_name,
        version_code=inspection.version_code,
        status=BuildStatus.accepted.value,
        file_name=filename,
        storage_url=f"local://{storage_path}",
        checksum_sha256=inspection.checksum_sha256,
        permissions_json=inspection.permissions,
        manifest_json=inspection.manifest,
        scan_status=inspection.scan_status,
        signature_status=inspection.signature_status,
    )
    db.add(build)
    write_audit_log(
        db,
        action="build.upload.accepted",
        resource_type="build",
        resource_id=build.id,
        actor_user_id=user_id,
        org_id=org_id,
        metadata={
            "platform": build.platform,
            "file_name": filename,
            "checksum_sha256": build.checksum_sha256,
        },
    )
    db.commit()
    db.refresh(build)
    return build
