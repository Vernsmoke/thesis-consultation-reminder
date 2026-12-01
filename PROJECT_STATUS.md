# Project Status

## Illustrated user manual addendum 2026 12 02

- Created the requested complete manual at submissions/week-18/manual/Thesis-Consultation-Reminder-System-User-Manual.docx and matching PDF: 16 pages with 11 actual embedded application captures.
- Covers all four roles, sign-in/out, UTC time input and Manila display, request/status/confirmation/cancellation/completion, action creation/follow-up, panel reading, coordinator handling, all notification kinds, secure exchange, responsive use, troubleshooting, help and daily checks.
- Cross-checked instructions against Flutter/API/configuration and visually inspected all 16 final pages. Contents page numbers, image hashes/alt text, document structure and exact private-secret exclusion checks passed. See manual/artifact-qa.json, coverage.json and screenshot-register.json.
- Screens retain genuine 1 December capture dates; manual prepared 2 December. No new browser execution is claimed. User explicitly authorized committing and pushing the manual addendum. The manual and supporting records are included in the same documentation commit as this status update. No application change, tag movement or historical release-archive replacement is involved. Submit the standalone manual alongside the published portfolio.



## Published Week 18 update — 2026-12-02

- The user explicitly authorized agent Git operations by asking to push. Four reviewed groups were committed as `cac35b4`, `3d8a128`, `c8b63c5`, and `69aed39`.
- `master` was pushed and read-only remote verification confirmed source commit `69aed39de7f73468269780583a2ef9ee5edd7e54`. Annotated `v6.0.0` was pushed; object `b77265d2afb8d8f9377ed338fa1d174d3f131102` resolves to that source commit.
- Both final archives were regenerated from the exact committed revision and independently checked against Git bytes, CRC and source hashes. See `submissions/week-18/source/RELEASE.md` and `RELEASE.json` for final filenames, hashes and provenance. They supersede the precommit draft status below.
- A later documentation-only commit records publication and is pushed on master; the source tag is intentionally unchanged. No unrelated untracked files, private data, dependencies or ZIPs were staged.
- Preparation materials and student-approved reflection are complete. Real authorized peer review, oral practice/examination/viva and instructor/institutional decisions remain external actions where required.

The following sections preserve the verified prepublication checkpoint and its historical pending state.

## Current authorized milestone

- Laurence Matthew B Manuel, BSIT 3A. Individual Project 29, Thesis Consultation Reminder System.
- Workspace: `C:/Users/Laure/Documents/ChatGPT/IPT`. Stack: Flutter Web, Laravel API, XAMPP MariaDB.
- Week 18 E3 preparation: technical verification, preparation materials and student-approved reflection complete; actual assessment/release actions below remain pending. No unrelated feature or schema expansion.
- Execution/screenshots/document drafting: 2026-12-01 Asia/Manila. Final handoff/package reconciliation: 2026-12-02. Actual evidence timestamps are preserved; nothing is backdated.

## Verified Git state

- Branch `master`; HEAD/local `origin/master`: `a63da6e94bca217509f95c4c5f01a59f8c2be517`. Read-only remote verification confirmed that same branch SHA.
- Remote `origin`: `https://github.com/Vernsmoke/thesis-consultation-reminder.git`.
- Annotated `v5.0.0` object `f1f893e9532114d10a511dd1beeff8c4e40c6309` dereferences to `eefc856e4c8afe38d4bbf2e7c467cd248e19b42b`. Existing tags, including `v4.0.0`, were not moved.
- `v6.0.0` did not exist locally/remotely at verification. No Week 18 staging, commit, tag, push, branch change or other Git mutation was performed by the agent.
- Tracked Week 13â€“17 evidence hashes remain unchanged. Unrelated untracked `docs/MAC_SETUP_CHECKLIST.md`, earlier Week 16 render logs and `tools/extract_docx_structure.py` remain excluded. Ignored caches/tmp/archives are excluded from commit groups.

## Week 18 completed work

- Read original teacher DOCX sources: full Module 18, common guide requirements and Project 29. Preserved hashes/locators, not full teacher documents.
- Audited 428 tracked application/shared-document/prior-evidence files through source/text reading, DOCX/PDF extraction, image decoding and hashing. This structural/content audit is not a new UAT or retrospective acceptance.
- Prepared 118 requirement rows covering objectives/web foundation; five topics/core concepts/decisions; all hands-on steps/quality gates; both activities; E3/weights/conditions; rubric/reflection/completion; Project 29 final outputs.
- Corrected stale Week 15 UI banner and contradictory README security/UAT statements. Application change is descriptive text only; existing behavior and schema remain intact.
- Rehearsed student request/agenda, adviser confirmation/action, meeting completion, owned follow-up, panel read-only, coordinator automation/manual-review and simulated receipts. Saved 17 actual app screenshots and two actual source screenshots with metadata.
- Checked desktop, tablet 768x1024 and narrow 390x844 browser layouts; widget coverage includes 390/768/1440. Keyboard focus, labels and status checked. Full assistive-technology/cross-browser certification is not claimed.
- Prepared E3 review/evidence map, demo/recovery/backup/handover guide, annotated architecture, defense/viva sheet and two activity preparation records/interpretations. On 2026-12-02, at the student's request, filled all four reflection answers and an individual contribution statement using recorded evidence and previously confirmed Week 17 understanding. Laurence approved the AI-assisted reflection/contribution wording through typed chat approval on 2026-12-02. This is student acknowledgment, not an independent-viva result or institutional approval.
- Six DOCX and six matching PDFs, 13 pages total, rendered and visually inspected; diagram exports inspected. Table/font/page-flow defects corrected. User expressly authorized installed LibreOffice because bundled renderer was absent. Visual-review hashes bind the observation to exact artifacts.
- Prepared allowlisted source/portfolio packaging and four coherent explicit user commit groups. Commands organize the final working tree and do not imply historical intermediate builds.

## Verification and recovery

- Laravel: 27 tests, 238 assertions pass; dedicated `_test` schema; real logs and PHPUnit XML retained.
- Flutter: 23 tests pass; analysis clean; release web build succeeds.
- Live HTTPS API: 20/20 expected scenarios pass: normal workflow, invalid input, authentication/authorization, owner denial, missing entity, duplicate/replay/conflict, tampering and secure-exchange replay.
- TLS 1.3 validates with explicit isolated CA and rejects absent trust. No browser-warning bypass or root-store change. New private test material expires 2026-12-08 UTC and remains ignored.
- Automation: 200.56 real seconds, four kinds and idempotent scans. Success one attempt/receipt; transient recovery two attempts/one receipt; permanent manual review at one attempt; persistent timeout manual review at three. No human resolution invented.
- Isolated DB failure: liveness 200/readiness safe 503; main readiness 200 afterward. Actual browser checks additionally show stopped-API network feedback, bounded timeout, safe missing-schema server error/correlation, then successful restored login/read. Normal environment restored and signed out.
- OpenAPI: 11 expected operations, none missing. Secret scan found no generated-secret match; artifact checks include DOCX/PDF text and provenance.
- Initial stopped DB, expired certificate, sandbox/listener, automation-input and render/layout failures remain in `submissions/week-18/tests/final-execution-record.md`.

## Submission-readiness review

- Student approval is recorded; the four changed rendered pages were inspected again. See `submissions/week-18/SUBMISSION_READINESS.md`.
- The repeatable independent ZIP audit is `submissions/week-18/tests/check-submission.py`; its ignored result is `artifacts/week-18/submission-readiness-check.json`. It checks exact archived bytes, source provenance, exclusions and reviewed commit paths. A working-tree preparation package cannot certify a committed/tagged release.

## Packaging and reviewed commits

- Source manifest/inventory: `submissions/week-18/source/`. Archives are local ignored outputs under `artifacts/week-18`, labeled `working-tree-draft` until committed provenance is available.
- Both local ZIPs were produced and passed archive-integrity checks: `project29-source-working-tree-draft.zip` (124 source files plus embedded manifest) and `project29-final-portfolio-working-tree-draft.zip` (source, historical evidence and final preparation). The local package manifest records sizes/hashes; no ZIP was staged or committed.
- Builder validates artifacts/provenance before ZIP creation and excludes .git, dependencies, builds/caches/tmp, private config/keys, databases, secret logs and teacher documents.
- After student commits, `package-final.py --source-ref HEAD` reads exact committed bytes and creates new archives with the full SHA in their embedded manifest; it does not mutate Git.
- `docs/week-18-git-commands.ps1` provides four reviewed groups: app/shared guidance; verification/evidence; E3 portfolio; provenance/handoff. Exact paths/messages/checks, annotated v6.0.0 command, and actual `origin master` / tag pushes are supplied for the student only.

## Prior continuity and operating limits

- Week 17 technical portfolio/two fixes were completed, committed and pushed. Laurence genuinely typed Accept and confirmed his Week 17 reflection on 2026-12-01. Week 18 personal wording was separately approved on 2026-12-02; neither student acknowledgment establishes coordinator/institutional acceptance.
- UAT-06 coordinator authority/acknowledgment remains conditional if the instructor requires it. No external feedback/signature fabricated.
- Week 16 ordinary workload passed; peak throughput 6.648 rps missed the 8 rps target. Final functional tests do not erase that failure.
- Controlled educational prototype only: simulated transport, manual supervision, single machine. Broader use requires maintained multi-worker capacity evidence, alerts/supervision, encrypted backup restoration, institutional identity/privacy approval, certificate/secret lifecycle and approved real notification transport.

## Pending human actions and next step

1. Completed: Laurence approved the filled reflection/contribution statement in this chat on 2026-12-02. The exact typed acknowledgment and limited scope are recorded in tests/student-approval.json. No unanswered reflection prompts or pending student-wording approval remain; the proposed modification exercise is not misrepresented as performed.
2. Obtain instructor authorization before Activity 1 peer learning. No peer contacted or other student's submitted content created.
3. Conduct real timed oral practice if required; eight-minute script is preparation only.
4. Perform actual examination/demonstration/panel evaluation/independent viva. Only real participants/instructor supply outcomes, marks, acknowledgments or signatures.
5. Apply required template/AI wording/coordinator acknowledgment. Exact Week 18 deadline/template has not been supplied and is not invented.
6. Student reviews/executes commit, package-regeneration, tag and push commands; confirm Git state afterward before recording a committed release.

Resume Week 18 for corrections to the drafted personal statement or authentic assessment evidence. Technical preparation alone does not establish completion of the examination or entire course assessment.
