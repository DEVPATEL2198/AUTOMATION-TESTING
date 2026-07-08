# QualityForge AI

QualityForge AI is an AI-powered automated mobile app testing platform for multi-tenant engineering teams. This repository currently covers the first two milestones from the master prompt:

- auth, organizations, and RBAC
- tenant-safe build upload and validation
- append-only audit logging
- scripted test-run orchestration
- local execution simulation with artifact persistence
- a clean path toward emulator orchestration, Appium execution, AI exploration, and reporting

## Current Scope

This initial scaffold intentionally prioritizes the backend because the product brief explicitly says not to polish the frontend before the test-execution pipeline is real.

- `backend/`: FastAPI application, data model, auth flows, upload validation, and tests
- `frontend/`: reserved for the React + Tailwind dashboard in a later phase
- `infra/`: local Docker Compose stack for PostgreSQL, Redis, MinIO, ClamAV, and the API
- `docs/`: architecture notes and PostgreSQL row-level security guidance

## Phase Order

1. Auth + org/RBAC + build upload/validation
2. Emulator orchestration + scripted Appium execution
3. AI exploratory testing agent
4. Bug reporting + notifications
5. Dashboard + exports
6. Static analysis integration

## Local Backend Commands

```powershell
cd backend
python -m pip install -e .[dev]
pytest
uvicorn app.main:app --reload
```

## Notes

- The current upload pipeline stores validated binaries on local disk for development. The storage abstraction is intentionally shaped so it can move to MinIO or S3 without rewriting the API layer.
- APK validation starts with structural checks, signature presence checks, manifest presence checks, hashing, and malware-gate enforcement. Deep manifest parsing can be upgraded later with Android-specific tooling such as `apkanalyzer` or `androguard`.
- Phase 2 adds scripted test-run APIs and artifact storage. In this environment, `local_simulator` is the active execution backend; it persists realistic placeholder artifacts while the real Docker/Appium executor is wired in next.
- PostgreSQL row-level security is documented in `docs/architecture.md` and `docs/postgres-rls.sql`.
