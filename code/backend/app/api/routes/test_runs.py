from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_org_role
from app.db.session import get_db
from app.models.user import User
from app.schemas.test_run import ScriptedTestRunCreateRequest, TestRunResponse
from app.services.test_run_service import (
    TestRunError,
    create_scripted_test_run,
    get_test_run_detail,
    list_build_test_runs,
)

router = APIRouter(tags=["test-runs"])


@router.post(
    "/organizations/{org_id}/builds/{build_id}/test-runs/scripted",
    response_model=TestRunResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_scripted_run_endpoint(
    org_id: str,
    build_id: str,
    payload: ScriptedTestRunCreateRequest,
    user: User = Depends(get_current_user),
    _: object = Depends(require_org_role("org_admin", "developer")),
    db: Session = Depends(get_db),
) -> TestRunResponse:
    try:
        return create_scripted_test_run(
            db,
            org_id=org_id,
            build_id=build_id,
            user_id=user.id,
            payload=payload,
        )
    except TestRunError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.get("/organizations/{org_id}/builds/{build_id}/test-runs", response_model=list[TestRunResponse])
def list_build_runs_endpoint(
    org_id: str,
    build_id: str,
    _: object = Depends(require_org_role("org_admin", "developer", "qa_viewer")),
    db: Session = Depends(get_db),
) -> list[TestRunResponse]:
    try:
        return list_build_test_runs(db, org_id=org_id, build_id=build_id)
    except TestRunError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.get("/organizations/{org_id}/test-runs/{test_run_id}", response_model=TestRunResponse)
def get_test_run_endpoint(
    org_id: str,
    test_run_id: str,
    _: object = Depends(require_org_role("org_admin", "developer", "qa_viewer")),
    db: Session = Depends(get_db),
) -> TestRunResponse:
    try:
        return get_test_run_detail(db, org_id=org_id, test_run_id=test_run_id)
    except TestRunError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
