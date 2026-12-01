"""Build Week18 preparation documents from evidence; never invent human results."""
from pathlib import Path
import importlib.util, json, hashlib, subprocess, re, argparse
from datetime import datetime,timezone,timedelta
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[3]
W=ROOT/'submissions/week-18'
REPORTS=W/'reports'
STAMP=datetime.now(timezone(timedelta(hours=8))).isoformat()
HEAD=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
spec=importlib.util.spec_from_file_location('parser',ROOT/'submissions/week-15/tests/build-reports.py')
parser=importlib.util.module_from_spec(spec);spec.loader.exec_module(parser)

def write(rel,text):
 p=W/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')

common='Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. 1 December 2026, Asia/Manila. Target v6.0.0; uncommitted working tree based on '+HEAD[:7]+'.'

reports={
'E3-final-integration-review':f'''# E3 Final Integration Review

{common}

## Recommendation and scope

The solution is technically verified for a controlled educational demonstration. Laurence approved the Week18 reflection and contribution statement on 2 December 2026. Examination, panel evaluation, viva performance and institutional acceptance remain external actions. No production-readiness claim is made.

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

---PAGE---

# Course evidence map

Every path below is relative to the repository root. Week18 records identify this working tree; prior records retain their original dates and builds. Screenshots show visible state, while tests and audit records establish backend behavior.

| Requirement and decision | Implementation, evidence and limitation |
|---|---|
| Bounded integration and screen flow | backend/app/Http/Controllers/ConsultationController.php; frontend/lib/main.dart; submissions/week-13/diagrams. Final browser consultation #11 and live API F03-F14. No thesis files or grading. |
| Secure exchange and access | ApiContext.php; SecureExchange.php; docs/openapi.yaml. Week18 F01, F06-F07, F10 and F17-F20; PHPUnit adds expired/wrong/missing-key cases. Keys remain backend-only. Shared-key GCM does not provide nonrepudiation. |
| Automation and reliability | Automation.php and SimulatedTransport.php; docs/automation.md; Week18 tests/automation-results.json. All four trigger types, unique events, transactional receipts, bounded retries and manual review. External delivery is unverified. |
| Testing and hardening | Week15 defect records and traceability matrix; final Laravel/Flutter logs and Week18 final-api-results.json. The original weaknesses and reruns are retained. No defects were deliberately introduced. |
| Performance and deployment | Week16 performance-raw.csv, performance-summary.json and recovery records. Ordinary use passed; peak 6.648 rps missed the 8 rps target. Final recovery rerun does not replace the historical workload measurement. |
| UAT and architecture | Week17 uat-session-record.md and architecture-decision-record.md. Laurence supplied typed student acceptance. Coordinator authority and institutional acceptance are not inferred. |
| Maintenance and handover | docs/week-17-handover.md; final demonstration/recovery guide. Local supervision, certificate renewal and backup responsibilities remain explicit. |
| Examination and contribution | defense-viva-preparation.*, reflection-contribution-preparation.*, and Activity1/2 packets. These prepare the student; no oral result or independent competence is certified. |

## Backup evidence

Open EVIDENCE_INDEX.md, this PDF, actual PNG captures and final test JSON offline. If live services fail, state that the live path is unavailable, show the last recorded result with its date/build, then explain the recovery checks. Stored captures are historical evidence, never a live success substitute. A source archive contains no credentials or installed dependencies; rebuilding needs private local configuration.

---PAGE---

# Readiness and assessment boundaries

## Before the demonstration

1. Confirm the approved individual Project29 scope, fictional dataset, branch/revision and actual date. Do not create a feature branch or commit through automation; Git remains the student's responsibility.
2. Start MariaDB and Laravel; require /up=200 and /ready=200. Run the repeatable final tests and retain nonzero exits. Open the approved browser origin and confirm its API URL and CORS allowlist.
3. Check local certificate expiry and explicit trust before HTTPS. Never bypass a warning. Week18 browser captures use the documented HTTP loopback development origin; separate HTTPS API evidence proves transport validation for the controlled gateway, not a trusted HTTPS browser deployment.
4. Start the scheduler or run one supervised consultations:tick. Verify a simulated receipt and retained manual-review record. Never reset attempts or claim real delivery.
5. Open the annotated architecture, OpenAPI, final JSON/logs, offline PDF and backup images. Keep passwords, tokens, .env and private keys off screen.

## Assessment preparation mapping

The concept check carries 15 percent, guided laboratory 35 percent, adverse practical test 25 percent and technical portfolio/report/viva 25 percent in Module18. These weights are criteria, not awarded marks. E3 includes analytical preparation, final demonstration, panel review, defense, individual viva, portfolio verification and reflection.

- Technical correctness: normal request-to-follow-up path, authoritative validation and role boundaries link to final API and browser evidence.
- Evidence and testing: predictions, actual results, timestamps, reproducible scripts and preserved failures link to the final execution record.
- Security and reliability: HTTPS/authenticated encryption, safe logs, durable retries and residual risks link to the defense brief and tests.
- Documentation: README, OpenAPI, annotated architecture, recovery and bounded handover match the source.
- Professional defense: question prompts connect requirements, alternatives, source, results and limits. Only the real viva can establish independent explanation.

## Human actions still required

The student must provide factual Week18 reflection/contribution input and perform the actual demonstration, examination and viva. Activity1 peer contact requires instructor authorization under the individual-project rule. Activity2 is a timed script, not a recorded practice session. Instructor templates, AI acknowledgment wording, marks and any required coordinator acknowledgment remain external. The final working-tree package is prepared with provenance; v6.0.0 is not yet created.

## Attribution

Requirements: original PFEBSIT002 Weeks13-18 Student Module, Module18, topics1-5, hands-on parts1-3, activities1-2, assessments and rubric; original 35 Project Options Guide, common requirements and Project29. These teacher documents are not redistributed. AI assisted implementation, testing, drafting and evidence organization. Flutter, Laravel, MariaDB, PHP OpenSSL, testing/document libraries and their authors are acknowledged. Student review and institutional acknowledgment rules still apply.
''',
'demonstration-recovery-handover':f'''# Final Demonstration and Recovery Guide

{common}

## Rehearsal contract

This is a technical rehearsal plan with separately observed computer-assisted execution. It is not an examination transcript or a student oral-practice result. Use only example.test accounts and clearly fictional agendas. Require a normal transaction and four adverse outcomes before calling the technical rehearsal successful.

## Twelve-minute demonstration

| Time | Action and visible evidence |
|---|---|
| 0:00-1:00 | State the problem, bounded workflow, roles, source identity, fictional data and simulated transport. Show the annotated architecture and /ready result. |
| 1:00-3:00 | Student submits empty fields to show validation, then creates a future UTC consultation with agenda, adviser and optional panel. Record the new ID; require saved success and requested state. |
| 3:00-5:00 | Sign out and sign in as assigned adviser. Confirm schedule, add a future action and show confirmed/open state. Server validation remains authoritative. |
| 5:00-6:00 | Run one supervised scheduler tick; show a simulated reminder and correlation-linked audit. It must be a genuine due event. Explain 24-hour reminder, 30-minute missed grace, action deadlines and 17:00 Manila daily summaries. |
| 6:00-7:00 | Mark the fictional consultation completed as adviser; student completes the owned action. Show completed/done after refresh. This is a fictional test, not a real meeting outcome. |
| 7:00-8:00 | Panel sees assigned data without mutation controls. Use final API F07 and F10 to prove forbidden mutation and other-owner denial. UI hiding alone is insufficient. |
| 8:00-10:00 | Coordinator views metrics, retry and manual-review records. Show the real-time transient recovery and permanent/exhausted outcomes. Do not close a real manual-review record without authorized human action. |
| 10:00-11:00 | Run isolated failure fixture: /up=200, /ready=503, no secret error detail; return to main /ready=200. Show the prepared offline evidence if live services are unavailable. |
| 11:00-12:00 | Interpret regression counts, peak-throughput limitation, maintenance ownership and next verification. Leave time for questions; never claim the panel accepted the result. |

## Observable acceptance criteria

Each normal mutation returns its documented 200/201 and appears after refresh. Invalid requests return422; missing token401; forbidden role/owner403; unknown entity404; duplicate conflicts/invalid transitions409. Replayed identical create returns the original ID. The isolated dependency failure produces safe503 without changing the main dataset. Final API tests use a ten-second bound; small local timings do not establish capacity or an availability SLA.

---PAGE---

# Recovery and bounded handover

## Prepared failure and fallback

Run tests/rehearse-recovery.py with the bundled Python runtime from the repository root. It launches an isolated Laravel instance on8001 with unreachable database port65530, captures liveness/readiness and terminates its own fixture. The primary environment is never redirected. The prediction is recorded before the probes. Final tests/recovery-results.json records the actual safe503 and main200.

If the primary service actually fails, stop the affected demonstration, note the time and correlation reference, preserve safe logs, and distinguish process health from database readiness. The local operator restores the existing dependency and reruns readiness, login and read checks before resuming. Rerun consultations:tick only after recovery; retain attempts and manual-review state. Never delete work or substitute a screenshot while calling it live.

Backup order: final PDF and evidence index; Week18 screenshots; final API, automation and recovery JSON; prior Week13-17 evidence with original dates. Explain the limitation if an offline viewer or backup device is unavailable. A second-device or removable-drive transfer has not been performed or claimed.

## Operations and maintenance ownership

- Student owner: review source/evidence, provide personal reflection, perform Git/release actions and independently explain the solution.
- Assigned adviser: confirm schedules, record meeting status and define actions. Student owner completes follow-up; panel reads assigned consultations.
- Coordinator: inspect manual-review queue and record an actual human handling decision. Automated test resolution proves code behavior only.
- Local maintainer: supervise MariaDB, API and scheduler; inspect readiness, queue age and safe logs each session; patch dependencies with regression evidence; rotate private configuration and short-lived certificates before expiry.
- Institutional owner/instructor: decide authorized data, participant scope, deployment/acceptance and examination outcomes. These powers are not inferred from student technical acceptance.

## Handover limit and next work

Handover covers the controlled educational prototype, setup/example configuration, API contract, test scripts, diagrams, evidence and runbooks. No production secrets or databases are packaged. Setup needs the existing private fixture password or a newly chosen local password and server-only key provisioning.

Before broader use, an authorized owner must verify peak capacity with maintained multi-worker staging, supervised restart, centralized alerts, encrypted backup restoration and recovery targets, institutional identity/privacy, certificate/secret lifecycle and real notification transport. Week16 achieved6.648rps against8rps; a successful final functional run cannot erase that failure. No actual database-restore rehearsal or production approval is claimed.

## Release and source provenance

Use source/MANIFEST.md and the reviewed docs/week-18-git-commands.ps1. The local source snapshot identifies the exact base commit and per-file hashes for the uncommitted final polish. It is labeled a working-tree draft. After the student creates the source commit, regenerate from that commit and record its full SHA. Do not call the current ZIP v6.0.0 before the tag exists. Never move previous tags.
''',
'defense-viva-preparation':f'''# Architecture Defense and Viva Preparation

{common}

## Architecture and trust boundaries

The exported annotated architecture is diagrams/annotated-architecture.png, with editable Mermaid and SVG source. Flutter is a public client and owns interaction, labels, validation and state feedback. Laravel owns identity, role/assignment checks and authoritative business rules. MariaDB stores consultations, actions, hashed sessions, unique request keys, outbox events, receipts and audits. An operator-owned scheduled command scans trusted database state; a browser cannot trigger the worker.

The HTTPS gateway terminates local TLS and forwards over loopback HTTP. Week18 browser evidence uses the explicit development origin while separate HTTPS tests validate the gateway. Neither mode is a production deployment. The private server keyring and .env are excluded from the source archive. Logs carry event/entity/correlation metadata instead of request bodies or secrets.

## Decision record and alternatives

Question: how can the final demonstration remain reproducible and explainable without introducing new unverified infrastructure?

Select the existing modular Laravel application, relational outbox and controlled live demonstration with offline evidence fallback. A managed multi-worker staging alternative could improve supervision and capacity, but needs hosting, owner, credentials, privacy decisions, migration and fresh tests. Client timers are simpler but cannot run reliably after the browser closes and cannot own privileged work.

Functional fit and available skills favor the existing stack. Server authorization and backend keys meet the current security boundary. Durable rows and transactional simulated receipts support recovery. Single-host capacity is limited, effort remains low, the local operator owns supervision, and existing scripts make verification feasible. The selected option accepts a single failure domain, manual operations and certificate maintenance. Review it when capacity, deployment, data or transport changes. Week17 weighted evidence selects the current architecture440to345 for controlled UAT, but capacity-heavy weighting reverses the result385to410.

## Security and reliability explanation

Password verification uses framework hashing; sessions store SHA256 hashes of random bearer tokens with two-hour expiry. Roles come from the stored actor. The secure exchange uses PHP OpenSSL AES256GCM, random12-byte nonce,16-byte tag and authenticated metadata. Five-minute expiry and unique accepted message IDs address freshness/replay; encryption alone does not. Keys remain outside Flutter and source. Shared-key authenticated encryption does not establish independent nonrepudiation.

Unique user/request keys prevent duplicate creates and reject changed payloads. Unique event keys prevent duplicate scan work; row locks and one unique receipt protect simulated delivery. Three total attempts use60x2^(attempt-1) seconds plus0-15seconds jitter. Permanent failures stop immediately for manual review. A batch stops after three transient outcomes. These local transactions cannot guarantee exactly-once effects at an external email/SMS provider.

---PAGE---

# Evidence-grounded viva sheet

Use each prompt to trace a requirement, source location, test, rejected alternative and limitation. Speak in your own words; these are study prompts and reasoning anchors, not a recorded oral defense.

1. Trace a request from Flutter requestDialog through Api.call, ApiContext, ConsultationController.store and the database. Explain server validation, ownership and the idempotency transaction. Evidence: F02-F05 and WorkflowTest.
2. Why does a panel mutation fail even if a caller constructs the request manually? Trace visible/item and transition; compare UI hiding with trusted authorization. Evidence: F07 and owner/role regressions.
3. What happens when a request times out after saving? Explain retaining the same idempotency key; compare a safe replay with a new-key duplicate. For action writes without a key, inspect current state before retrying.
4. Diagnose /up200 and /ready503. Identify the database dependency, inspect the safe error and retained logs, then propose readiness/login/read checks after restoration. Do not infer data loss from a liveness result.
5. Interpret a transient event's attempts and available_at. Explain why an early tick does not retry, why the final receipt count is one, and why three total attempts is bounded. Evidence: real automation JSON plus unit clock-travel tests, clearly distinguished.
6. Explain how a permanent or exhausted failure becomes actionable without claiming delivery. Who may resolve it? Distinguish automated fixture tests from a real coordinator decision.
7. Why are hashing, TLS and GCM different controls? Identify what each protects, why Flutter cannot protect a service key, and how replay is rejected separately from authenticated decryption.
8. Interpret Week16 peak6.648rps against8rps with zero errors and p95under2seconds. Throughput still fails; zero observed errors does not prove adequate capacity. Propose measured staging work without claiming it already succeeds.
9. Explain the Week17 architecture score reversal when priorities change. Identify the operational owner and evidence still needed for managed staging.
10. Identify a source file you can independently explain and safely modify. Demonstrate a small change only if requested in the actual viva, rerun the relevant tests and acknowledge AI assistance. This claim must come from the student.

## Uncertainty and ethical response

When evidence is missing, state what is known, what is uncertain and the next bounded test. Do not guess a production guarantee, instructor rule, stakeholder reaction or personal experience. Keep the approved Project29 scope and fictional data visible. Instructor closed-resource directions override this preparation packet during examination.
''',
'activity-1-peer-review-preparation':f'''# Activity 1 Authorized Peer Review Preparation

{common}

## Status and authority

Prepared only. No peer was contacted, no other student's artifact was accessed and no peer review is claimed. The Project Guide's individual-work rule requires explicit instructor authorization for limited peer learning that does not contribute submitted content. Module18 asks for another team's evidence-map/demo red-team review; the individual-project restriction controls execution. The student must confirm the permitted scope with the instructor before using this sheet.

## Decision and approach comparison

Question: how can evidence gaps be identified while preserving individual authorship? Select an instructor-bounded review of claim traceability using controlled data and no implementation/document edits for another student. An unrestricted reciprocal editing session could produce faster fixes but conflicts with the individual boundary and risks copied submitted content. Independent self-review is safe preparation but does not fulfill the actual peer task.

Assumptions: an approved peer-learning session, approved artifacts, no credentials or personal records, a defined reviewer and owner, and instructor acceptance authority. Functional fit favors reviewing claims; security/privacy require minimized exports; reliability requires reproducible failures; performance conclusions need raw measurements; effort should remain bounded; students need evidence-reading skills; each author owns changes; verification uses repeatable requests. Disadvantages include limited context, possible missed defects and reliance on instructor-defined boundaries.

## Review matrix to use only when authorized

| Check | Reviewer prompt and expected safe result |
|---|---|
| Unsupported claim | Can a requirement be traced to a decision, source, executed test and limitation? Flag absent evidence rather than accepting appearance. |
| Missing adverse test | Ask for invalid input, forbidden role, unavailable dependency and recovery predictions/results. If absent, mark the claim unsupported. |
| Unclear ownership | Identify who confirms schedules, resolves failures, maintains secrets and accepts the result. Never infer institutional approval. |
| Recovery gap | Ask how pending work, duplicates, retry limits and human exceptions survive failure. Require a bounded repeatable procedure. |
| Demonstration stability | Check data, roles, timing, environment preflight, backup evidence and honesty if the live path fails. |

Applicable source/config changes: none for this preparation activity. Do not create another student's submitted work. Repeatable verification: reviewer records an evidence ID and rerun command; author independently evaluates the finding. Record actual authorization, participants, time, artifact revision, prediction, observation, disposition and acknowledgment only after the real session.

---PAGE---

# Activity 1 Interpretation

## Observed facts

The original Module18 requires a peer red-team review of an evidence map and demonstration plan. The original Project Guide defines individual work and permits collaboration only within expressly authorized limited peer learning. No instructor authorization or peer artifact was supplied for Week18. This packet contains a review matrix and execution boundaries; it is not a completed peer-review record.

The final self-audit of this project identified concrete claims that require careful treatment: previous throughput missed the declared peak target; student UAT acceptance does not establish coordinator/institutional acceptance; browser screenshots cannot prove backend transactions; an expired certificate is a setup failure; and prepared oral answers do not prove independent viva performance. The repository preserves these distinctions in the final evidence map and readiness checklist.

## Reasoned conclusions

An authorized traceability review can expose unsupported claims without adding code or authored content to another student's submission. Its value depends on checking a specific assertion against its underlying artifact and repeatable procedure. Reviewing visual polish alone would miss ownership, data integrity and recovery gaps. A self-review is useful preparation but cannot be relabeled as the peer activity.

The selected limited approach fits the approved educational problem, minimizes data disclosure and preserves implementation ownership. Its disadvantage is incomplete context: a reviewer may misunderstand the author's constraints or miss defects without a permitted live rerun. It also introduces work to record authorization and separate observations from recommendations.

## Recommendations and remaining action

Obtain the instructor's exact peer-learning scope, use only approved sanitized artifacts and record the real session. For an adverse case, predict forbidden mutation rejection before the owner reruns an approved test; record the actual response and absence of unauthorized change. Never execute attacks outside the approved environment. Ask the author to own every disposition and fix.

One realistic improvement is an evidence-ID checklist that flags missing tests before discussion. This project's final evidence index provides that structure. The student must report Activity1 as prepared/pending until the actual authorized review occurs. No claim of production readiness, peer agreement or instructor acceptance follows from this packet.
''',
'activity-2-timed-defense-preparation':f'''# Activity 2 Timed Mock Defense Preparation

{common}

## Status, decision and authority

Prepared timed script; no student oral practice was conducted or scored by automation. Technical computer-assisted workflow rehearsal is recorded separately. The student/instructor may use this packet for a real practice session and record actual times, answers and feedback afterward. Instructor assessment authority remains external.

Question: how can a short defense reveal evidence-based understanding? Select an eight-minute artifact-led mock defense rather than a memorized slide recital. The selected approach exposes uncertain reasoning and requires live interpretation, but needs prepared artifacts, a timekeeper and a reviewer or honest self-record. A recital is easier to time but may hide weak code tracing and failure diagnosis.

## Eight-minute timing matrix

| Interval | Prompt, artifact and expected reasoning |
|---|---|
| 0:00-2:00 Trade-off | Explain relational outbox/scheduled scan versus client timers or managed workers. Use Automation.php, docs/decisions.md and Week17 architecture comparison. Include database load, operator ownership and limited capacity. |
| 2:00-4:00 Failure diagnosis | Given /up200 and /ready503, identify the database dependency, safe behavior and recovery probes. Use Week18 recovery-results.json. Avoid deleting work, exposing config or claiming the healthy main environment was intentionally broken. |
| 4:00-6:00 Evidence interpretation | Read final automation attempts/receipts and API statuses. Distinguish unit clock travel from real wall-clock backoff. Explain why one receipt and bounded attempts support the local simulated guarantee. |
| 6:00-8:00 Residual risk | Interpret the Week16 throughput failure and propose maintained multi-worker staging plus a measured rerun. State real transport, backup restoration and institutional identity remain unverified. |

## Practice record to complete after an actual session

Record the date/time/timezone, student, timekeeper/reviewer if any, source revision, controlled dataset, actual start/end of each segment, exact artifact IDs opened, answer notes, uncertainty, actual feedback and a next practice target. Until then every timing above is a target, not a result. Do not insert a signature, mark or invented participant comment.

Source/config changes for the activity: none; the existing final build supplies artifacts. Acceptance criteria: address all four prompts within eight minutes, trace at least one code path/test independently and distinguish observations from inference. If evidence cannot be found, say so and define a verification step. Self-check is preparation, not examination scoring.

---PAGE---

# Activity 2 Interpretation

## Observed facts

The Module18 task requires a timed mock defense covering one design trade-off, one failure diagnosis, one evidence interpretation and one residual risk. An eight-minute sequence and artifact matrix have been prepared. No actual student speaking time, question response, practice recording, score or reviewer judgment exists in this Week18 record.

The technical artifacts support meaningful questions: the final live API collection has20passing scenarios; Laravel has27passing tests with238assertions; Flutter has23passing tests; the isolated dependency fixture records safe failure and primary readiness afterward. Real-time automation records and prior workload measurements provide further evidence to interpret. These results establish tested behavior in a controlled environment, not the student's independent oral competence.

## Reasoned conclusions

An artifact-led practice is more likely to reveal a gap than repeating a prepared conclusion. A learner must explain why a duplicate event is suppressed, distinguish authentication from authorization and explain why zero observed errors cannot compensate for failed throughput. A timed failure prompt also tests whether the learner can preserve work and propose recovery without exposing secrets or inventing successful restoration.

The selected approach meets the four task categories with low additional implementation effort. It keeps privacy risks small by using fictional records and sanitized artifacts. Its reliability depends on preflight and offline evidence; performance is judged against the timing target only after real practice. The student owns answers, the reviewer owns genuine feedback and the instructor owns assessment. Its disadvantages are preparation overhead and the possibility of overfitting answers to familiar artifacts.

## Recommendations and next improvement

Conduct the real eight-minute practice using a timer, record actual segment times and identify one weak explanation. Repeat that explanation with a different artifact or hypothetical failure so the student must reason rather than recite. Preserve uncertainty and improvements honestly. Use one realistic next goal, such as tracing the idempotency transaction without reading the prepared answer.

An appropriate adverse prompt is a timed-out create whose save outcome is unknown. The safe explanation is to inspect the current result and retry the same payload/key, rather than generate another key blindly. No fixture attack or workflow feature is required. Keep the packet labeled preparation until an actual session supplies its missing human evidence.
''',
'reflection-contribution-preparation':f'''# Final Reflection and Individual Contribution

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. Approved 2 December 2026, Asia/Manila. Evidence captured 1 December; working tree based on a63da6e.

AI assisted reflection and contribution statement reviewed and approved by Laurence through typed approval in this chat on 2 December 2026. It draws on recorded results and his confirmed Week17 reflection. Approval does not imply an examination result or unaided work history.

## Reliability and security decision

The strongest reliability choice was keeping automation in a durable server-side outbox with unique event keys, bounded retries and visible manual review. The final real-time run supports this choice: a transient failure recovered on attempt two with one receipt, permanent failure stopped on attempt one, and persistent timeout stopped after three attempts. This is stronger evidence than one successful demonstration. Backend authorization and server-only keys also keep privileged decisions outside the public Flutter client.

## Difficult failure and better test design

Dependency-failure timing was the most difficult reproducibility issue identified in the recorded work and the previously confirmed reflection. Connection behavior and stopped services affected results. The isolated unavailable-database fixture made the failure explainable: liveness remained 200, readiness returned safe 503, and the main service remained ready afterward. Repeated staging trials with controlled delay, synchronized timestamps and measured recovery would improve the test. A client timeout alone cannot establish whether a write saved.

## Individual contribution and explainability

This is my registered individual Project29, developed with acknowledged AI assistance. My previously confirmed reflection identifies the bounded consultation and automation flow as independently explainable. Supporting artifacts are ConsultationController.php, Automation.php, frontend/lib/api.dart, the tests and OpenAPI contract. An independent demonstration should trace a request through validation, authorization, idempotency, persistence and follow-up. A suitable modification exercise is changing a reminder interval in backend/config/automation.php and rerunning the relevant automation tests; this exercise is proposed, not claimed as performed. The Week18 technical runs were computer-assisted, not an independent student viva.

## Responsible next steps

The next priority is maintained multi-worker staging and renewed peak testing: Week16 achieved 6.648 rps against the 8 rps target. A maintainer should also verify alerts, supervised restart, encrypted backup restoration, institutional identity/privacy, certificate and secret lifecycle, and real notification behavior. These remain outside the single-machine, fictional-data, simulated-transport evidence. Successful functional tests therefore support a controlled demonstration, not production readiness or institutional acceptance.

'''
}

options=argparse.ArgumentParser()
options.add_argument('--only',nargs='+',choices=list(reports))
selection=options.parse_args().only
for name,content in reports.items():
 if selection and name not in selection:continue
 if name=='reflection-contribution-preparation':
  content=content.split('## Completion and ethical handover')[0]
 if name=='E3-final-integration-review':
  content=content.replace('defense-viva-preparation.*, reflection-contribution-preparation.*, and Activity1/2 packets.','defense-viva-preparation.docx, reflection-contribution-preparation.docx and Activity1/2 packets.')
  start=content.index('## Before the demonstration')
  end=content.index('## Assessment preparation mapping')
  content=content[:start]+'''## Before the demonstration

1. Confirm scope, fictional data, build and date. Git remains the student's responsibility.
2. Require /up=200 and /ready=200; confirm the browser API URL and explicit CORS origin.
3. Verify certificate expiry/trust; never bypass warnings. Browser captures are loopback HTTP development evidence; separate HTTPS API tests do not prove a trusted HTTPS browser deployment.
4. Supervise the scheduler/tick, verify a simulated receipt and retain human-review alerts. Never reset attempts or claim real delivery.
5. Open the diagram, contract, results and offline backup. Keep private configuration and credentials off screen.

'''+content[end:]
  start=content.index('## Attribution')
  content=content[:start]+'''## Attribution

Requirements come from the original PFEBSIT002 Student Module, Module18 topics1-5, hands-on parts1-3, activities, assessments/rubric, and the original Project Guide common scope/Project29. Teacher documents are not redistributed. AI assisted code, tests, drafting and evidence organization. Flutter, Laravel, MariaDB, PHP OpenSSL and testing/document library authors are acknowledged. Student review and institutional wording still apply.
'''
  start=content.index('## Human actions still required')
  content=content[:start]+'''## Human actions still required

The student has approved the reflection/contribution statement. Examination, panel review and viva remain human actions. Peer review needs instructor authorization; timed oral practice is prepared only. Prescribed template/AI wording and required coordinator acknowledgment remain external. The source package is a working-tree draft; v6.0.0 has not been created.

## Attribution

Requirements: original Module18 and Project Guide common scope/Project29, indexed in the checklist. AI assisted code, tests, drafting and evidence organization. Framework, database, cryptographic and document-library authors are acknowledged; institutional wording still applies.
'''
  start=content.index('- Technical correctness:')
  end=content.index('## Human actions still required')
  content=content[:start]+'''The rubric maps technical correctness to the normal/validation/access tests; evidence quality to repeatable results and preserved failures; security/reliability to protected exchange, durable retries and residual risks; documentation to matching setup/contract/diagrams/runbooks; and professional defense to evidence-based explanation. Only the real viva can establish independent explanation. The full criterion mapping is in SUBMISSION_CHECKLIST.md.

'''+content[end:]
 if name=='defense-viva-preparation':
  content=content.replace('The exported annotated architecture is diagrams/annotated-architecture.png, with editable Mermaid and SVG source. Flutter is a public client and owns interaction, labels, validation and state feedback. Laravel owns identity, role/assignment checks and authoritative business rules. MariaDB stores consultations, actions, hashed sessions, unique request keys, outbox events, receipts and audits. An operator-owned scheduled command scans trusted database state; a browser cannot trigger the worker.','See diagrams/annotated-architecture.png and editable Mermaid/SVG. Flutter owns interaction and UI feedback. Laravel owns identity, authorization and business rules. MariaDB stores workflow state, hashed sessions, unique keys, outbox, receipts and audits. Only the operator runs the scheduled worker.')
  content=content.replace('Functional fit and available skills favor the existing stack. Server authorization and backend keys meet the current security boundary. Durable rows and transactional simulated receipts support recovery. Single-host capacity is limited, effort remains low, the local operator owns supervision, and existing scripts make verification feasible. The selected option accepts a single failure domain, manual operations and certificate maintenance. Review it when capacity, deployment, data or transport changes. Week17 weighted evidence selects the current architecture440to345 for controlled UAT, but capacity-heavy weighting reverses the result385to410.','Fit, skills, low change effort and existing tests favor this stack. Backend controls protect the client boundary; durable state supports recovery. Limited capacity, one host, manual supervision and certificate upkeep are accepted disadvantages. Review after workload/deployment/data/transport changes. Week17 scores favor it440to345, but capacity weighting reverses the result385to410.')
  content=content.replace('The HTTPS gateway terminates local TLS and forwards over loopback HTTP. Week18 browser evidence uses the explicit development origin while separate HTTPS tests validate the gateway. Neither mode is a production deployment. The private server keyring and .env are excluded from the source archive. Logs carry event/entity/correlation metadata instead of request bodies or secrets.','The gateway terminates local TLS and forwards over loopback HTTP. Browser captures use the development origin; separate HTTPS tests validate transport. These are nonproduction modes. Private config/keyring are excluded; logs contain event/entity/correlation metadata.')
 if name=='activity-2-timed-defense-preparation':
  content=f'''# Activity 2 Timed Mock Defense Preparation

{common}

## Status and decision

Prepared script only. No student oral practice, speaking time, feedback or score is claimed. The instructor retains assessment authority. Computer-assisted technical testing is separate.

Question: how can a short defense reveal evidence-based understanding? Select an eight-minute artifact-led practice over a memorized recital. It tests code tracing and diagnosis but needs a timer, prepared artifacts and honest records. A recital is simpler but may conceal reasoning gaps. Use fictional data, bounded scope and the existing build; no source/config change is required.

## Eight-minute timing matrix

| Interval | Prompt and evidence |
|---|---|
| 0:00-2:00 Trade-off | Compare the durable outbox with client timers or managed workers. Trace Automation.php and the Week17 ADR. Include database load, ownership and limited capacity. |
| 2:00-4:00 Diagnose | Given /up=200 and /ready=503, identify the dependency, safe signal and recovery probes in recovery-results.json. Preserve work and secrets. |
| 4:00-6:00 Interpret | Explain attempts, available_at and one receipt in automation-results.json. Distinguish unit clock travel from real backoff. |
| 6:00-8:00 Residual risk | Interpret Week16 peak6.648rps against8rps. Explain staging, real transport, backup and identity work still unverified. |

## Acceptance and actual-practice record

Target all four prompts within eight minutes, trace one source/test independently and separate observation from inference. Missing evidence requires a verification step. After real practice, record date/time/timezone, participants, revision/data, actual segment times, artifact IDs, answer/uncertainty notes, genuine feedback and one next target. Do not invent a signature or mark.

---PAGE---
''' + content.split('---PAGE---',1)[1]
 if name not in {'activity-1-peer-review-preparation','activity-2-timed-defense-preparation'}:
  content=content.replace('---PAGE---','')
 if name=='activity-1-peer-review-preparation':
  content=content.replace('Assumptions: an approved peer-learning session, approved artifacts, no credentials or personal records, a defined reviewer and owner, and instructor acceptance authority. Functional fit favors reviewing claims; security/privacy require minimized exports; reliability requires reproducible failures; performance conclusions need raw measurements; effort should remain bounded; students need evidence-reading skills; each author owns changes; verification uses repeatable requests. Disadvantages include limited context, possible missed defects and reliance on instructor-defined boundaries.','Assume instructor-approved artifacts, fictional data, named reviewer/owner and instructor acceptance authority. Fit, privacy, reliability and verification favor claim tracing. Limited context may cause missed defects; each author owns changes. Performance claims still need raw measurements. Effort and required skills remain bounded to evidence review.')
  content=content.replace('Prepared only. No peer was contacted, no other student\'s artifact was accessed and no peer review is claimed. The Project Guide\'s individual-work rule requires explicit instructor authorization for limited peer learning that does not contribute submitted content. Module18 asks for another team\'s evidence-map/demo red-team review; the individual-project restriction controls execution. The student must confirm the permitted scope with the instructor before using this sheet.','Prepared only; no peer contact or review occurred. The Project Guide requires explicit instructor authorization for limited peer learning without contributing submitted content. Confirm that scope before this Module18 activity.')
  content=content.replace('Applicable source/config changes: none for this preparation activity. Do not create another student\'s submitted work. Repeatable verification: reviewer records an evidence ID and rerun command; author independently evaluates the finding. Record actual authorization, participants, time, artifact revision, prediction, observation, disposition and acknowledgment only after the real session.','No source/config changes. Record evidence ID, rerun command, authorization, actual participants/time, revision, expected/actual result and disposition only after an authorized session. The author evaluates each finding independently.')
 if name=='activity-2-timed-defense-preparation':
  content=content.replace('Prepared timed script; no student oral practice was conducted or scored by automation. Technical computer-assisted workflow rehearsal is recorded separately. The student/instructor may use this packet for a real practice session and record actual times, answers and feedback afterward. Instructor assessment authority remains external.','Prepared script; no student oral practice or score is claimed. Computer-assisted technical rehearsal is separate. Record real times/answers only after practice; the instructor retains assessment authority.')
  content=content.replace('Record the date/time/timezone, student, timekeeper/reviewer if any, source revision, controlled dataset, actual start/end of each segment, exact artifact IDs opened, answer notes, uncertainty, actual feedback and a next practice target. Until then every timing above is a target, not a result. Do not insert a signature, mark or invented participant comment.','After practice, record actual date/time/timezone, participants, revision, data, segment times, artifact IDs, answer/uncertainty notes, feedback and next target. The intervals above are targets, not results. No signature or mark is supplied.')
  content=content.replace('Source/config changes for the activity: none; the existing final build supplies artifacts. Acceptance criteria: address all four prompts within eight minutes, trace at least one code path/test independently and distinguish observations from inference. If evidence cannot be found, say so and define a verification step. Self-check is preparation, not examination scoring.','No source/config changes. Target: all four prompts in eight minutes, one independent code/test trace and honest separation of observation from inference. Missing evidence requires a verification step, not a guessed result.')
 content=re.sub(r'\b(Week|Module|Project|PFEBSIT)(\d)',r'\1 \2',content)
 for old,new in {'/up200':'/up = 200','/ready503':'/ready = 503','/up=200':'/up = 200','/ready=503':'/ready = 503','/ready=200':'/ready = 200','safe503':'safe 503','main200':'main 200','return422':'return 422','token401':'token 401','owner403':'owner 403','entity404':'entity 404','transitions409':'transitions 409','port65530':'port 65530','on8001':'on 8001','achieved6.648rps':'achieved 6.648 rps','against8rps':'against 8 rps','architecture440to345':'architecture 440 to 345','it440to345':'it 440 to 345','result385to410':'result 385 to 410','AES256GCM':'AES-256-GCM','random12-byte':'random 12-byte',',16-byte':', 16-byte','use60x2':'use 60 x 2','plus0-15seconds':'plus 0-15 seconds','peak6.648rps':'peak 6.648 rps','p95under2seconds':'p95 under 2 seconds','has20passing':'has 20 passing','has27passing':'has 27 passing','with238assertions':'with 238 assertions','has23passing':'has 23 passing','on1December2026':'on 1 December 2026'}.items():content=content.replace(old,new)
 write('reports/'+name+'.md',content)
 document=Document();s=document.sections[0]
 s.page_width=Inches(8.5);s.page_height=Inches(11)
 s.top_margin=s.bottom_margin=s.left_margin=s.right_margin=Inches(1)
 for style in document.styles:
  if style.type==1:
   style.font.name='Times New Roman';style.font.size=Pt(12);style.font.color.rgb=RGBColor(0,0,0)
   style.paragraph_format.line_spacing=1.1;style.paragraph_format.space_after=Pt(6)
 for n,size in [('Title',18),('Heading 1',15),('Heading 2',13)]:
  document.styles[n].font.size=Pt(size);document.styles[n].font.bold=True
  document.styles[n].paragraph_format.keep_with_next=True
  document.styles[n].paragraph_format.space_before=Pt(0 if n=='Title' else 10)
  document.styles[n].paragraph_format.space_after=Pt(6)
 for style in document.styles:
  if style.type==1:
   fonts=style.element.get_or_add_rPr().find(qn('w:rFonts'))
   if fonts is not None:
    for key in list(fonts.attrib):
     if 'Theme' in key:del fonts.attrib[key]
    for key in ['ascii','hAnsi','cs','eastAsia']:fonts.set(qn('w:'+key),'Times New Roman')
 parser.remove_paragraph_border(document.styles['Title'])
 for index,part in enumerate(content.split('---PAGE---')):
  if index:document.add_page_break()
  parser.parse_markdown(document,part)
 for table in document.tables:
  table.autofit=False
  table.columns[0].width=Inches(1.65)
  table.columns[1].width=Inches(4.85)
  for row in table.rows:
   row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
   for idx,cell in enumerate(row.cells):
    cell.width=Inches(1.65 if idx==0 else 4.85)
    for p in cell.paragraphs:
     for run in p.runs:run.font.name='Times New Roman';run.font.size=Pt(10)
    cell.vertical_alignment=0
 header=s.header.paragraphs[0];header.text='PFEBSIT 002   PROJECT 29   WEEK 18 PREPARATION'
 for r in header.runs:r.font.name='Times New Roman';r.font.size=Pt(9)
 footer=s.footer.paragraphs[0];footer.text='Laurence Matthew B Manuel, BSIT 3A   '
 parser.add_page_field(footer)
 for r in footer.runs:r.font.name='Times New Roman';r.font.size=Pt(9)
 document.core_properties.title=name.replace('-',' ').title();document.core_properties.author='Laurence Matthew B Manuel'
 document.core_properties.subject='Week18 E3 preparation; no examination results claimed'
 document.save(REPORTS/(name+'.docx'))
 print(name+'.docx')

write('reports/README.md','''# Week 18 document status

E3 final review, demonstration/recovery/handover and defense/viva documents are technical preparation materials. Activity1 is pending an authorized peer session. Activity2 is a timed script pending real student practice. Laurence approved the AI-assisted reflection/contribution statement through typed chat approval on 2 December 2026; it is no longer awaiting personal review. No document claims examination marks, panel acceptance or signatures. Matching PDFs are generated from the final DOCX render after visual QA.
''')
