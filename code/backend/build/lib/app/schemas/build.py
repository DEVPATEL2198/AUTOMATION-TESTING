from datetime import datetime

from pydantic import BaseModel


class BuildResponse(BaseModel):
    id: str
    org_id: str
    platform: str
    package_name: str
    version_name: str
    version_code: str | None
    status: str
    file_name: str
    storage_url: str
    checksum_sha256: str
    scan_status: str
    signature_status: str
    created_at: datetime
