# Final Evidence Index

Build: Week18 working tree based on a63da6e; exact source hashes in source/source-files.json. Real timestamps use Asia/Manila or explicitly labeled UTC. Prior evidence retains original dates/builds. See tests/prior-portfolio-audit.json for the 428-file source/prior-artifact structural audit; it does not replace prior visual review or human acceptance.

| ID | Artifact | Scenario and conclusion |
|---|---|---|
| W18-API | tests/final-api-results.json; tests/verify-final-api.py | 20/20 live HTTPS scenarios; normal/invalid/role/owner/duplicate/tamper/replay |
| W18-PHP | tests/phpunit-results.xml; logs/backend-tests.txt | 27 pass, 238 assertions; full existing backend regressions |
| W18-FLUTTER | logs/flutter-tests.txt; flutter-analysis.txt; flutter-build.txt | 23 pass, no analysis issues, release build; widget states and three widths |
| W18-AUTO | tests/automation-results.json; logs/automation-run.txt | 200.56 real seconds; four kinds; duplicate scan suppressed; success1/transient2/permanent1/timeout3 attempts; manual exceptions retained |
| W18-REC | tests/recovery-results.json; tests/rehearse-recovery.py | Isolated unavailable DB gives liveness200/readiness503; main readiness200 afterward |
| W18-TLS | tests/tls-results.json | TLS1.3 explicit CA validation; untrusted connection rejected; no OS trust change |
| W18-RUN | tests/final-execution-record.md | Actual environment, initial failures, predictions/observations, browser failure and recovery |
| W18-REQ | SUBMISSION_CHECKLIST.md; tests/requirement-sources.json | Full requirement mapping to original teacher DOCX locators/hashes |
| W18-DIAG | diagrams/annotated-architecture.mmd/.svg/.png/.pdf | Trust, credentials, logs, human authority, failure and maintenance annotations |
| W18-APPROVAL | tests/student-approval.json | Laurence approved reflection/contribution wording in this chat on 2026-12-02; no institutional or examination acceptance inferred |
| W18-DOC | reports/*.docx and matching PDFs | E3, demo/recovery/handover, defense/viva, two activities, reflection/contribution preparation; pending human claims labeled |
| W18-SOURCE | source/MANIFEST.md; source/source-files.json | Base revision plus exact source hashes; working-tree archive is a draft pending user source commit |
| W18-PRIOR | ../week-13..week-17/EVIDENCE_INDEX.md | Automation, security, hardening, deployment/performance and UAT evidence with historical limits |

## Actual screenshot register

Capture completion times and exact paths are recorded in screenshots/SCREENSHOT_METADATA.json. Desktop uses the actual default viewport; tablet/narrow sizes are explicit overrides reset afterward. HTTP browser captures are loopback development evidence, not HTTPS-browser evidence. Separate W18-TLS covers the controlled HTTPS API.

| ID | File | Behavior/code shown |
|---|---|---|
| W18-APP-01 | screenshots/app/W18-APP-01-client-validation.png | Empty sign-in validation before API call |
| W18-APP-02 | screenshots/app/W18-APP-02-student-follow-up-desktop.png | Student desktop; API-created consultation #10 completed with done action |
| W18-APP-03 | screenshots/app/W18-APP-03-request-validation.png | Agenda validation in actual request dialog |
| W18-APP-04 | screenshots/app/W18-APP-04-browser-request-saved.png | Browser-created consultation #11 saved successfully |
| W18-APP-05 | screenshots/app/W18-APP-05-adviser-confirmed.png | Assigned adviser confirmation of #11 |
| W18-APP-06 | screenshots/app/W18-APP-06-adviser-action-open.png | Adviser action saved and open for #11 |
| W18-APP-07 | screenshots/app/W18-APP-07-follow-up-done.png | #11 meeting completed and owned follow-up done |
| W18-APP-08 | screenshots/app/W18-APP-08-tablet-layout.png | Authenticated tablet layout, 768x1024 |
| W18-APP-09 | screenshots/app/W18-APP-09-narrow-layout.png | Authenticated narrow layout, 390x844 |
| W18-APP-10 | screenshots/app/W18-APP-10-panel-read-only.png | Assigned panel reads #11 without mutation controls |
| W18-APP-11 | screenshots/app/W18-APP-11-automation-retry-manual-review.png | Delivered records: transient attempt2 and four automation kinds; manual rows above viewport |
| W18-APP-12 | screenshots/app/W18-APP-12-coordinator-manual-review.png | Coordinator metrics and permanent/exhausted manual-review records; no human resolution executed |
| W18-APP-13 | screenshots/app/W18-APP-13-simulated-updates.png | Student-visible simulated progress/deadline receipts |
| W18-APP-14 | screenshots/app/W18-APP-14-network-failure.png | Controlled stopped-API network failure; actionable feedback |
| W18-APP-15 | screenshots/app/W18-APP-15-timeout-feedback.png | Unreachable-database fixture; bounded client timeout feedback |
| W18-APP-16 | screenshots/app/W18-APP-16-safe-server-error.png | Missing-schema fixture; safe server error with correlation ID; no details exposed |
| W18-APP-17 | screenshots/app/W18-APP-17-browser-recovered.png | Normal API restored; student dashboard usable after failure |
| W18-SRC-01 | screenshots/source/W18-SRC-01-automation-trigger-source.png | Actual Automation.php source; no generated/mock screenshot |
| W18-SRC-02 | screenshots/source/W18-SRC-02-bounded-retry-source.png | Actual Automation.php source; no generated/mock screenshot |

## Backup and limits

Use the E3 PDF, PNG files and JSON/logs offline; state their date/build if the live environment fails. Backup files are packaged locally; transfer to a second device has not been performed. The technical browser run is automation, not student oral practice, UAT by new stakeholders or an examination. No real email/SMS, production identity, institutional acceptance, restored database backup or peak-readiness improvement is claimed.


## User manual addendum

W18-MANUAL: manual/Thesis-Consultation-Reminder-System-User-Manual.docx and matching PDF. Prepared 2 December 2026 for released v6.0.0. All 16 pages visually inspected; 11 original embedded images retain 1 December capture dates. See manual/coverage.json, screenshot-register.json and artifact-qa.json. Documentation-only addition after release; no new execution or assessment claim.
