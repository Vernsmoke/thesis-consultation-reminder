# Evidence Linked Final Evaluation Matrix

**Student:** Laurence Matthew B Manuel | **Section:** BSIT 3A | **Project:** Project 29 | **Updated:** 1 December 2026 Asia Manila

## Conclusion

The solution is technically suitable for controlled ordinary-use UAT on the verified local environment, and the student tester electronically acknowledged Accept on 2026-12-01. The evidence supports the bounded workflow, role enforcement, secure exchange, failure handling, and maintainability. It does not support production use, peak-deadline capacity, live notification delivery, coordinator resolution of UAT-06, or institutional acceptance.

| Quality attribute | Requirement and approach | Evidence | Result | Limitation or next verification |
|---|---|---|---|---|
| Functional fit | Complete request, confirmation, agenda, meeting status, action items and follow-up with automation | Week 13 evidence and Week 17 W17-APP-06 through W17-APP-12 | Supported technically; accepted by student tester | Institutional process-owner decision not recorded |
| Interoperability | Flutter Web uses versioned JSON/HTTP API with explicit status contracts | `docs/openapi.yaml`, Week 15 live API collection | Supported locally | No external institutional system integrated |
| Access control | Opaque server sessions, role and assignment checks, trusted server authorization | Week 14/15 tests and security records | Supported for defined roles | No institutional identity provider |
| Secure exchange | Server-only AES-256-GCM envelope, recipient binding, expiry and replay rejection | Week 14 IA5 tests and reports | Supported in controlled environment | Manual local key lifecycle |
| Reliability | Idempotency, durable outbox, bounded retry, manual review, readiness and recovery | Weeks 13 and 16 failure records | Supported for tested cases | No multi-node failover or backup restore rehearsal |
| Performance | Ordinary model passes; peak p95 passes but throughput misses 8 rps target | Week 16 raw results and evaluation | Conditional | Peak throughput 6.648 rps; broader use blocked |
| Usability | Responsive Flutter states, validation, role views, keyboard/widget checks | W17-APP-01 through W17-APP-15 and 23 Flutter tests | Technically supported; accepted by student tester | No separate adviser, panel, or coordinator comment |
| Maintainability | Lockfiles, small services, tests, OpenAPI, runbooks, maintenance schedule | repository, `docs/`, Week 17 handover | Supported for a trained maintainer | Support contacts and operational owner not assigned |
| Privacy | Fictional data, minimized logs, ignored secrets, scans | security reports and secret-scan logs | Supported for controlled data | Formal institutional privacy review pending |
| Operational readiness | Liveness/readiness and recovery signals | Week 16 monitoring map | Conditional local readiness | No alert manager, supervised restart or staging host |

## Interpretation

**Observed facts and conclusion.** Prior milestones preserve successful and adverse tests, authenticated encryption, performance results, and recovery records. The Week 17 computer-assisted run added 19 real browser screenshots and closed two technical defects through retest. Ordinary load passed, peak throughput failed, and all API operations are documented. The student tester acknowledged Accept after reviewing this evidence. The result does not establish institutional stakeholder acceptance or production readiness, and UAT-06 remains pending.

**Recommendation.** Preserve the bounded student acceptance. Obtain coordinator/process-owner participation only if the instructor requires it. Before broader use, verify multi-worker staging, monitoring, backup restoration, credential lifecycle, privacy, endurance, and peak capacity.
