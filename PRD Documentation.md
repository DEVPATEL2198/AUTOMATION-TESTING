# Product Requirements Document
# DeviceForge Cloud — Cloud-Based Real Device Testing Platform

*(Replace "DeviceForge Cloud" throughout with your final product name.)*

---

## 1. Document Information

| Field | Detail |
|---|---|
| **Product Name** | DeviceForge Cloud |
| **Document Version** | 1.0 |
| **Author** | Product Management Team |
| **Date** | July 7, 2026 |
| **Status** | Draft — Ready for Stakeholder Review |
| **Stakeholders** | VP of Product, Engineering Leadership, QA Leadership, DevOps/Infrastructure Lead, UI/UX Lead, Security & Compliance Officer, Customer Success Lead, Sales & GTM Lead, Finance/Billing Owner |
| **Distribution** | Engineering, QA, DevOps, UI/UX, Business/GTM, Executive Sponsors |

### Revision History

| Version | Date | Author | Summary of Changes |
|---|---|---|---|
| 0.1 | — | Product Team | Initial draft outline |
| 1.0 | July 7, 2026 | Product Team | Full PRD covering all functional, non-functional, and business requirements for MVP and roadmap |

---

## 2. Executive Summary

Mobile application quality is judged on real hardware, in real network conditions, under real operating system behavior — not on emulators. Yet real Android and iOS devices are expensive, fragmented across manufacturers/OS versions/screen sizes, and operationally painful to provision, secure, and share across a team. Today, engineering organizations either buy device labs no one maintains, rely on emulators that miss real-world defects (GPU rendering, sensor behavior, carrier network quirks, OEM customizations), or pay for third-party device clouds (BrowserStack, Sauce Labs, AWS Device Farm) that are effective but costly at scale and offer limited customization for org-specific compliance, private device fleets, or on-premises deployment needs.

**DeviceForge Cloud** solves this by providing a cloud-hosted, browser-accessible fleet of real Android and iOS devices that developers, QA engineers, and automation pipelines can reserve, stream, control, and run tests against — with APK/IPA upload, live interactive testing, and CI/CD-integrated automated test execution, all wrapped in enterprise-grade security, RBAC, and reporting.

**Business opportunity:** The global mobile app testing / device cloud market is large and still growing as mobile release cadence accelerates and CI/CD adoption becomes standard practice. Existing leaders are effective but priced for enterprise budgets, leaving a gap for a platform that offers a leaner core (real device streaming + automation) with transparent pricing, hybrid/private-fleet options, and modern DX (developer experience) — including tight IDE and CI plugin support.

**Market need:** Every organization building a mobile app needs device coverage testing before release. Currently this need is met by (a) internal device labs (high maintenance overhead, low utilization, no remote access), (b) emulators/simulators (fast but not representative of production conditions), or (c) existing SaaS device clouds (representative and remote-accessible, but expensive and sometimes lacking flexibility for private device pools or granular org controls).

**Expected impact:** DeviceForge Cloud reduces the time-to-detect device-specific defects, shortens release cycles by parallelizing automated test execution across many real devices simultaneously, reduces the fixed cost of maintaining physical device labs, and gives QA and developer teams a single system of record for device test activity, audit, and reporting.

---

## 3. Vision Statement

**Long-term vision:** To become the default remote real-device testing layer for every mobile release pipeline — as fundamental to mobile CI/CD as source control is to code.

**Mission:** Give every developer and QA engineer, regardless of team size or budget, instant access to real, secure, well-maintained mobile devices so that no app ships with a device-specific defect that could have been caught pre-release.

**Product philosophy:**
- **Real devices, not approximations.** Emulators are a complement, never a substitute, for pre-release validation.
- **Access should be instant.** A developer should go from "I have an APK" to "I'm interacting with it on a real Pixel 8" in under 60 seconds.
- **Automation-first, but human-friendly.** Every capability exposed to a CI pipeline via API must also be usable manually through the UI.
- **Security and isolation are non-negotiable.** Every device session is wiped, isolated, and auditable.
- **Transparent operations.** Customers can see device health, queue status, and utilization — no black box.

**Success criteria:** DeviceForge Cloud is successful when engineering teams treat a "DeviceForge run" as a standard, trusted gate in their release process — the same way they trust unit test coverage today — and when device-specific production incidents measurably decline for adopting teams.

---

## 4. Problem Statement

### Current industry challenges
1. **Device fragmentation.** Android alone spans hundreds of OEMs, chipsets, screen densities, and OS/skin combinations (Samsung One UI, Xiaomi MIUI/HyperOS, stock Android, etc.). iOS fragmentation is smaller but still meaningful across device generations and iOS versions.
2. **Physical lab overhead.** Maintaining an internal device lab requires procurement, OS updates, charging/cable management, physical security, and dedicated staff time — a fixed cost that scales poorly with team growth.
3. **Low utilization.** Physical devices sitting on a shelf are used a fraction of the working day; teams under-invest in coverage because ROI feels low.
4. **CI/CD gap.** Emulator-based CI is fast but does not catch camera, sensor, GPU-rendering, thermal-throttling, real-network, or OEM-specific defects.
5. **Remote/distributed teams.** Post-pandemic distributed engineering teams cannot physically share a device lab; remote access to real hardware is now a baseline expectation, not a luxury.
6. **Existing SaaS device clouds are costly at scale** and often bill per-parallel-session in ways that make broad device-matrix testing expensive for startups and mid-market companies.

### Existing pain points
- QA engineers spend hours manually reproducing bugs on specific devices they don't have physical access to.
- Developers cannot verify a fix works on the exact device a bug report references.
- Automation engineers must maintain fragile Appium/Espresso/XCUITest device-farm configuration themselves if self-hosting.
- Enterprises need audit trails (who tested what, on which device, when) for compliance — often absent or bolted on.
- Startups need low-cost, pay-as-you-go access without annual contracts.

### Why current solutions are insufficient
Physical labs don't scale and don't serve distributed teams. Emulators are fast and cheap but not representative enough for release sign-off. Existing device clouds solve the core problem well but are priced and packaged for enterprise budgets, are sometimes rigid about private device pools (e.g., testing against a device with a company-specific certificate or a device an enterprise physically owns), and can be a black box in terms of infrastructure transparency (queueing behavior, device health, real-time capacity).

---

## 5. Product Overview

DeviceForge Cloud is a browser-accessible and API-accessible platform that provides:

1. **A managed fleet of real Android and iOS devices**, racked in secure data centers, kept updated, monitored for health, and made available for remote reservation.
2. **Live interactive device sessions** — a developer or QA engineer reserves a device, and within seconds gets a low-latency video stream of the real device screen with full touch/gesture/keyboard input relay, exactly as if the device were in their hand.
3. **App upload and installation** — APK (Android) and IPA (iOS, where provisioning allows) files can be uploaded via UI, drag-and-drop, CLI, or API, and are installed onto the reserved device automatically.
4. **Automated test execution** — integration with Appium, Espresso, XCUITest, and Robot Framework lets automation engineers point existing test suites at DeviceForge Cloud's device grid via a standard WebDriver-compatible endpoint, running suites in parallel across many devices.
5. **Reporting and diagnostics** — every session (manual or automated) produces a video recording, device logs (logcat/syslog), network logs (HAR), performance metrics (CPU, memory, FPS, battery, network throughput), and (for automated runs) a structured pass/fail report with screenshots per step.
6. **Organization and access management** — organizations create teams, invite members, assign roles, and manage billing centrally; every action is attributable and auditable.
7. **CI/CD integration** — first-class plugins/actions for Jenkins, GitHub Actions, GitLab CI, CircleCI, and Bitrise, plus a documented REST API and CLI for any other pipeline.

### Core functionality
- Device catalog & real-time availability
- Reservation & queueing engine
- Low-latency device streaming (video + input) via WebRTC
- APK/IPA upload, validation, and installation pipeline
- Manual ("live") testing sessions
- Automated test session orchestration (Appium/WebDriver-compatible grid)
- Test reporting, video/log capture, and analytics dashboards
- Organization, team, and role-based access management
- Billing & usage metering
- Notification system (email, in-app, webhook, push)
- Admin console for platform operators (internal) to manage device fleet health

### Major modules
1. Authentication & Identity
2. Organization & User Management
3. Device Inventory & Fleet Management
4. Device Reservation & Session Orchestration
5. Live Streaming & Remote Control
6. App Upload & Installation
7. Test Automation Grid (WebDriver/Appium compatibility layer)
8. Reporting & Analytics
9. Billing & Subscription Management
10. Notifications
11. Audit Logging & Compliance
12. Admin/Operator Dashboard (internal tool for device fleet operations)

### Product workflow (high level)
1. User signs up / is invited to an organization.
2. User uploads an APK/IPA (or references one from a previous upload / CI artifact).
3. User browses the device catalog, filters by OS version/manufacturer/screen size, and reserves a device (manual) or defines a device matrix (automated).
4. For manual testing: the platform provisions the device, installs the app, and opens a live streaming session in the browser.
5. For automated testing: the platform spins up parallel sessions across the requested device matrix, executes the provided test suite against each via the WebDriver-compatible endpoint, and streams live progress.
6. On session completion, the platform finalizes the recording, logs, and (for automated runs) the structured report, and notifies the user.
7. The user reviews results in the dashboard, shares reports with teammates, or exports data via API for further analysis.

### User experience
The experience is designed around **speed to first interaction** (sub-60-second device access), **clarity of device state** (never leave a user wondering if a device is provisioning, busy, or broken), and **zero local setup** for manual testing (everything runs in the browser). Automation users interact primarily through CLI/API and CI plugins, with the web UI serving as the system of record for results.

---

## 6. Goals

### Business Goals
- Reach a sustainable, usage-based revenue model with clear gross margin per device-minute consumed.
- Acquire startups and mid-market companies as primary early adopters via transparent, self-serve pricing (no mandatory annual contract for entry tiers).
- Establish enterprise logos through private device fleet and compliance (SOC 2, ISO 27001-track) capabilities within 12–18 months of GA.
- Achieve device fleet utilization above industry-typical thresholds to protect unit economics (target: >45% average utilization per device within 6 months of a device's onboarding).

### Product Goals
- Deliver sub-60-second time from "reserve" to "interactive session" for at least 95% of manual sessions.
- Support a device catalog spanning at least 150 distinct Android models and 40 distinct iOS device/OS combinations at GA.
- Provide a WebDriver-compatible automation endpoint that works with unmodified existing Appium test suites (no vendor-specific SDK required for basic usage).
- Provide session recordings and logs for 100% of sessions, retained per configurable retention policy.

### Technical Goals
- Achieve p95 video stream latency under 150ms for live sessions within supported network conditions.
- Design the device orchestration layer to horizontally scale across multiple data center regions.
- Ensure device session isolation such that no data (app data, clipboard, files) persists between sessions on the same physical device.
- Maintain platform API uptime of 99.9% (see NFR section for full SLA detail).

### User Goals
- "I can find and start testing on the exact device I need in under a minute."
- "I can reproduce a customer-reported bug on the exact device model without owning it."
- "I can run my existing Appium suite against 50 real devices in parallel without rewriting it."
- "I can see, for every test run, exactly what happened — video, logs, and a clear pass/fail report."
- "I can control who on my team can access billing, invite members, or delete devices from a session."

---

## 7. Success Metrics (KPIs)

| Metric | Definition | Target (Year 1 post-GA) |
|---|---|---|
| User growth | Net new active organizations per month | 15% MoM growth |
| Device utilization | Average % of device-hours consumed vs. available device-hours | ≥45% |
| API latency | p95 latency for core reservation/session APIs | <300ms |
| Test execution time overhead | Platform orchestration overhead vs. raw test execution time | <10% overhead |
| Session success rate | % of sessions that start successfully without infrastructure failure | ≥99% |
| Crash rate (platform) | Streaming/session client crashes per 1,000 sessions | <2 |
| Customer retention | Logo retention rate, quarterly | ≥90% |
| Net Revenue Retention | Revenue retention including expansion, quarterly | ≥110% |
| Monthly Recurring Revenue (MRR) | Total recurring subscription + usage revenue per month | Growth target set per finance model |
| Time to first session | Time from signup to first completed device session | <10 minutes median |
| Device queue wait time | Median wait time when no device is immediately free | <90 seconds |
| Automated test parallelism | Median number of concurrent device sessions per automated run | Track and grow quarter over quarter |

---

## 8. Scope

### In Scope (MVP)
- Real Android device catalog with live streaming and remote control.
- Real iOS device catalog with live streaming and remote control (subject to Apple provisioning constraints — see Assumptions).
- APK upload, validation, and installation.
- IPA upload and installation for enrolled/provisioned devices.
- Manual (live/interactive) testing sessions.
- Appium-compatible automated testing grid for Android; XCUITest-compatible grid for iOS.
- Session recording (video), device log capture, and basic performance metrics (CPU, memory, network).
- Organization, team, and user management with role-based access control.
- Reservation queueing system with real-time device availability.
- REST API and CLI for upload, reservation, and automated session orchestration.
- Basic reporting dashboard (session history, pass/fail summary, video/log access).
- Email and in-app notifications.
- Usage-based billing with monthly invoicing and a self-serve payment method.
- Audit log of all security-relevant actions (login, role changes, device access, billing changes).

### Out of Scope (MVP)
- On-premises/private cloud deployment of the platform itself (device streaming infrastructure remains DeviceForge-hosted at MVP).
- Native desktop application (MVP is browser + CLI/API only).
- Visual regression testing / AI-based visual diffing.
- Cross-browser (desktop browser) testing — this product is scoped to native mobile app testing only at MVP; mobile web via device browser is supported as a byproduct of real-device access but is not a dedicated tested workflow.
- Marketplace for third-party test scripts or plugins.
- White-labeling / reseller program.
- SLA-backed dedicated device reservations (long-term device leasing) — planned for a later phase.

### Future Scope
- AI-assisted test generation and self-healing test scripts.
- Visual regression and AI-based screenshot diffing.
- Private/dedicated device fleets physically owned by an enterprise customer, managed through the platform ("Bring Your Own Device Fleet").
- On-premises/VPC-deployed orchestration layer for regulated enterprises.
- Native performance profiling suite (flame graphs, memory leak detection) beyond baseline metrics.
- Marketplace of community/third-party test integrations.
- Expanded device categories: tablets, foldables, wearables (Wear OS/watchOS), and Android TV/Google TV.

---
## 9. Target Users

### Persona 1: Individual Developer ("Solo Dev Dana")
- **Goals:** Verify a feature or bug fix works correctly on specific real devices before merging or releasing; avoid buying personal test devices.
- **Pain Points:** Limited budget; owns only 1–2 physical phones; emulator behavior often diverges from real devices (camera, push notifications, biometrics).
- **Daily Workflow:** Builds an APK locally or via CI, wants to quickly sanity-check it on 2–3 device/OS combinations before pushing to the team.
- **Needs:** Fast, cheap, pay-as-you-go access; no long onboarding; simple drag-and-drop APK upload.
- **Challenges:** Cannot justify enterprise-tier pricing; needs a frictionless free trial or low-cost entry tier.

### Persona 2: QA Engineer ("QA Priya")
- **Goals:** Execute manual and semi-automated test cases across the organization's supported device matrix before each release; reproduce customer-reported device-specific bugs.
- **Pain Points:** Physical device labs are shared, often uncharged, and physically located in an office she may not always work from; reproducing a bug requires the *exact* device/OS combination the customer has.
- **Daily Workflow:** Reviews a release test plan, reserves a set of devices matching the required matrix, executes manual test cases while recording, files bugs with video evidence attached.
- **Needs:** Reliable device catalog search/filter, session recording, easy bug-report export with logs/video attached.
- **Challenges:** Needs confidence that recordings/logs are complete and reliable evidence for engineering.

### Persona 3: Startup Team ("Startup Squad")
- **Goals:** Ship fast with a small team while maintaining reasonable device coverage; avoid fixed infrastructure costs.
- **Pain Points:** No dedicated QA function; developers wear multiple hats; budget-constrained.
- **Daily Workflow:** A developer or founder runs a quick manual pass on flagship devices before each release; may run a small automated smoke suite in CI.
- **Needs:** Low-friction team invites, transparent usage-based billing, generous free/trial tier, minimal setup.
- **Challenges:** Cannot invest engineering time in complex automation infrastructure; needs sensible defaults.

### Persona 4: Enterprise Team ("Enterprise Co.")
- **Goals:** Standardize device testing across many product teams; enforce compliance, audit, and access control; integrate with existing enterprise SSO and ticketing systems.
- **Pain Points:** Needs centralized billing and org-wide device policy; needs audit trails for regulatory/compliance reasons (e.g., financial services, healthcare apps); needs SSO/SAML integration.
- **Daily Workflow:** Central platform team manages device allocation and budget across dozens of product squads; security team reviews audit logs periodically.
- **Needs:** RBAC with fine-grained permissions, SSO/SAML, SCIM provisioning, dedicated support, data residency options, SOC 2 report.
- **Challenges:** Long procurement/security review cycles; needs contractual SLAs.

### Persona 5: DevOps Engineer ("DevOps Deepak")
- **Goals:** Integrate device testing into CI/CD pipelines with minimal maintenance overhead; ensure pipeline reliability and predictable execution time.
- **Pain Points:** Self-hosted Appium grids are fragile, require constant device/driver maintenance, and don't scale elastically with pipeline load.
- **Daily Workflow:** Maintains Jenkins/GitHub Actions pipelines; configures device matrix definitions as code; monitors pipeline failures related to infrastructure vs. actual app defects.
- **Needs:** Stable API/CLI, clear distinction between infra failures and test failures, webhook-based status updates, Infrastructure-as-Code-friendly configuration (YAML/JSON device matrix definitions).
- **Challenges:** Needs high concurrency limits and predictable queueing behavior to avoid pipeline flakiness.

### Persona 6: Test Automation Engineer ("Automation Alex")
- **Goals:** Maintain a robust, fast, parallelized automated test suite (Appium/Espresso/XCUITest) that runs against real devices as part of nightly and pre-release pipelines.
- **Pain Points:** Vendor lock-in to proprietary test frameworks; flaky infrastructure causing false failures; slow feedback loops when devices queue.
- **Daily Workflow:** Writes and maintains WebDriver-based test scripts; monitors execution dashboards for flaky tests; triages failures by watching session video replays.
- **Needs:** Full WebDriver/Appium protocol compatibility, parallel execution at scale, detailed per-step reporting with screenshots, stable device driver versions.
- **Challenges:** Needs assurance that test failures reflect real app defects, not platform instability.

---

## 10. User Stories

Each story includes **Priority** (P0 = MVP-blocking, P1 = high-value post-MVP, P2 = nice-to-have) and **Acceptance Criteria (AC)**.

### Authentication & Account
1. As a **new user**, I want to sign up with email/password or SSO so that I can create an account quickly. *(P0)* — AC: Account created within 3 steps; verification email sent; SSO (Google/Microsoft) available at signup.
2. As a **user**, I want to enable two-factor authentication so that my account is protected. *(P0)* — AC: TOTP-based 2FA can be enabled/disabled from account settings; enforced login requires valid 2FA code.
3. As an **enterprise admin**, I want SAML SSO so that my org can enforce identity provider login. *(P1)* — AC: SAML metadata upload; just-in-time user provisioning on first SSO login.
4. As a **user**, I want to reset my password via email so that I can regain access if I forget it. *(P0)* — AC: Reset link expires in 30 minutes; single use.

### Organization & Team Management
5. As an **org admin**, I want to invite team members by email so that they can join my organization. *(P0)* — AC: Invite email sent; invite expires in 7 days; role pre-assigned at invite time.
6. As an **org admin**, I want to assign roles to team members so that access is properly scoped. *(P0)* — AC: Role changes take effect immediately; audit log entry created.
7. As an **org admin**, I want to remove a team member so that they lose access immediately. *(P0)* — AC: All active sessions for the removed user are terminated within 60 seconds.
8. As an **org admin**, I want to create sub-teams/projects so that device usage and billing can be tracked per project. *(P1)* — AC: Devices/sessions can be tagged to a project; reports filterable by project.
9. As an **enterprise admin**, I want SCIM provisioning so that user lifecycle is automated from our identity provider. *(P2)* — AC: User creation/deactivation via SCIM reflected within 5 minutes.

### Device Catalog & Reservation
10. As a **developer**, I want to search/filter the device catalog by OS version, manufacturer, and screen size so that I can find the right device quickly. *(P0)* — AC: Filters apply in <500ms; results show real-time availability status.
11. As a **developer**, I want to see real-time device availability (free/busy/queued) so that I can decide whether to wait or pick another device. *(P0)* — AC: Status updates within 5 seconds of a state change.
12. As a **developer**, I want to reserve a device for a fixed session duration so that I have guaranteed access. *(P0)* — AC: Reservation confirmed or queued within 2 seconds of request.
13. As a **developer**, I want to join a queue for a busy device and be notified when it's available so that I don't have to keep checking manually. *(P0)* — AC: Notification (in-app + email) sent within 10 seconds of device becoming free.
14. As a **QA engineer**, I want to extend an active session so that I don't lose my testing progress if I need more time. *(P1)* — AC: Extension allowed if no queued user is waiting; otherwise a warning is shown.
15. As a **developer**, I want to favorite/pin frequently used devices so that I can access them faster next time. *(P2)* — AC: Pinned devices appear at the top of the catalog view.

### APK/IPA Upload & Installation
16. As a **developer**, I want to upload an APK via drag-and-drop so that I can quickly test it. *(P0)* — AC: Upload progress shown; file validated (signature, manifest) before install is offered.
17. As a **developer**, I want to upload an IPA so that I can test my iOS app on a real device. *(P0)* — AC: Provisioning profile/UDID compatibility checked before install; clear error if device not eligible.
18. As a **developer**, I want the platform to reject invalid or corrupted app files so that I don't waste a device session on a broken install. *(P0)* — AC: Validation completes before device provisioning begins; clear error message with reason.
19. As a **CI pipeline**, I want to upload a build artifact via API/CLI so that automated pipelines can reference it without manual UI interaction. *(P0)* — AC: Upload returns a unique build ID usable in subsequent API calls.
20. As a **developer**, I want to see a history of previously uploaded builds so that I can re-install an older version for regression testing. *(P1)* — AC: Build history retained per configurable retention policy (default 90 days).

### Live/Manual Testing
21. As a **QA engineer**, I want to interact with a real device via a low-latency video stream so that I can manually test the app as if holding the device. *(P0)* — AC: p95 input-to-screen-update latency <150ms under supported network conditions.
22. As a **QA engineer**, I want to rotate the device orientation remotely so that I can test both portrait and landscape layouts. *(P0)* — AC: Rotation reflected in stream within 1 second.
23. As a **QA engineer**, I want to simulate GPS location changes so that I can test location-based features. *(P1)* — AC: Location change reflected in the app within 5 seconds.
24. As a **QA engineer**, I want to simulate network conditions (3G, offline, high latency) so that I can test app resilience. *(P1)* — AC: At least 4 preset network profiles available; custom profile configuration available.
25. As a **QA engineer**, I want to record my session automatically so that I have evidence to attach to bug reports. *(P0)* — AC: Recording starts automatically at session start; available for download/share within 2 minutes of session end.
26. As a **QA engineer**, I want to capture device logs (logcat/syslog) during my session so that I can diagnose crashes. *(P0)* — AC: Logs downloadable as a single file; searchable within the UI.
27. As a **QA engineer**, I want to take manual screenshots during a live session so that I can document specific UI states. *(P1)* — AC: Screenshot saved instantly and attachable to a report/bug ticket.
28. As a **developer**, I want to install multiple apps in the same session so that I can test app-to-app interactions (e.g., deep links, share sheets). *(P1)* — AC: Up to 5 apps installable per session without restarting the session.
29. As a **QA engineer**, I want to share a live session link with a teammate so that we can pair-test together. *(P2)* — AC: Shared viewer sees the same stream in near real-time (view-only unless granted control).

### Automated Testing
30. As an **automation engineer**, I want to point my existing Appium test suite at DeviceForge Cloud's endpoint so that I don't have to rewrite my tests. *(P0)* — AC: Standard Appium capabilities (`platformName`, `deviceName`, `app`, etc.) work without a proprietary SDK.
31. As an **automation engineer**, I want to run tests in parallel across a defined device matrix so that a full regression suite completes quickly. *(P0)* — AC: Configurable parallelism up to the org's plan limit; queueing applied gracefully when limit exceeded.
32. As an **automation engineer**, I want a structured pass/fail report with per-step screenshots so that I can triage failures quickly. *(P0)* — AC: Report generated within 60 seconds of suite completion; exportable as JSON/HTML.
33. As a **DevOps engineer**, I want a CLI/CI plugin (GitHub Actions, Jenkins, GitLab CI) so that device testing integrates into existing pipelines with minimal configuration. *(P0)* — AC: Plugin available in respective marketplaces; setup takes <15 minutes following documentation.
34. As a **DevOps engineer**, I want the pipeline to distinguish infrastructure failures (device offline, provisioning timeout) from genuine test failures so that flaky infra doesn't block releases incorrectly. *(P0)* — AC: Failure reason field clearly categorized as `infra_error` vs. `test_failure` vs. `test_error`.
35. As an **automation engineer**, I want to define a device matrix as a YAML/JSON config so that it can be version-controlled alongside my test code. *(P1)* — AC: Config schema documented; validated at submission time with clear errors.
36. As an **automation engineer**, I want automatic retry of tests that fail due to infrastructure errors (not app defects) so that flaky infra doesn't produce false negatives. *(P1)* — AC: Retry attempted once by default, configurable up to 3; retries logged distinctly from original run.

### Reporting & Analytics
37. As a **QA lead**, I want a dashboard showing pass/fail trends over time so that I can track release quality. *(P0)* — AC: Dashboard filterable by date range, project, and device.
38. As an **engineering manager**, I want to see device utilization and queue wait times so that I can decide whether to upgrade our plan. *(P1)* — AC: Utilization chart updated daily; wait time percentile chart available.
39. As a **user**, I want to export a session report as PDF so that I can share it outside the platform. *(P1)* — AC: PDF includes video link/thumbnail, logs summary, and pass/fail status.
40. As an **org admin**, I want to see usage broken down by team/project so that I can allocate internal costs. *(P1)* — AC: Usage report exportable as CSV, filterable by project tag.

### Billing
41. As an **org admin**, I want to view my current usage against my plan limits so that I can avoid unexpected charges. *(P0)* — AC: Real-time usage meter visible in billing dashboard; threshold alert at 80%/100% of plan allotment.
42. As an **org admin**, I want to add/update a payment method so that billing continues uninterrupted. *(P0)* — AC: Payment method update takes effect before next billing cycle; PCI-compliant payment handling (no card data stored directly by DeviceForge).
43. As an **org admin**, I want to download past invoices so that I can process them for accounting. *(P0)* — AC: Invoices available as PDF for at least 24 months of history.
44. As an **org admin**, I want to set a monthly usage cap so that spend doesn't exceed a defined limit. *(P1)* — AC: Sessions blocked (with clear notice) once cap is reached, unless overridden.

### Notifications
45. As a **user**, I want an email/in-app notification when my queued device becomes available so that I don't miss my turn. *(P0)* — AC: Notification delivered within 10 seconds of device availability.
46. As a **DevOps engineer**, I want a webhook fired on test suite completion so that I can trigger downstream pipeline steps automatically. *(P0)* — AC: Webhook payload includes suite ID, pass/fail summary, and report URL.
47. As a **user**, I want to configure notification preferences (channel, frequency) so that I only receive relevant alerts. *(P1)* — AC: Preferences persist per user; unsubscribe link honored immediately.

### Admin/Operations
48. As a **platform operator**, I want to see real-time device health (battery, temperature, connectivity) so that I can proactively pull failing devices from rotation. *(P0)* — AC: Health status refreshed every 30 seconds; automatic flag when a device fails health checks 3 times consecutively.
49. As a **platform operator**, I want to remotely reboot or reset a device so that I can recover it without physical access. *(P0)* — AC: Reset completes and device returns to catalog within 3 minutes.
50. As a **platform operator**, I want an audit log of all administrative actions so that operational changes are traceable. *(P0)* — AC: Audit log entries are immutable and retained for at least 12 months.
51. As a **security officer**, I want an audit log of all user-level security-relevant actions (login, role change, billing change) so that I can support compliance reviews. *(P0)* — AC: Exportable as CSV; filterable by user, action type, and date range.
52. As a **platform operator**, I want to schedule maintenance windows for specific devices so that OS updates don't disrupt active sessions unexpectedly. *(P1)* — AC: Devices in maintenance mode are hidden from the catalog and existing sessions are given a grace-period warning.

---

## 11. Use Cases

### UC-1: Reserve and Use a Device for Manual Testing
- **Actor:** QA Engineer
- **Trigger:** User clicks "Reserve" on an available device in the catalog.
- **Preconditions:** User is authenticated; organization has available quota/plan capacity; device is online and healthy.
- **Main Flow:**
  1. User selects device filters and finds target device.
  2. User clicks "Reserve," optionally selecting session duration.
  3. System allocates the device, provisions a clean session environment, and opens the live streaming view.
  4. User uploads an APK (or selects a previously uploaded build) and the system installs it.
  5. User interacts with the device via the stream; session is recorded automatically.
  6. User ends the session manually or it times out at the reserved duration.
  7. System finalizes recording/logs and returns the device to the available pool after a wipe cycle.
- **Alternate Flow:** Device is busy — user is placed in a queue and notified when available (see UC-2).
- **Exception Flow:** Device fails to provision (hardware/software fault) — system automatically reassigns an equivalent device if available, or notifies the user of the failure with a retry option; failed device is flagged for operator review.
- **Post Conditions:** Session artifacts (video, logs) are stored and associated with the user/org; device is wiped and returned to the pool.

### UC-2: Queue for a Busy Device
- **Actor:** Developer
- **Trigger:** User attempts to reserve a device that is currently occupied.
- **Preconditions:** User is authenticated; device exists in catalog.
- **Main Flow:**
  1. System detects the device is busy and offers to add the user to a queue.
  2. User confirms and is shown estimated wait time.
  3. When the device becomes free, system reserves it for the front-of-queue user and sends a notification.
  4. User has a grace period (default 3 minutes) to claim the session before it passes to the next queued user.
- **Alternate Flow:** User declines to queue and instead selects a different available device.
- **Exception Flow:** User does not claim the session within the grace period — device is offered to the next queued user; original user is notified they missed their turn.
- **Post Conditions:** Queue position updated for all remaining users; notifications sent accordingly.

### UC-3: Run an Automated Test Suite Across a Device Matrix
- **Actor:** Automation Engineer / CI Pipeline
- **Trigger:** CI pipeline step invokes the DeviceForge CLI/API with a test suite and device matrix configuration.
- **Preconditions:** Valid API token; device matrix devices exist and are within plan limits; build artifact already uploaded or provided as part of the request.
- **Main Flow:**
  1. Pipeline submits a test run request specifying build ID, device matrix, and test suite location/parameters.
  2. System validates the request and begins provisioning sessions across the requested devices, respecting the org's parallelism limit.
  3. For each device, the system installs the build and executes the test suite via the WebDriver-compatible endpoint.
  4. System streams real-time progress (pass/fail per device) to the dashboard and via webhook.
  5. On completion of all devices, the system compiles a consolidated report and notifies the pipeline via webhook/exit code.
- **Alternate Flow:** Requested parallelism exceeds available devices — excess sessions are queued and executed as capacity frees up, within a configurable maximum wait time.
- **Exception Flow:** A device fails during test execution due to infrastructure error (not test failure) — system automatically retries on an equivalent device (if auto-retry is enabled) and marks the original attempt as `infra_error` in the report.
- **Post Conditions:** Consolidated report, per-device logs/videos, and webhook notification are available; CI pipeline receives a machine-readable pass/fail exit status.

### UC-4: Organization Admin Manages Team Access
- **Actor:** Organization Admin
- **Trigger:** Admin needs to onboard a new team member or adjust existing access.
- **Preconditions:** Admin is authenticated with `org_admin` role.
- **Main Flow:**
  1. Admin navigates to Team Management and invites a user by email with an assigned role.
  2. Invitee receives an email, accepts, and creates/links their account.
  3. Admin can subsequently modify the user's role or remove them.
- **Alternate Flow:** Admin bulk-invites via CSV upload.
- **Exception Flow:** Invitee's email is already associated with another organization — system prompts to either request access to this org as an additional member (if the platform supports multi-org membership) or informs the admin the invite cannot be completed.
- **Post Conditions:** Audit log entry created for invite, role assignment, and any subsequent changes.

### UC-5: Review Test Results and Export a Report
- **Actor:** QA Lead / Engineering Manager
- **Trigger:** A test run (manual or automated) has completed.
- **Preconditions:** User has at least `viewer` role and access to the relevant project.
- **Main Flow:**
  1. User navigates to the Reports dashboard and selects a completed run.
  2. User reviews pass/fail summary, per-device breakdown, video recordings, and logs.
  3. User exports the report as PDF/CSV or shares a direct link with a teammate.
- **Alternate Flow:** User filters historical reports by date range, device, or project before selecting one.
- **Exception Flow:** Requested report has exceeded the org's data retention window and is no longer available — system displays a clear message indicating the retention policy and expiration date.
- **Post Conditions:** Export action is logged in the audit trail if it includes sensitive data (per compliance configuration).

## 12. Functional Requirements

Each requirement below follows: Description, Inputs, Outputs, Business Rules, Validation Rules, Error Handling, Dependencies, Priority.

### 12.1 Authentication
- **Description:** Users authenticate via email/password, Google/Microsoft OAuth, or enterprise SAML SSO. Sessions use short-lived JWT access tokens with refresh tokens.
- **Inputs:** Email, password, OAuth provider token, or SAML assertion.
- **Outputs:** Access token (15-min expiry), refresh token (30-day expiry, revocable), user session record.
- **Business Rules:** Passwords must meet complexity requirements (min 10 chars, mixed case, number/symbol). 2FA can be organization-enforced. SSO-only organizations may disable password login entirely.
- **Validation Rules:** Email format validated; password checked against a breached-password list (e.g., HaveIBeenPwned k-anonymity API) at signup and password change.
- **Error Handling:** Generic "invalid credentials" message on failed login (no user-enumeration hints); account lockout after 10 failed attempts within 15 minutes, with exponential backoff.
- **Dependencies:** Identity provider integrations (Google, Microsoft, SAML IdPs), email delivery service.
- **Priority:** P0

### 12.2 User Management
- **Description:** Manage user profiles, org memberships, and role assignments.
- **Inputs:** User profile fields, role assignment requests.
- **Outputs:** Updated user records; audit log entries.
- **Business Rules:** A user may belong to multiple organizations with different roles in each. Only `org_admin` or `super_admin` can change roles.
- **Validation Rules:** Role changes validated against the permitted role set (Section 17); cannot demote the last remaining `org_admin` without promoting another user first.
- **Error Handling:** Attempt to remove the last admin returns a blocking error explaining the constraint.
- **Dependencies:** Organization Management module, Audit Logging module.
- **Priority:** P0

### 12.3 Organization Management
- **Description:** Create and configure organizations, including billing profile, SSO configuration, and default policies (session timeout, retention).
- **Inputs:** Organization name, billing details, SSO metadata, policy settings.
- **Outputs:** Organization record; configuration change audit entries.
- **Business Rules:** One organization has exactly one billing owner at a time. Org-level policies (e.g., max session duration) cascade to all projects unless overridden at project level (Enterprise tier only).
- **Validation Rules:** Billing owner must have a verified payment method before plan upgrade.
- **Error Handling:** SSO metadata upload failures return field-level validation errors (e.g., invalid certificate).
- **Dependencies:** Billing module, Authentication module.
- **Priority:** P0

### 12.4 Device Management (Fleet/Inventory)
- **Description:** Internal catalog of all physical devices, their specs, health status, and current session assignment.
- **Inputs:** Device metadata (model, OS version, manufacturer, screen resolution, physical rack location), health telemetry feed.
- **Outputs:** Device catalog entries visible to customers (public fields only); internal fleet dashboard for operators.
- **Business Rules:** A device with 3 consecutive failed health checks is automatically pulled from the available pool and flagged for operator review. Devices under a scheduled maintenance window are hidden from the catalog.
- **Validation Rules:** Device metadata must include a unique hardware identifier; duplicate identifiers rejected.
- **Error Handling:** Telemetry feed interruption beyond 2 minutes marks the device status as "unknown" and removes it from availability until telemetry resumes.
- **Dependencies:** Fleet telemetry agents installed on/adjacent to each physical device, Admin Dashboard module.
- **Priority:** P0

### 12.5 Device Reservation
- **Description:** Matches user requests to available devices, manages queueing, and enforces plan-based concurrency limits.
- **Inputs:** Device filter criteria or specific device ID, requested session duration, org/plan context.
- **Outputs:** Reservation confirmation (device assigned) or queue position with estimated wait time.
- **Business Rules:** Reservation duration defaults to 30 minutes for manual sessions (extendable) and is unbounded (until suite completion) for automated sessions, subject to a hard ceiling (default 2 hours) to prevent runaway sessions. Plan tier determines max concurrent sessions per organization.
- **Validation Rules:** Reservation blocked if org has reached its concurrency limit or has an outstanding billing issue (e.g., failed payment).
- **Error Handling:** If no equivalent device is available at all (not just busy), a clear "not currently available" message is shown rather than an indefinite queue.
- **Dependencies:** Device Management, Billing.
- **Priority:** P0

### 12.6 Device Streaming (Live View)
- **Description:** Real-time, low-latency video stream of the device screen plus bidirectional input (touch, gesture, keyboard, hardware buttons).
- **Inputs:** Device screen capture feed; user input events from browser (mouse/touch/keyboard).
- **Outputs:** WebRTC video stream to browser; translated input commands to device (via ADB for Android, via device agent/WDA for iOS).
- **Business Rules:** Stream quality auto-adjusts to available bandwidth without dropping below a minimum usable resolution; if bandwidth is insufficient for smooth streaming, the user is shown a network-quality warning rather than silently degrading.
- **Validation Rules:** Input events outside the device's active screen bounds are ignored.
- **Error Handling:** Stream disconnect triggers automatic reconnect attempts (up to 3) before ending the session and preserving the recording up to the disconnect point.
- **Dependencies:** WebRTC infrastructure (TURN/STUN servers), device-side capture/input agents.
- **Priority:** P0

### 12.7 Remote Device Control (Extended Actions)
- **Description:** Non-touch device actions: rotation, GPS simulation, network condition simulation, volume/hardware buttons, clipboard sync, file push/pull.
- **Inputs:** Action requests from the live session UI or API.
- **Outputs:** Device state changes reflected in the stream within defined latency targets.
- **Business Rules:** GPS simulation and network condition simulation are available only on devices/OS versions that support the underlying OS hooks; unsupported combinations gray out the control with an explanatory tooltip.
- **Validation Rules:** GPS coordinates validated as valid lat/long ranges.
- **Error Handling:** If an action fails to apply (e.g., OS-level permission issue), a specific error is surfaced rather than a silent no-op.
- **Dependencies:** Device Streaming module, OS-specific device agents.
- **Priority:** P0 (rotation, hardware buttons) / P1 (GPS, network simulation)

### 12.8 APK Upload
- **Description:** Accepts Android APK files via UI drag-and-drop, CLI, or API; validates and stores them as versioned builds.
- **Inputs:** APK binary file, optional metadata (version label, project tag).
- **Outputs:** Build record with unique ID, parsed manifest metadata (package name, min/target SDK, permissions), validation status.
- **Business Rules:** Max file size per plan tier (e.g., 500MB default, higher for Enterprise). Builds retained per org retention policy (default 90 days, configurable).
- **Validation Rules:** File must be a valid ZIP/APK structure with a parseable `AndroidManifest.xml`; signature must be present (debug or release signing accepted, unsigned rejected with guidance).
- **Error Handling:** Malformed APKs are rejected pre-upload-completion with a specific reason (e.g., "manifest not found," "file exceeds size limit").
- **Dependencies:** Storage service (object storage), Virus/malware scanning service.
- **Priority:** P0

### 12.9 APK/IPA Installation
- **Description:** Installs a validated build onto a reserved device at session start (or on-demand mid-session).
- **Inputs:** Build ID, target device session ID.
- **Outputs:** Installation success/failure status; installed app visible on device home screen within the stream.
- **Business Rules:** Previous versions of the same package are uninstalled by default before reinstall unless the user explicitly requests an update-in-place (to preserve app data) where OS-supported.
- **Validation Rules:** Package's minimum SDK version checked against device OS version before attempting install; incompatible combinations blocked pre-install with explanation.
- **Error Handling:** Install failures return the underlying OS installer error code translated into human-readable text (e.g., "INSTALL_FAILED_INSUFFICIENT_STORAGE").
- **Dependencies:** APK/IPA Upload module, Device Streaming/Control module.
- **Priority:** P0

### 12.10 Test Automation (WebDriver/Appium-Compatible Grid)
- **Description:** Exposes a WebDriver-protocol-compatible endpoint (Appium-compatible for Android, XCUITest-driver-compatible for iOS) so existing automation suites can target the device grid with minimal reconfiguration.
- **Inputs:** WebDriver session creation requests with standard/extended capabilities (`platformName`, `app`, `deviceName`, custom `deviceforge:options`).
- **Outputs:** Standard WebDriver session responses; session artifacts (video, logs, screenshots) linked to the session ID.
- **Business Rules:** Sessions inherit the org's default timeout unless overridden per request (within plan-tier ceiling). Parallel session count is enforced server-side against plan limits, with graceful queueing.
- **Validation Rules:** Capabilities validated against supported device/OS combinations; unsupported requests return a clear capability-mismatch error rather than a generic failure.
- **Error Handling:** Distinguishes `infra_error` (device/provisioning failure) from standard WebDriver test errors so CI pipelines can apply appropriate retry logic.
- **Dependencies:** Device Reservation, Device Management, Reporting module.
- **Priority:** P0

### 12.11 Reporting
- **Description:** Aggregates session data (manual and automated) into dashboards and exportable reports.
- **Inputs:** Session metadata, logs, video files, automated test results.
- **Outputs:** Dashboard views, PDF/CSV/JSON exports, shareable report links.
- **Business Rules:** Report links are access-controlled by default (require login) but can be set to "anyone with the link" per org policy if allowed.
- **Validation Rules:** Report export requests validated against user's project access before generation.
- **Error Handling:** If a video/log has already been purged per retention policy, the report clearly indicates the artifact is no longer available rather than showing a broken link.
- **Dependencies:** Device Streaming (recordings), Test Automation module (structured results), Storage service.
- **Priority:** P0

### 12.12 Billing
- **Description:** Tracks usage (device-minutes, parallel session-minutes, storage), applies plan pricing, generates invoices, and processes payments.
- **Inputs:** Usage events from session lifecycle, plan configuration, payment method.
- **Outputs:** Usage meter, invoices, payment receipts, plan-limit enforcement signals.
- **Business Rules:** Usage is metered per device-minute of active session time (queue time not billed). Overage beyond plan allotment is billed at a per-minute overage rate unless a hard cap is configured.
- **Validation Rules:** Payment method must be valid (verified via processor) before enabling paid-tier features.
- **Error Handling:** Failed payment triggers a grace period (default 7 days) with in-app/email warnings before service restriction (new sessions blocked; existing sessions unaffected).
- **Dependencies:** Payment processor (e.g., Stripe), Organization Management.
- **Priority:** P0

### 12.13 Notifications
- **Description:** Sends email, in-app, webhook, and (future) push notifications for defined system events.
- **Inputs:** Event triggers (device available, session complete, payment failed, invite sent, etc.), user notification preferences.
- **Outputs:** Delivered notifications across configured channels.
- **Business Rules:** Security-critical notifications (e.g., password change, new device login) cannot be fully disabled, only channel-adjusted.
- **Validation Rules:** Webhook URLs validated (must respond 2xx to a test ping) before being marked active.
- **Error Handling:** Failed webhook deliveries are retried with exponential backoff (up to 5 attempts) and logged; persistent failure disables the webhook with an admin alert.
- **Dependencies:** Email delivery service, webhook dispatch infrastructure.
- **Priority:** P0

### 12.14 Audit Logs
- **Description:** Immutable record of security-relevant and administrative actions across the platform.
- **Inputs:** System events (login, role change, billing change, device reset, data export, etc.).
- **Outputs:** Queryable, exportable audit log entries.
- **Business Rules:** Audit logs are retained for a minimum of 12 months regardless of an org's data retention configuration for session artifacts.
- **Validation Rules:** Audit log entries cannot be edited or deleted by any user role, including `org_admin`; only automated retention expiry removes entries.
- **Error Handling:** If the audit log write fails, the triggering action is still completed but a system alert is raised to platform operators (audit availability must never block user actions, but failures must be visible).
- **Dependencies:** Central event bus, Storage service.
- **Priority:** P0

### 12.15 Admin Dashboard (Internal Operator Tool)
- **Description:** Internal tool for platform operators to monitor fleet health, manage maintenance windows, and investigate incidents.
- **Inputs:** Device telemetry, session logs, support tickets.
- **Outputs:** Fleet health dashboard, device control actions (reboot, quarantine, retire).
- **Business Rules:** Operator actions on customer-visible devices (e.g., pulling a device mid-session for a critical fault) trigger an automatic customer-facing notification and, where applicable, a service credit per SLA policy.
- **Validation Rules:** Destructive actions (device retirement) require secondary confirmation and are logged with operator identity.
- **Error Handling:** N/A (internal tool errors surfaced directly to operators with full stack context, subject to internal logging standards).
- **Dependencies:** Device Management, Audit Logging.
- **Priority:** P0

---

## 13. Non-Functional Requirements

### Performance
- p95 API response time <300ms for reservation/session-management endpoints; <150ms input-to-frame latency for live streaming under supported network conditions (≥5 Mbps down / 1 Mbps up).
- Device provisioning (from reservation confirmed to installed app ready) completes in <45 seconds p95 for Android, <90 seconds p95 for iOS (iOS provisioning is inherently slower due to code-signing/trust steps).

### Scalability
- Orchestration layer scales horizontally to support at least 10,000 concurrent device sessions platform-wide at GA, growing to 50,000+ within 18 months without architectural rework.
- Device fleet is partitioned by data center region; the platform supports adding new regions without downtime.

### Security
- All data in transit encrypted via TLS 1.2+; all data at rest (recordings, logs, build artifacts) encrypted at rest (AES-256).
- Device sessions are fully isolated: app data, clipboard, and filesystem state are wiped between sessions via a verified factory-reset-equivalent process before a device re-enters the available pool.
- Role-based access control enforced at the API layer, not just the UI layer.
- Secrets (API tokens) are hashed at rest and never displayed in full after initial creation.
- Regular third-party penetration testing (at least annually) with remediation SLAs by severity.

### Availability
- Core API and reservation system: 99.9% monthly uptime SLA for paid tiers.
- Device streaming: 99.5% monthly uptime SLA (accounts for individual device hardware variability, which is excluded from the broader platform SLA).

### Reliability
- Session success rate (session starts without infrastructure failure) ≥99%.
- Automatic failover of orchestration control-plane components across availability zones with no data loss for in-flight session metadata.

### Accessibility
- Web UI conforms to WCAG 2.1 AA for all core workflows (reservation, upload, reporting, billing) — keyboard navigability, screen-reader labeling, sufficient color contrast.
- Live device-stream interaction itself is inherently visual/pointer-based (mirroring physical device use) and is documented as a known accessibility limitation with a support path for assistive workflows where feasible.

### Maintainability
- All services follow a documented API versioning policy (no breaking changes without a major version bump and a minimum 6-month deprecation notice).
- Infrastructure defined as code (Terraform or equivalent) for reproducible environment provisioning.

### Compliance
- SOC 2 Type II readiness targeted within 12 months of GA; formal audit engagement initiated at GA.
- GDPR-compliant data handling for EU customers, including data processing agreements and configurable EU data residency for session artifacts.
- CCPA-compliant data handling for California residents.

### Monitoring
- Full observability stack (metrics, logs, traces) across orchestration, streaming, and API layers.
- Real-time alerting on device health degradation, queue-time SLA breaches, and API error-rate spikes.

### Logging
- Structured, centralized application logs retained for a minimum of 90 days for operational debugging, separate from customer-facing session logs (which follow the org's data retention policy).

### Disaster Recovery
- RPO (Recovery Point Objective): 15 minutes for control-plane data (reservations, org/user records, billing).
- RTO (Recovery Time Objective): 4 hours for full platform recovery in a regional outage scenario.
- Cross-region backups of all control-plane databases, tested via quarterly restore drills.

---

## 14. Feature Specifications

### 14.1 Live Device Streaming
- **Purpose:** Let a user interact with a real device remotely as though holding it.
- **Workflow:** User reserves device → session provisions → WebRTC stream initializes → user interacts → session ends → recording finalized.
- **UI Description:** Full-screen device frame mimicking the physical device bezel; side panel with controls (rotate, install app, network throttle, GPS, logs, screenshot, end session); connection-quality indicator.
- **Backend Behavior:** Device-side capture agent encodes screen output to a low-latency codec (H.264/VP8) and relays via a media server (SFU) to the browser; input events sent back over a data channel and translated to ADB/WDA commands.
- **APIs:** `POST /sessions`, `GET /sessions/{id}/stream-token`, `POST /sessions/{id}/actions`.
- **Database Impact:** Creates a `session` record; appends `session_events` for each control action for audit/replay purposes.
- **Security Considerations:** Stream tokens are short-lived and single-use; input relay is scoped strictly to the session owner (or explicitly granted co-viewers).
- **Edge Cases:** User's network drops mid-session (auto-reconnect); device physically disconnects (session ends gracefully with partial recording preserved).
- **Failure Scenarios:** Media server overload — session request queued or redirected to a less-loaded region; device agent crash — session marked `infra_error` and device auto-flagged for health recheck.

### 14.2 APK/IPA Upload & Validation Pipeline
- **Purpose:** Ensure only valid, safe application binaries reach real devices.
- **Workflow:** File uploaded → stored in staging → static validation (structure, manifest, signature) → malware scan → build record created → available for installation.
- **UI Description:** Drag-and-drop zone with progress bar; post-upload summary card showing package name, version, min/target SDK, permissions requested.
- **Backend Behavior:** Validation service unpacks the archive, parses manifest/plist, verifies signing, and runs an antivirus/malware scan before marking the build "ready."
- **APIs:** `POST /builds`, `GET /builds/{id}`, `GET /builds` (list/history).
- **Database Impact:** Creates `build` record with parsed metadata; links to `organization`/`project`.
- **Security Considerations:** Malware-scanned before any device install is permitted; builds are isolated per organization (no cross-tenant visibility).
- **Edge Cases:** Duplicate upload of an identical binary (dedup via hash, reuse existing build record); extremely large files near the size limit (chunked upload with resumability).
- **Failure Scenarios:** Malware scan flags a file — build is quarantined, org admin notified, install blocked pending manual review.

### 14.3 Automated Test Orchestration
- **Purpose:** Run existing WebDriver-based test suites across a real-device matrix at scale.
- **Workflow:** CI submits run request → orchestrator provisions sessions per device in matrix → tests execute → results aggregate → report generated → webhook fired.
- **UI Description:** Live run dashboard showing a grid of devices with real-time status (queued/running/passed/failed/infra_error); drill-down per device to video/log/step screenshots.
- **Backend Behavior:** Orchestrator schedules sessions against available device capacity, respecting per-org concurrency limits; each device session runs an embedded WebDriver-protocol bridge translating standard commands to platform-native automation (UIAutomator2/Espresso for Android, XCUITest for iOS).
- **APIs:** `POST /test-runs`, `GET /test-runs/{id}`, `GET /test-runs/{id}/report`.
- **Database Impact:** Creates `test_run` record with child `test_run_device` records per device; results linked to `session` records for artifact retrieval.
- **Security Considerations:** API tokens scoped to specific projects; rate-limited to prevent runaway automated submission loops.
- **Edge Cases:** A subset of devices in the matrix become unavailable mid-run (partial completion reported clearly, distinguishing completed vs. skipped devices).
- **Failure Scenarios:** Orchestrator control-plane failure mid-run — in-flight device sessions continue independently where possible; run status reconciled on control-plane recovery.

### 14.4 Reporting Dashboard
- **Purpose:** Give teams a single place to review historical and real-time test activity.
- **Workflow:** User navigates to Reports → filters by project/date/device → views summary and drill-down detail → exports/shares.
- **UI Description:** Trend charts (pass rate over time), filterable table of runs/sessions, detail view with embedded video player and log viewer.
- **Backend Behavior:** Aggregation service computes rollups (daily pass rate, device utilization) from raw session/test_run data on a scheduled basis to keep dashboard queries fast.
- **APIs:** `GET /reports/summary`, `GET /reports/sessions/{id}`.
- **Database Impact:** Reads from `session`, `test_run`, and pre-aggregated `report_rollup` tables.
- **Security Considerations:** Report data scoped to the requesting user's project access; shared links respect org-level sharing policy.
- **Edge Cases:** Large date ranges with high session volume (dashboard paginates and offers async CSV export for bulk data).
- **Failure Scenarios:** Rollup job failure — dashboard falls back to (slower) on-the-fly aggregation with a "data may be delayed" notice.

---
## 15. User Flows

### 15.1 Login
1. User navigates to the login page.
2. User chooses email/password, Google, Microsoft, or (if org-configured) SSO.
3. Credentials validated → 2FA challenge if enabled → session token issued.
4. User lands on the organization's device catalog/dashboard (last-visited or default view).
- **Edge case:** First-time SSO login triggers just-in-time account provisioning and a welcome/onboarding step.

### 15.2 Device Reservation
1. User opens Device Catalog.
2. User applies filters (OS, manufacturer, screen size, availability).
3. User selects a device and clicks "Reserve."
4. System checks plan/concurrency limits → confirms reservation or offers queue.
5. Device provisions → live session view opens automatically.

### 15.3 Live Testing
1. Session view loads with device stream.
2. User uploads or selects a build; system installs it.
3. User interacts via touch/keyboard; recording runs in background.
4. User optionally applies extended controls (rotate, GPS, network throttle).
5. User ends session (or it times out) → recording/logs finalized → device wiped and returned to pool.

### 15.4 APK Upload
1. User navigates to Builds → Upload.
2. User drags/drops (or CLI/API-pushes) the APK/IPA.
3. System validates structure, signature, and scans for malware.
4. Build appears in the Builds list as "Ready" (or "Failed" with a specific reason).

### 15.5 Automation Testing
1. CI pipeline authenticates with an API token.
2. Pipeline calls `POST /test-runs` with build ID, device matrix, and test suite reference.
3. Orchestrator provisions sessions per device, executes tests, streams live status.
4. On completion, a consolidated report is generated and a webhook notifies the pipeline.
5. Pipeline gates merge/deploy decisions on the returned pass/fail status.

### 15.6 Report Generation
1. User (or system, post-run) navigates to/generates a report.
2. Report compiles session metadata, video links, logs, and (for automated runs) per-step results.
3. User reviews, exports (PDF/CSV/JSON), or shares a link.

### 15.7 Session Completion
1. Session reaches its end condition (manual end, timeout, or suite completion).
2. System finalizes video encoding and log collection.
3. Device undergoes a verified wipe/reset cycle.
4. Device re-enters the available pool (or is flagged for maintenance if a fault was detected).
5. User is notified that artifacts are ready for review.

---

## 16. Business Rules

1. A device session is billed only for active session time; time spent queued is never billed.
2. A device cannot be reserved by more than one user/session at a time — physical devices are a strictly single-tenant resource per session.
3. All app builds, session recordings, and logs are scoped to the uploading organization and are never visible across organizations.
4. Every device session — manual or automated — must produce a retrievable recording and log bundle, with no exceptions, to preserve auditability.
5. A device that fails 3 consecutive automated health checks is automatically removed from the available pool pending operator review.
6. Role changes, billing changes, and device-fleet administrative actions must always produce an audit log entry; this cannot be disabled by any configuration.
7. An organization with a failed payment enters a grace period (default 7 days) during which existing sessions are unaffected but new session starts are blocked.
8. The last remaining `org_admin` in an organization cannot be demoted or removed until another user is promoted to `org_admin`.
9. Session duration is capped at a hard ceiling (default 2 hours) regardless of plan tier, to protect fleet availability; longer-running automated suites must be split into multiple sessions or request an Enterprise-tier exception.
10. Data retention defaults (90 days for build artifacts, 30 days for session recordings, 12 months for audit logs) apply unless an organization has configured a different policy within allowed bounds for its plan tier.

---

## 17. Permissions and Roles

| Capability | Super Admin | Org Admin | Team Member | QA Engineer | Developer | Viewer |
|---|---|---|---|---|---|---|
| Manage platform-wide device fleet (internal) | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Manage organization settings & billing | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Invite/remove team members | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Assign roles | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Configure SSO/SCIM | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Reserve/use devices (manual sessions) | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Upload builds | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Run automated test suites | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Create/manage API tokens | ✅ | ✅ | ✅ (own tokens) | ✅ (own tokens) | ✅ (own tokens) | ❌ |
| View reports/dashboards | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Export reports | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ (if granted) |
| View billing/invoices | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| View audit logs | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Reboot/reset physical devices (internal ops) | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |

*Note:* "Team Member" is a general-purpose role for organizations that don't need finer-grained QA/Developer distinctions; "QA Engineer" and "Developer" roles are functionally similar in the MVP but reserved as distinct labels to support future role-specific defaults (e.g., QA Engineer defaults to manual-session-focused dashboards; Developer defaults to build/upload-focused dashboards). "Super Admin" is an internal DeviceForge platform-operator role, not assignable to customer organizations.

---

## 18. Notifications

### Email
- Account verification, password reset, team invite, invite accepted.
- Device available (queue turn), session about to time out (5-minute warning).
- Payment failed, invoice available, plan usage threshold reached (80%/100%).
- Weekly usage/utilization digest (opt-in).

### In-App
- Real-time toast/banner for device availability, session events, and billing alerts.
- Persistent notification center with read/unread state.

### Webhook
- Test run started, test run completed (with pass/fail summary payload), device health incident affecting an active session, invoice generated.
- Configurable per-org with signed payloads (HMAC signature header) for verification.

### Push Notifications
- Planned for a post-MVP phase, targeting mobile companion app users (device availability alerts, run completion) — see Future Roadmap.

---

## 19. Risks

### Technical Risks
- **Real device fleet reliability:** Physical hardware fails (battery degradation, USB port wear, OS update issues) at a higher rate than pure software infrastructure. *Mitigation:* proactive health monitoring, automated quarantine, and a maintained spare-device buffer (target 10–15% spare capacity per model).
- **iOS provisioning complexity:** Apple's code-signing and device-trust model complicates remote IPA installation compared to Android sideloading. *Mitigation:* dedicated iOS provisioning pipeline with enterprise developer accounts and UDID registration automation; document known limitations clearly for customers.
- **Streaming latency at scale:** Video/input latency can degrade under high concurrent load or poor customer network conditions. *Mitigation:* regional SFU deployment close to major customer geographies, adaptive bitrate, network-quality diagnostics surfaced to users.

### Business Risks
- **Pricing pressure from incumbents:** Established players may respond with discounting. *Mitigation:* differentiate on transparency, developer experience, and flexible private-fleet options rather than competing purely on price.
- **Slow enterprise sales cycles:** Compliance requirements (SOC 2, data residency) can delay enterprise deals. *Mitigation:* prioritize SOC 2 Type II audit engagement early; offer an interim security questionnaire/whitepaper for prospects mid-audit.

### Operational Risks
- **Device procurement lead times:** New device models (especially iOS at launch) may have limited initial supply. *Mitigation:* maintain vendor relationships and a rolling procurement forecast tied to customer demand signals.
- **Data center/physical security:** Real devices contain no persistent customer data by design, but physical theft or tampering remains a risk. *Mitigation:* secured, access-logged data center racks; devices wiped between every session regardless of physical security status.

### Security Risks
- **Cross-session data leakage:** Failure to fully wipe a device between sessions could leak one customer's app data to another. *Mitigation:* verified wipe/reset process with automated post-wipe integrity checks before a device re-enters the available pool; any wipe-verification failure keeps the device out of rotation.
- **API token compromise:** Leaked automation tokens could allow unauthorized device usage/billing abuse. *Mitigation:* scoped tokens (project-level), anomaly detection on usage patterns, self-serve token rotation/revocation.

---

## 20. Dependencies

### External Services
- Payment processor (e.g., Stripe) for billing and invoicing.
- Transactional email delivery service (e.g., SendGrid/SES).
- Malware/antivirus scanning service for uploaded builds.
- SSO/Identity providers (Google, Microsoft, generic SAML IdPs) for enterprise authentication.

### Infrastructure
- Multi-region cloud compute and object storage for orchestration control-plane, session artifact storage, and video encoding pipelines.
- WebRTC media infrastructure (SFU, TURN/STUN servers) for low-latency streaming.
- Physical data center racks with secure, monitored device housing and dedicated network uplinks per device bank.

### Third-Party Libraries
- Appium server/drivers (UIAutomator2, XCUITest) as the automation compatibility layer foundation.
- WebRTC client/server libraries for streaming.
- Standard web application framework stack (API layer, front-end framework) — technology choices to be finalized by Engineering during HLD.

### Cloud Services
- Managed Kubernetes (or equivalent container orchestration) for the control-plane and stateless services.
- Managed relational database (control-plane data: users, orgs, sessions, billing) and object storage (recordings, logs, build artifacts).
- Managed message queue/event bus for asynchronous processing (video finalization, notification dispatch, audit logging).

---

## 21. Assumptions

1. DeviceForge Cloud will host and physically maintain the device fleet in its own (or leased) data centers at MVP; customers do not physically ship devices to DeviceForge at launch ("Bring Your Own Device Fleet" is future scope).
2. iOS device availability and provisioning are subject to Apple's developer program terms; the platform will operate within Apple's device-cloud/enterprise-distribution policies, which may constrain certain iOS capabilities (e.g., some enterprise provisioning workflows require customer-supplied certificates).
3. Customers are responsible for ensuring their uploaded builds do not violate applicable law or infringe third-party rights; the platform performs technical validation (structure, malware scanning) but not legal/content review.
4. Initial GA targets Android and iOS phones; tablets, foldables, and wearables are explicitly out of scope for MVP (see Future Scope).
5. Customers have a modern web browser supporting WebRTC (Chrome, Edge, Firefox, Safari — current and one prior major version) for live testing sessions.
6. Existing Appium-based test suites use standard WebDriver capabilities; suites relying on vendor-specific extensions from other device clouds may require minor configuration changes.

---

## 22. Constraints

### Budget
- Physical device procurement and data center hosting represent a significant recurring capital/operating cost; pricing and plan design must maintain positive gross margin per device-minute at target utilization.

### Timeline
- MVP scope (Section 8) is targeted for GA within a timeline to be finalized jointly by Engineering and Product during sprint planning; this PRD assumes a phased rollout (private beta → public beta → GA) rather than a single big-bang launch.

### Technology
- Android automation compatibility is built on UIAutomator2/Espresso-based drivers; iOS automation compatibility is built on XCUITest. Any test framework outside the WebDriver/Appium ecosystem is out of scope for direct compatibility at MVP.

### Infrastructure
- Physical device racks require real-world data center space, cabling, and cooling; regional expansion is gated by physical buildout lead times, not purely software deployment speed.

### Legal
- Data residency commitments (e.g., "EU data stays in EU") must be technically enforceable before being offered contractually to any customer.
- Apple's Developer Program and Google Play policies must be reviewed and complied with for any provisioning-related automation.

### Platform
- MVP is web-browser and CLI/API only; no native desktop or mobile companion app at initial GA (see Future Roadmap).

---

## 23. Analytics

### Events (tracked for product analytics, separate from customer-facing audit logs)
- `user_signup`, `user_login`, `org_created`, `team_member_invited`, `team_member_role_changed`.
- `device_reserved`, `device_queued`, `session_started`, `session_ended`, `session_failed_infra`.
- `build_uploaded`, `build_validation_failed`, `app_installed`.
- `test_run_submitted`, `test_run_completed`, `test_run_device_failed`.
- `report_viewed`, `report_exported`, `report_shared`.
- `invoice_generated`, `payment_failed`, `plan_upgraded`, `plan_downgraded`.

### Dashboards
- **Product Dashboard:** signup funnel, activation rate (time-to-first-session), feature adoption (manual vs. automated usage split).
- **Operations Dashboard:** device fleet utilization by model/region, queue wait-time distribution, health-check failure rates.
- **Revenue Dashboard:** MRR, plan-tier distribution, overage revenue, churn/downgrade tracking.

### Metrics
- Activation rate, weekly/monthly active organizations, session success rate, average session duration, device utilization %, automated-vs-manual usage ratio, NRR/GRR.

### Reports
- Monthly business review report (growth, retention, utilization, revenue).
- Quarterly fleet health/capacity planning report (informs procurement decisions).
- Customer-facing usage reports (already covered under Reporting/Billing functional requirements).

---

## 24. Future Roadmap

### Version 2
- Private/dedicated device fleets ("Bring Your Own Device Fleet") for enterprises with existing device inventories.
- Visual regression testing with AI-based screenshot diffing.
- Native mobile companion app for push notifications and quick session monitoring on the go.
- Expanded device categories: tablets and foldables.

### Version 3
- On-premises/VPC-deployable orchestration layer for highly regulated enterprises (data never leaves customer's cloud environment, only physical device access is remote).
- Wear OS/watchOS and Android TV/Google TV device categories.
- Marketplace for community/third-party test integrations and reusable test recipes.

### Enterprise Features
- SOC 2 Type II report and ISO 27001 certification track.
- SAML SSO + SCIM provisioning (brought forward from MVP backlog where resourcing allows).
- Data residency guarantees (EU, US, APAC regions) with contractual SLAs.
- Dedicated account management and custom onboarding.
- Long-term device reservation/leasing for teams needing guaranteed exclusive access to specific device models.

### AI Features
- AI-assisted test generation from natural-language user stories or recorded manual sessions ("record once, generate a maintainable automated test").
- Self-healing test scripts that adapt to minor UI changes (element locator drift) without manual maintenance.
- AI-powered failure triage that clusters similar automated-test failures across a run and suggests likely root cause (app defect vs. environment vs. flaky test).
- AI-generated release-readiness summaries synthesizing pass/fail trends, device coverage gaps, and historical regression patterns.

---

## 25. Acceptance Criteria (MVP Completion)

The MVP is considered complete and ready for GA when all of the following are demonstrably true:

1. **Device Catalog & Reservation:** A user can search, filter, and reserve a real Android or iOS device, with real-time availability status, and be placed in a functioning queue when no device is immediately free.
2. **Live Testing:** A user can upload an APK/IPA, have it installed automatically, and interact with the live device stream at p95 latency under 150ms, with automatic session recording and downloadable device logs.
3. **Automated Testing:** An existing Appium test suite can be pointed at the platform's WebDriver-compatible endpoint and run in parallel across at least 10 concurrent real devices per organization (Growth tier or above) without code changes beyond standard capability configuration.
4. **Reporting:** Every manual and automated session produces a report containing video (where applicable), logs, and pass/fail status, viewable in-dashboard and exportable.
5. **Organization & Access Control:** Org admins can invite/remove members and assign roles from the defined role set, with all changes reflected in an immutable audit log.
6. **Billing:** Usage is metered accurately per device-minute, invoices are generated monthly, and plan-limit/overage behavior functions as specified.
7. **Notifications:** Email and in-app notifications fire correctly for device availability, session completion, and billing events; webhooks fire correctly for automated test run completion.
8. **Security & Compliance:** Device wipe/reset between sessions is verified via automated integrity checks with zero observed cross-session data leakage in QA testing; core security controls (TLS, encryption at rest, RBAC enforcement at the API layer) are implemented and independently verified via penetration testing.
9. **Reliability:** Session success rate (sessions starting without infrastructure failure) meets or exceeds 99% across a sustained pre-GA load test.
10. **CI/CD Integration:** At least one CI plugin (GitHub Actions or Jenkins) is published, documented, and validated end-to-end against a real customer-representative pipeline.

---

*End of Product Requirements Document.*
