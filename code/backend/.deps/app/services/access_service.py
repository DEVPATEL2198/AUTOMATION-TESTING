from app.models.enums import OrgRole


class AccessDeniedError(Exception):
    """Raised when a user attempts cross-tenant access or violates RBAC."""


def assert_same_org(requested_org_id: str, member_org_id: str) -> None:
    if requested_org_id != member_org_id:
        raise AccessDeniedError("Cross-organization access is forbidden.")


def assert_role(role: str, allowed_roles: set[str]) -> None:
    if role not in allowed_roles:
        raise AccessDeniedError("You do not have permission for this action.")


def can_upload_build(role: str) -> bool:
    return role in {OrgRole.org_admin.value, OrgRole.developer.value}
