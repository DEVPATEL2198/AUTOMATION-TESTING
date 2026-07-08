from enum import Enum


class OrgRole(str, Enum):
    org_admin = "org_admin"
    developer = "developer"
    qa_viewer = "qa_viewer"


class BuildPlatform(str, Enum):
    android = "android"
    ios = "ios"


class BuildStatus(str, Enum):
    accepted = "accepted"
    rejected = "rejected"
    queued = "queued"


class ScanStatus(str, Enum):
    clean = "clean"
    infected = "infected"
    skipped = "skipped"


class SignatureStatus(str, Enum):
    verified = "verified"
    missing = "missing"
