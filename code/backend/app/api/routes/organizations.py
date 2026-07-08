from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.membership import OrganizationMembership
from app.models.organization import Organization
from app.models.user import User
from app.schemas.organization import OrganizationSummary

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.get("/me", response_model=list[OrganizationSummary])
def my_organizations(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[OrganizationSummary]:
    rows = db.execute(
        select(Organization, OrganizationMembership.role).join(
            OrganizationMembership, OrganizationMembership.org_id == Organization.id
        ).where(OrganizationMembership.user_id == user.id)
    ).all()

    return [
        OrganizationSummary(
            id=organization.id,
            name=organization.name,
            slug=organization.slug,
            role=role,
            created_at=organization.created_at if isinstance(organization.created_at, datetime) else datetime.utcnow(),
        )
        for organization, role in rows
    ]
