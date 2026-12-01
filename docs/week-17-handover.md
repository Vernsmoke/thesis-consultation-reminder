# Week 17 Conditional Handover

## Supported handover scope

The `v5.0.0` milestone is a controlled local educational prototype for the bounded consultation request, confirmation, agenda, meeting status, action-item, follow-up, reminder, missed-session, deadline, progress-summary, and manual-review workflow. Laurence accepted the controlled results as the student tester. It is not institutionally approved for production, peak-deadline use, real student data, or live email/SMS.

## Setup and ownership

Use the root `README.md`, `.env.example`, `docs/openapi.yaml`, `docs/automation.md`, `docs/security.md`, `docs/key-lifecycle.md`, and the Week 16 deployment records. Secrets, test passwords, private keys, databases, trusted test CA state, and generated builds remain outside Git. The coordinator owns manual-review decisions; an assigned adviser owns schedule/meeting decisions; the student owner completes follow-up; maintainers own backup, patching, certificate/key rotation, monitoring, and restoration.

## Maintenance schedule

| Frequency | Authorized role | Task | Evidence |
|---|---|---|---|
| Each test session | Facilitator | Confirm fictional data, HTTPS trust, readiness, scheduler, and build identity | UAT session log |
| Daily when operated | Coordinator | Review manual-review queue and unresolved actions | Protected audit/queue view |
| Weekly | Maintainer | Review safe logs, failed jobs, database capacity, and dependency advisories | Maintenance log |
| Monthly | Maintainer | Patch dependencies in a branch and rerun Laravel, Flutter, secure-exchange, and recovery suites | Test reports and change record |
| Before expiry | Maintainer | Rotate institutional certificate and secure-exchange key under the documented lifecycle | Rotation record |
| Before broader use | System owner | Approve staging topology, backup restoration, monitoring, privacy, and participant authorization | Written acceptance decision |

## Change control and recovery

Every change must identify the requirement, risk, migration or rollback action, tests, evidence, approver, and release identifier. Never move an existing milestone tag. For failure, stop the affected service, preserve safe logs and correlation IDs, use `/up` and `/ready` to distinguish process from database health, follow the Week 13 automation and Week 16 rollback runbooks, and record the outcome. Database restoration and multi-worker deployment remain unverified and require supervised rehearsal before broader use.

## Conditional handover checklist

- [x] Bounded source, nonsecret configuration example, API contract, tests, architecture, limits, and maintenance guidance prepared.
- [x] Prior technical evidence links reconciled without rewriting older submissions.
- [x] Controlled UAT packet, technical browser execution, screenshots, findings and retests recorded.
- [ ] External representative participants and institutional decision authorities confirmed if required by the instructor.
- [x] Student tester reviewed the technical run and supplied a genuine typed Accept decision.
- [x] Two technical-run findings dispositioned within implementation scope and retested.
- [x] Controlled student UAT acknowledged electronically by Laurence Matthew B Manuel.
- [ ] UAT-06 resolved by a real authorized coordinator/process owner if required by the instructor.
- [ ] Peak-capacity, backup restoration, production monitoring, certificate lifecycle, and privacy approvals completed.

Student handover is complete for the controlled educational milestone. Institutional and production handover remain conditional until the unchecked external-authority and operational items are completed. The portfolio can proceed to Week 18 preparation while retaining these limitations.
