# SA9 Integration Solution Evaluation

**Student:** Laurence Matthew B Manuel | **Section:** BSIT 3A | **Project:** Project 29 Thesis Consultation Reminder System | **Milestone:** v5.0.0 candidate | **Updated:** 1 December 2026 Asia Manila

## Evaluation decision

The integrated solution completed a computer-assisted controlled technical run on the verified machine. It is not stakeholder-accepted, peak-ready, or production-ready. The human tester's personal judgment and acknowledgment remain pending.

## Bounded solution

Flutter Web provides responsive role-based screens. Laravel validates requests, authenticates opaque sessions, authorizes stored roles and assignments, coordinates consultation state, and emits safe correlation identifiers. MariaDB stores workflow, audit, outbox, receipt, session, idempotency, and secure-exchange state. Automation creates simulated reminders, missed-session notices, deadline events, progress summaries, bounded retries, and manual-review outcomes. Server-only AES-256-GCM protects the controlled sender/receiver exercise.

Non-goals remain thesis document management, grading, plagiarism detection, video meetings, mobile packaging, real email/SMS, production data, and public production hosting.

## UAT readiness and status

The plan defines representative student, adviser, panel, coordinator, validation, authorization, failure/recovery, and responsive-keyboard scenarios. It names measurable criteria, evidence, severity, dispositions, and acceptance authority. The technical run exercised those evidence paths and found two real defects: the documented loopback origin was absent from CORS, and dialog controllers were disposed during the exit transition. Both were fixed and retested. The final backend result is 27 tests/238 assertions; the Flutter result is 23 tests with clean analysis. This does not replace real participant judgment.

No participant feedback, signature, or acceptance is recorded. The two fixes are identified as technical-run findings, not human-approved UAT findings. Any later participant finding must cite the authority disposition, changed files, original-case retest, and regression result.

## Integrated evidence

Week 13 demonstrates the bounded workflow, durable automation, idempotency, recovered transient failure, permanent manual handling, responsive browser states, and safe logs. Week 14 demonstrates authentication, role authorization, HTTPS, secure configuration, authenticated encryption, tamper/expiry/recipient/replay rejection, and residual risk. Week 15 demonstrates traceable API and Flutter coverage, five evidenced hardening fixes, adverse paths, and regression. Week 16 demonstrates liveness/readiness, ordinary and peak workloads, resource evidence, dependency failure and recovery, rollback, and conditional readiness.

The Week 17 evaluation matrix connects interoperability, access control, secure exchange, reliability, performance, usability, maintainability, privacy, and operations to those records. The OpenAPI 3.1 contract is checked against every declared API route.

## Findings and limitations

The most material known finding is peak throughput: 6.648 rps against an 8 rps threshold. The environment is a short single-machine loopback deployment using development-grade process supervision and simulated delivery. There is no institutional identity provider, real notification service, staging host, centralized monitoring, automated restart, backup restoration rehearsal, endurance result, production certificate, assigned support team, privacy approval, or stakeholder acceptance.

## Recommendation

Proceed with instructor-approved UAT using fictional data. Accept only if all core scenarios meet the plan, no blocker or major finding remains, and the authorized process owner acknowledges the result. Continue to restrict the system to controlled ordinary-use evaluation. Before broader use, implement and measure an approved multi-worker staging topology and complete monitoring, backup restoration, capacity, certificate/secret lifecycle, privacy, and operational-ownership verification.

