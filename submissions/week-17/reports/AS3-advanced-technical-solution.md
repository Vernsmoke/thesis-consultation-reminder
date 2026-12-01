# AS3 Integrated Advanced Technical Solution Report

**Student:** Laurence Matthew B Manuel | **Section:** BSIT 3A | **Project:** Project 29 Thesis Consultation Reminder System | **Milestone:** v5.0.0 | **Updated:** 1 December 2026 Asia Manila

## Final architecture recommendation

Retain the modular Flutter Web, Laravel, MariaDB, scheduler, simulated transport, and controlled HTTPS architecture for Week 17 UAT. It has the strongest evidence, lowest change risk, and best individual explainability. This recommendation is conditional: the architecture failed the Week 16 peak-throughput criterion and has a single-machine failure domain. A managed multi-worker staging alternative becomes preferable when capacity and supervised operations outweigh implementation cost and when an institutional owner supplies infrastructure and governance.

## Architecture and data flow

The public Flutter client holds only the API base URL and an in-memory opaque session token. Laravel is the trusted policy boundary: it authenticates token hashes, derives roles from the database, validates input, enforces ownership and state transitions, and records minimized audit events with correlation IDs. MariaDB stores bounded workflow state. The scheduler scans due work and writes unique durable outbox events. The simulated transport writes controlled receipts; bounded retries end in manual review. The secure-exchange keyring and TLS keys remain server-side and ignored.

Human approval points are adviser schedule/status decisions, student follow-up completion, coordinator manual resolution, process-owner UAT acceptance, and maintainer release/recovery decisions. Automation never grades progress or confirms consultations.

## Interfaces and configuration

`docs/openapi.yaml` documents all eleven API operations, authentication, roles, validation shapes, idempotency, success responses, and 401/403/404/409/422/429/503 outcomes. `.env.example` contains nonsecret configuration names. Private `.env`, generated keyrings, TLS keys, databases, logs with operational detail, dependencies, and builds remain excluded from source control.

## Verification and quality attributes

Laravel and Flutter regression suites cover normal, invalid, boundary, authentication, authorization, not-found, duplicate, timeout/dependency, secure-exchange, pagination, UI-state, and recovery behavior. Prior live HTTPS and browser evidence supplements but does not replace automated results. Week 16 ordinary load passed at 6.601 rps and p95 334.015 ms. Peak p95 passed at 1,897.461 ms, but throughput failed at 6.648 rps against 8 rps. Database failure detection improved to about 1.36 seconds and recovered to readiness 200.

## UAT, findings, and change control

The UAT packet separates participant judgment from technical verification. The computer-assisted run exercised the controlled workflow and preserved 19 app screenshots. It found two reproducible defects; both were fixed, covered by original-case retests, and followed by 27 Laravel tests/238 assertions and 23 Flutter tests. Laurence electronically acknowledged Accept as the student tester after reviewing the evidence. Institutional workflow fitness still requires a process-owner decision, and UAT-06 remains pending if a real coordinator resolution is required.

Changes require a requirement, risk, affected interface/data, test plan, rollback action, approver, and release identifier. Existing tags must not be moved. Any schema change must include forward and rollback compatibility analysis. Broader deployment must preserve server-side authorization, idempotency, safe logs, bounded retries, and secret separation.

## Operation, maintenance, and recovery

Operators check liveness, readiness, scheduler, fictional dataset, certificate validity, and build identity before UAT. Coordinators review manual work daily when used. Maintainers review logs, failures, capacity, and advisories weekly; patch and rerun regressions monthly or when risk demands; rotate certificates and encryption keys before expiry; and rehearse restoration before broader use.

Recovery distinguishes process health from database readiness. Stop incoming work and the scheduler when integrity is uncertain, preserve protected logs and correlation IDs, restore the approved source/configuration boundary, verify migrations, then require readiness, login, consultation read, and regression checks before resuming. A real encrypted backup restoration remains unverified.

## Known limitations and residual risk

**Human acceptance.** Student-tester electronic acknowledgment is recorded. Adviser, panel, coordinator, institutional process-owner, instructor marking, and oral defense decisions are not claimed.

**Capacity and recovery.** Peak throughput, endurance, network latency, multi-worker behavior, automated restart, alerts, and restore objectives are not satisfied or not measured.

**Identity and secrets.** Local certificates and secrets require manual lifecycle work; no institutional identity or secret service exists.

**Notification transport.** Notifications are simulated; no delivery-provider privacy, bounce, cost, or availability behavior is evaluated.

**Data and ownership.** Controlled fictional records do not establish approval for real student data. Support contacts are roles, not assigned people, so production incident responsibility is undefined.

## Conditional handover

The repository, OpenAPI contract, setup guidance, tests, diagrams, decisions, evidence map, limitation register, maintenance schedule, and UAT packet are suitable for technical review. Student handover is acknowledged for the controlled educational prototype. Institutional handover remains conditional until an authorized coordinator/process owner resolves UAT-06 when required and an institutional owner accepts the unresolved operational work.

## Acknowledgment

This work used Flutter, Laravel, MariaDB, Python, OpenAPI, Mermaid-compatible diagram source, LibreOffice-compatible document tooling, official references listed in the course module, and AI-assisted drafting and verification. Exact institutional acknowledgment wording remains subject to instructor direction.
