# Architecture Notes

## Why FastAPI

The product brief allows either NestJS or FastAPI. This scaffold uses FastAPI because the current environment already has a working Python runtime, while Docker is unavailable and Node package execution is partially restricted by PowerShell policy. That lets us start the highest-value backend work immediately without deviating from the core system design.

## Module Boundaries

- `auth`: signup, login, refresh rotation, password hashing, JWT issuance
- `organizations`: membership lookup, org context selection, role enforcement
- `builds`: secure binary intake, quarantine, validation, malware gate, metadata extraction
- `audit`: append-only activity trail
- `orchestrator`:
  Phase 2 now includes scripted-run records, lifecycle transitions, artifact persistence, and a swappable executor interface
- `explorer`:
  reserved for Appium + UIAutomator2 autonomous crawling
- `scripted-tests`:
  Phase 2 now accepts developer-supplied test code through the API and runs it through the `local_simulator` executor contract
- `notifications`:
  reserved for bug alert fan-out

## Tenant Isolation Strategy

Phase 1 enforces tenant isolation in two layers:

1. API and service-layer membership checks prevent cross-org access.
2. PostgreSQL row-level security policies are prepared so production queries are scoped even when an application bug slips through.

At runtime, the API should set a session-local tenant variable before queries:

```sql
select set_config('app.current_org_id', :org_id, true);
```

RLS policies then compare the row `org_id` to `current_setting('app.current_org_id', true)`.

## Build Intake Pipeline

1. Receive upload
2. Enforce max size
3. Run malware gate before further processing
4. Inspect ZIP structure
5. Verify required platform artifacts and signature markers
6. Extract basic metadata
7. Persist accepted binary to object storage
8. Write audit log

Rejected files are never scheduled downstream.

## Phase 2 Notes

Phase 2 is implemented with an execution abstraction:

- `local_simulator`: active in this environment and used by the tests
- `appium_docker`: reserved for the real Android emulator + Appium worker

This keeps the orchestration API, DB records, and artifact model stable while the real infrastructure adapter is wired in.

## Immediate Next Backend Milestones

- replace the local simulator with a real Appium Docker executor
- swap local storage URLs for MinIO presigned object storage
- add Celery + Redis worker service for true async execution
- add rolling `adb screenrecord` capture and clipped failure-video extraction
- produce the first end-to-end bug report artifact from a sample buggy APK
