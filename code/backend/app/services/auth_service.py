import re
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    hash_token,
    verify_password,
)
from app.models.membership import OrganizationMembership
from app.models.organization import Organization
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.schemas.auth import LoginRequest, SignupRequest, TokenPairResponse, UserResponse
from app.services.audit_service import write_audit_log


class AuthError(Exception):
    """Raised for invalid auth flows."""


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "organization"


def _issue_tokens(db: Session, user: User) -> TokenPairResponse:
    access_token = create_access_token(user.id)
    refresh_token, refresh_hash = create_refresh_token(user.id)
    payload = decode_token(refresh_token)
    expires_at = datetime.fromtimestamp(payload["exp"], tz=timezone.utc)

    db.add(
        RefreshToken(
            user_id=user.id,
            token_hash=refresh_hash,
            expires_at=expires_at,
        )
    )
    db.flush()
    return TokenPairResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserResponse.model_validate(user),
    )


def signup(db: Session, payload: SignupRequest) -> TokenPairResponse:
    existing_user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if existing_user:
        raise AuthError("Email address is already registered.")

    slug_seed = _slugify(payload.org_name)
    slug = slug_seed
    counter = 2
    while db.scalar(select(Organization).where(Organization.slug == slug)):
        slug = f"{slug_seed}-{counter}"
        counter += 1

    organization = Organization(name=payload.org_name.strip(), slug=slug)
    user = User(email=payload.email.lower(), password_hash=hash_password(payload.password))
    db.add_all([organization, user])
    db.flush()

    membership = OrganizationMembership(
        org_id=organization.id,
        user_id=user.id,
        role="org_admin",
    )
    db.add(membership)
    write_audit_log(
        db,
        action="auth.signup",
        resource_type="organization",
        resource_id=organization.id,
        actor_user_id=user.id,
        org_id=organization.id,
        metadata={"email": user.email},
    )
    token_pair = _issue_tokens(db, user)
    db.commit()
    db.refresh(user)
    return token_pair


def login(db: Session, payload: LoginRequest) -> TokenPairResponse:
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if not user or not verify_password(payload.password, user.password_hash):
        raise AuthError("Invalid email or password.")
    if not user.is_active:
        raise AuthError("User is inactive.")

    token_pair = _issue_tokens(db, user)
    write_audit_log(
        db,
        action="auth.login",
        resource_type="user",
        resource_id=user.id,
        actor_user_id=user.id,
        metadata={"email": user.email},
    )
    db.commit()
    return token_pair


def rotate_refresh_token(db: Session, refresh_token: str) -> TokenPairResponse:
    payload = decode_token(refresh_token)
    if payload.get("type") != "refresh":
        raise AuthError("Token is not a refresh token.")

    token_record = db.scalar(select(RefreshToken).where(RefreshToken.token_hash == hash_token(refresh_token)))
    if token_record is None:
        raise AuthError("Refresh token is unknown.")
    if token_record.revoked_at is not None:
        raise AuthError("Refresh token has already been used.")
    if token_record.expires_at <= datetime.now(timezone.utc):
        raise AuthError("Refresh token has expired.")

    user = db.scalar(select(User).where(User.id == payload["sub"]))
    if user is None or not user.is_active:
        raise AuthError("User is not available.")

    token_pair = _issue_tokens(db, user)
    replacement = db.scalar(select(RefreshToken).where(RefreshToken.token_hash == hash_token(token_pair.refresh_token)))
    token_record.revoked_at = datetime.now(timezone.utc)
    token_record.replaced_by_token_id = replacement.id if replacement else None

    write_audit_log(
        db,
        action="auth.refresh",
        resource_type="user",
        resource_id=user.id,
        actor_user_id=user.id,
    )
    db.commit()
    return token_pair
