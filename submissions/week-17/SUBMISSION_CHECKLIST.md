# Week 17 Requirement to Artifact Checklist

Student: Laurence Matthew B Manuel
Section: BSIT 3A
Milestone: annotated `v5.0.0` at `eefc856`; application source fix commit `493cf96`
Evidence dates: 2026-11-18 and 2026-12-01 Asia/Manila

| Requirement | Artifact | Status |
|---|---|---|
| Topic 1 UAT scope, roles, data, environment, authority and thresholds | `tests/uat-plan.md`, Activity 1 | Complete for controlled student UAT; institutional authority explicitly separated |
| Topic 2 unbiased facilitation, findings, dispositions, approved-fix retest and traceability | plan, session record and retest record | Technical run, two fixes, student review and decision complete |
| Signed or acknowledged UAT result | `tests/uat-session-record.md` | Typed student-tester Accept acknowledgment recorded; no third-party signature claimed |
| Topic 3 interoperability, security, reliability, performance, usability and maintainability | evaluation matrix and SA9 | Complete for controlled scope; institutional acceptance not claimed |
| Topic 4 compare at least two architectures, disadvantages, recommendation and final diagram | Activity 2 ADR and diagrams | Complete |
| Sensitivity analysis | Activity 2 weighting cases | Complete |
| Topic 5 OpenAPI, repository/setup, configuration, data, tests, deployment, monitoring, limits, support and maintenance | `docs/openapi.yaml`, README, handover, AS3 | Complete for controlled scope |
| Preparation: branch and evidence folder | Week 17 folder created | Complete; feature branch omitted because Git mutations are user-owned |
| Preparation: bounded actors, trigger, inputs, validation, processing, outputs, dependencies and non-goals | reports, UAT plan and diagrams | Complete |
| Trust boundaries, credentials, sensitive data, logs, failures and human approvals | final diagrams and AS3 | Complete |
| Normal, invalid, unauthorized, dependency-failure and recovery criteria | UAT plan and technical dry run | Complete |
| Fictional data and example configuration without secrets | existing fixtures and `.env.example` | Complete |
| Flutter screen flow, validation, responsive behavior and API states | W17-APP-01 through W17-APP-19 plus regression | Complete technically and accepted by student tester |
| Exact build/environment/time and expected/actual evidence | logs, manifest, indices | Complete for technical dry run |
| Success and at least four adverse paths | 27 Laravel tests, 23 Flutter tests and browser evidence | Complete |
| Controlled failure, prediction, safe signal and recovery | initial failure/recovery record | Complete |
| Justified improvement and rerun | verifier dependency removed and rerun; DB service restored without code change | Complete; not mislabelled as UAT fix |
| Actual controlled-run fixes | `tests/uat-retest-record.md` | Two technical findings fixed and retested; not mislabelled as human-approved findings |
| Desktop and narrow workflow usability | prior real captures and current automated regression | Technical evidence complete; accepted by student tester |
| Activity 1 decision/test record, matrix and interpretation | `reports/activity-1-uat-acceptance.*` | Complete |
| Activity 2 comparison, scoring, sensitivity and interpretation | `reports/architecture-decision-record.*` | Complete |
| SA9 evaluation | `reports/SA9-integration-solution-evaluation.*` | Complete with student acceptance and external-authority limitation |
| AS3 technical solution report | `reports/AS3-advanced-technical-solution.*` | Complete with conditional handover |
| Final technical portfolio | reports, docs, diagrams, tests, logs, screenshots, source manifest and indices | Complete technically |
| Reflection prompts | `reports/reflection-preparation.*` | Final reflection confirmed by student on 2026-12-01 |
| AI and third-party acknowledgment | report acknowledgment | Present; instructor wording pending |
| DOCX/PDF and visual verification | rendered report set and artifact validation log | Complete; updated UAT record rerendered and visually checked |
| Instructor marking, viva and production approval | external actions | Pending; not claimed |

## Conditional completion

Technical implementation, evidence capture, fixes, documentation, student-tester acceptance, and reflection confirmation are complete. Week 17 may be submitted as a controlled educational result. It must not be called institutionally stakeholder-accepted: UAT-06 still requires a real coordinator/process-owner decision if the instructor requires that state-changing step, and production approval remains outside scope.
