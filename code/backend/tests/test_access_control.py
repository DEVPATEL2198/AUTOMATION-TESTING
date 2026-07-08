import pytest

from app.models.enums import OrgRole
from app.services.access_service import AccessDeniedError, assert_role, assert_same_org, can_upload_build


def test_cross_org_access_is_denied():
    with pytest.raises(AccessDeniedError, match="Cross-organization"):
        assert_same_org("org-a", "org-b")


def test_qa_viewer_cannot_upload_builds():
    assert can_upload_build(OrgRole.qa_viewer.value) is False


def test_only_expected_roles_pass_rbac_check():
    assert_role(OrgRole.org_admin.value, {OrgRole.org_admin.value, OrgRole.developer.value})

    with pytest.raises(AccessDeniedError, match="permission"):
        assert_role(OrgRole.qa_viewer.value, {OrgRole.org_admin.value, OrgRole.developer.value})
