from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_org_role
from app.db.session import get_db
from app.models.user import User
from app.schemas.build import BuildResponse
from app.services.build_service import BuildValidationError, create_build_record

router = APIRouter(prefix="/organizations/{org_id}/builds", tags=["builds"])


@router.post("", response_model=BuildResponse, status_code=status.HTTP_201_CREATED)
async def upload_build(
    org_id: str,
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    _: object = Depends(require_org_role("org_admin", "developer")),
    db: Session = Depends(get_db),
) -> BuildResponse:
    payload = await file.read()
    try:
        build = create_build_record(
            db,
            org_id=org_id,
            user_id=user.id,
            filename=file.filename or "",
            payload=payload,
        )
    except BuildValidationError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    return BuildResponse(
        id=build.id,
        org_id=build.org_id,
        platform=build.platform,
        package_name=build.package_name,
        version_name=build.version_name,
        version_code=build.version_code,
        status=build.status,
        file_name=build.file_name,
        storage_url=build.storage_url,
        checksum_sha256=build.checksum_sha256,
        scan_status=build.scan_status,
        signature_status=build.signature_status,
        created_at=build.created_at,
    )
