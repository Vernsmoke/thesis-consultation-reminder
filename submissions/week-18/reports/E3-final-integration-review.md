# E3 Final Integration Review

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. 1 December 2026, Asia/Manila. Target v6.0.0; uncommitted working tree based on a63da6e.

## Recommendation and scope

The solution is technically verified for a controlled educational demonstration. Laurence approved the Week 18 reflection and contribution statement on 2 December 2026. Examination, panel evaluation, viva performance and institutional acceptance remain external actions. No production-readiness claim is made.

The continuous Flutter Web, Laravel and XAMPP MariaDB application supports student requests, adviser schedule confirmation, agenda, meeting status, action items and student follow-up. Panel members read assigned records. Coordinators supervise the workflow and handle retained notification exceptions. Transport is simulated; no email or SMS is sent. Document management, grading, plagiarism detection, live video and production integrations remain outside scope.

## Final verification

- Laravel: 27 tests, 238 assertions pass. The suite uses the dedicated thesis_consultation_w13_test schema.
- Flutter: 23 tests pass, analysis reports no issues, and the release web build succeeds. Widget checks cover 390, 768 and 1440 widths, loading, empty, success and safe errors.
- Live HTTPS: 20/20 API scenarios pass, including owner follow-up, panel denial, 401, 403, 404, 409, 422, duplicate replay, tampering and secure-exchange replay.
- TLS: explicit isolated CA validation negotiates TLS 1.3; a client without the trust anchor rejects the certificate.
- Recovery: an isolated unreachable-database fixture keeps liveness at 200 and readiness at safe 503. The main application remains ready at 200 afterward.
- Prior portfolio audit: 428 tracked source/document/evidence files read or structurally inspected; no archive/image errors. This audit supplements historical visual checks and does not create new participant acceptance.

## Findings and improvements

Preflight found the database stopped and the earlier localhost certificate expired. The database was restored without changing schema, credentials or expectations. A new isolated short-lived test certificate was provisioned outside Git. Initial sandbox/server connection failures and the browser input-method mismatch are preserved in the final execution record. The working Node test gateway replaced unreachable Python listeners; no security barrier was bypassed.

The UI still advertised Week 15, and README paragraphs contradicted later UAT and security evidence. The banner now states the enduring controlled-data/simulated-delivery boundary; current documentation distinguishes historical milestone statements from final state. No workflow or schema feature was added.



# Course evidence map

Every path below is relative to the repository root. Week 18 records identify this working tree; prior records retain their original dates and builds. Screenshots show visible state, while tests and audit records establish backend behavior.

| Requirement and decision | Implementation, evidence and limitation |
|---|---|
| Bounded integration and screen flow | backend/app/Http/Controllers/ConsultationController.php; frontend/lib/main.dart; submissions/week-13/diagrams. Final browser consultation #11 and live API F03-F14. No thesis files or grading. |
| Secure exchange and access | ApiContext.php; SecureExchange.php; docs/openapi.yaml. Week 18 F01, F06-F07, F10 and F17-F20; PHPUnit adds expired/wrong/missing-key cases. Keys remain backend-only. Shared-key GCM does not provide nonrepudiation. |
| Automation and reliability | Automation.php and SimulatedTransport.php; docs/automation.md; Week 18 tests/automation-results.json. All four trigger types, unique events, transactional receipts, bounded retries and manual review. External delivery is unverified. |
| Testing and hardening | Week 15 defect records and traceability matrix; final Laravel/Flutter logs and Week 18 final-api-results.json. The original weaknesses and reruns are retained. No defects were deliberately introduced. |
| Performance and deployment | Week 16 performance-raw.csv, performance-summary.json and recovery records. Ordinary use passed; peak 6.648 rps missed the 8 rps target. Final recovery rerun does not replace the historical workload measurement. |
| UAT and architecture | Week 17 uat-session-record.md and architecture-decision-record.md. Laurence supplied typed student acceptance. Coordinator authority and institutional acceptance are not inferred. |
| Maintenance and handover | docs/week-17-handover.md; final demonstration/recovery guide. Local supervision, certificate renewal and backup responsibilities remain explicit. |
| Examination and contribution | defense-viva-preparation.docx, reflection-contribution-preparation.docx and Activity1/2 packets. These prepare the student; no oral result or independent competence is certified. |

## Backup evidence

Open EVIDENCE_INDEX.md, this PDF, actual PNG captures and final test JSON offline. If live services fail, state that the live path is unavailable, show the last recorded result with its date/build, then explain the recovery checks. Stored captures are historical evidence, never a live success substitute. A source archive contains no credentials or installed dependencies; rebuilding needs private local configuration.



# Readiness and assessment boundaries

## Before the demonstration

1. Confirm scope, fictional data, build and date. Git remains the student's responsibility.
2. Require /up = 200 and /ready = 200; confirm the browser API URL and explicit CORS origin.
3. Verify certificate expiry/trust; never bypass warnings. Browser captures are loopback HTTP development evidence; separate HTTPS API tests do not prove a trusted HTTPS browser deployment.
4. Supervise the scheduler/tick, verify a simulated receipt and retain human-review alerts. Never reset attempts or claim real delivery.
5. Open the diagram, contract, results and offline backup. Keep private configuration and credentials off screen.

## Assessment preparation mapping

The concept check carries 15 percent, guided laboratory 35 percent, adverse practical test 25 percent and technical portfolio/report/viva 25 percent in Module 18. These weights are criteria, not awarded marks. E3 includes analytical preparation, final demonstration, panel review, defense, individual viva, portfolio verification and reflection.

The rubric maps technical correctness to the normal/validation/access tests; evidence quality to repeatable results and preserved failures; security/reliability to protected exchange, durable retries and residual risks; documentation to matching setup/contract/diagrams/runbooks; and professional defense to evidence-based explanation. Only the real viva can establish independent explanation. The full criterion mapping is in SUBMISSION_CHECKLIST.md.

## Human actions still required

The student has approved the reflection/contribution statement. Examination, panel review and viva remain human actions. Peer review needs instructor authorization; timed oral practice is prepared only. Prescribed template/AI wording and required coordinator acknowledgment remain external. The source package is a working-tree draft; v6.0.0 has not been created.

## Attribution

Requirements: original Module 18 and Project Guide common scope/Project 29, indexed in the checklist. AI assisted code, tests, drafting and evidence organization. Framework, database, cryptographic and document-library authors are acknowledged; institutional wording still applies.
