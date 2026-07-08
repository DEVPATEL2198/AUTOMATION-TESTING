from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session, sessionmaker

from app.models.base import Base
from app.models.membership import OrganizationMembership
from app.models.organization import Organization
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.schemas.auth import SignupRequest
from app.services.auth_service import signup


def test_signup_persists_org_membership_and_refresh_token():
    engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, class_=Session, autoflush=False, autocommit=False)

    with session_factory() as db:
        token_pair = signup(
            db,
            SignupRequest(
                org_name="Forge Labs",
                email="admin@example.com",
                password="correct horse battery staple",
            ),
        )

        assert token_pair.access_token
        assert token_pair.refresh_token
        assert db.scalar(select(func.count()).select_from(User)) == 1
        assert db.scalar(select(func.count()).select_from(Organization)) == 1
        assert db.scalar(select(func.count()).select_from(OrganizationMembership)) == 1
        assert db.scalar(select(func.count()).select_from(RefreshToken)) == 1
