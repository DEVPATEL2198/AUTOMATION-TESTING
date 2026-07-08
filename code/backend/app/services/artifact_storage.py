from hashlib import sha256
from pathlib import Path

from app.core.config import settings


def sanitize_filename(filename: str) -> str:
    cleaned = "".join(char if char.isalnum() or char in {"-", "_", "."} else "-" for char in filename)
    return cleaned.strip(".-") or "artifact.bin"


def persist_run_artifact(
    *,
    org_id: str,
    test_run_id: str,
    artifact_type: str,
    file_name: str,
    payload: bytes,
) -> tuple[str, int]:
    target_dir = settings.local_storage_root / "runs" / org_id / test_run_id / artifact_type
    target_dir.mkdir(parents=True, exist_ok=True)
    safe_name = sanitize_filename(file_name)
    target_file = target_dir / safe_name
    target_file.write_bytes(payload)
    return f"local://{target_file.resolve().as_posix()}", len(payload)


def hash_text_payload(payload: str) -> str:
    return sha256(payload.encode("utf-8")).hexdigest()


def guess_script_suffix(language: str) -> str:
    mapping = {
        "python": ".py",
        "javascript": ".js",
        "typescript": ".ts",
        "java": ".java",
        "ruby": ".rb",
    }
    return mapping.get(language.strip().lower(), ".txt")
