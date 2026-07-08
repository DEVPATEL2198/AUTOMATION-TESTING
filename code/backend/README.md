# Backend

Current backend scope:

- JWT auth with refresh token rotation
- organizations and RBAC
- append-only audit logs
- secure mobile-build upload validation
- testable tenant isolation primitives
- scripted test-run orchestration
- artifact persistence for step reports, logs, screenshots, and session placeholders

The next backend increment should replace the local simulator with a real Appium/emulator worker while keeping the orchestration API and DB schema stable.
