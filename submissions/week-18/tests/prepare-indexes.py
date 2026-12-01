from pathlib import Path
from datetime import datetime,timezone,timedelta
import json,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[3];W=ROOT/'submissions/week-18'
def write(p,t):(W/p).write_text(t.strip()+'\n',encoding='utf-8')
def now():return datetime.now(timezone(timedelta(hours=8))).isoformat()
rows=[]
def row(id,req,artifact,status='Verified/prepared'):rows.append((id,req,artifact,status))
sources=[Path('C:/Users/Laure/Desktop/PFEBSIT_002_Weeks_13-18_Student_Module_Flutter_Web.docx'),Path('C:/Users/Laure/Desktop/35_Project_Options_Weeks_13_18_Individual_Student_Project_Guide.docx')]
write('tests/requirement-sources.json',json.dumps({'read_at':now(),'sources':[{'name':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'locator':'Module18 blocks1263-1509' if i==0 else 'Common scope blocks25-47; Project29 blocks721-743'}for i,p in enumerate(sources)],'note':'Original DOCX files read; full teacher content not redistributed.'},indent=2))
for i,req in enumerate(['Synthesize architecture, automation, security, encryption, testing, deployment and evaluation','Demonstrate repeatable end-to-end behavior with recovery','Defend choices through requirements, alternatives, evidence and limits','Independent questions and accurate personal contribution/reflection'],1):row('LO'+str(i),req,'E3 review; defense/viva; final evidence map','Reflection approved; independent viva pending' if i==4 else 'Verified/prepared')
web=['Approved Flutter Web/API origin and minimum navigation/screens','Responsive desktop/tablet/narrow tasks','Required fields, formats, ranges and server-authoritative business rules','Loading, success, empty, validation, authentication, authorization, network and server errors','No confidential client credentials','Keyboard, labels, focus, readable contrast/status','UI plus request/backend outcome and adverse evidence','Flutter source, web README, example config, workflow/layout/validation evidence']
for i,req in enumerate(web,1):row('WEB'+str(i),req,'frontend/lib; frontend/test; W18-APP-01..17; final API/Flutter logs','Verified in tested scope; full assistive-technology/cross-browser audit not claimed' if i==6 else 'Verified in tested scope')
topics=[('Course synthesis/evidence map','E3 review; EVIDENCE_INDEX; readiness checklist','Traceable map vs screenshots-only story; evidence maturity wins, maintenance cost accepted'),('Technical demonstration design','demonstration-recovery-handover.*','Controlled live flow plus honest offline fallback vs live-only; stable review wins, backup upkeep required'),('Architecture/security defense','defense-viva-preparation.*; annotated-architecture.*','Existing modular stack vs managed multi-worker staging; verified scope wins, limited capacity accepted'),('Independent technical viva','defense-viva; reflection/contribution preparation','Artifact/code tracing vs memorized answers; reasoning exposed, practice effort required'),('Reflection/handover/next steps','reflection-contribution-preparation; bounded handover','Human-confirmed personal facts and conditional handover vs inferred acceptance; honest limits win, human action required')]
for i,(topic,artifact,decision) in enumerate(topics,1):
 row(f'T{i}',topic+'; checkpoint and decision question',artifact,'Prepared; human component pending' if i>=4 else 'Prepared/verified')
 row(f'T{i}.ADR',decision,artifact)
 row(f'T{i}.CORE','Boundary/ownership; success/failure contract; security/privacy; maintainability; reproducible evidence',artifact+'; docs/automation.md; final API/recovery/automation JSON')
 row(f'T{i}.COMPARE','Compare fit, security, reliability, performance, effort, skills, ownership and verification; context, disadvantages and review condition','defense-viva; decision matrix below')
parts=[
 ['Evidence folder/date/environment/scope; feature branch creation remains user-owned','Actors, trigger, trusted input, validation, processing, outputs, dependencies and non-goals','Data flow/trust boundaries/credentials/logs/failures/human approval','Measurable normal/invalid/unauthorized/dependency/recovery criteria','Fictional fixtures and nonsecret environment example','Selected approach plus feasible rejected alternative','Flutter flow, reusable widgets, form validation, responsive/API states'],
 ['Smallest separated end-to-end path retained; no unrelated features','Boundary validation and safe consistent errors','Private credentials/config and example-only tracked config','Structured correlation logging without secrets','Success and at least four adverse repeatable checks with timestamps','Reviewable commit increment and descriptive commands; student performs Git','Actual browser screens, approved API and state feedback'],
 ['Predict and inject bounded relevant failure before execution','Safe signal, intact data, no secret leak or unbounded processing','Justified improvement, failed-case rerun and regressions','Counts/timings/logs and facts separate from interpretation','Update README/decisions/diagrams/limits/recovery to match source','Controlled demo and offline backup evidence','Desktop/narrow usability, client/server validation and recovery']]
for part,reqs in enumerate(parts,1):
 for step,req in enumerate(reqs,1):row(f'H{part}.{step}',req,'final execution record; tests; source; reports; screenshots; Git command groups','User Git action pending; no branch/commit created' if (part,step) in [(1,1),(2,6)] else 'Verified/prepared')
 for q,req in enumerate(['Exact build/environment/data/time','Expected and actual results; retain initial failures','No secrets or unnecessary personal data in deliverables','Explain each control and residual limitation'],1):row(f'H{part}.Q{q}',req,'source manifest; evidence index; execution record; scan; defense brief','Verified/prepared; student oral explanation pending' if q==4 else 'Verified')
 row(f'H{part}.EXIT','Stage completion: inspect design; reproduce end-to-end; preserve failure/recovery/regression as applicable','E3 review; final execution record; repeatable scripts')
for activity in [1,2]:
 artifact=f'reports/activity-{activity}-'+('peer-review-preparation.*' if activity==1 else 'timed-defense-preparation.*')
 row(f'A{activity}.TASK','Authorized peer red-team review' if activity==1 else 'Timed trade-off, diagnosis, evidence interpretation and residual risk',artifact,'Prepared only; real authorized session pending' if activity==1 else 'Prepared only; real oral practice pending')
 for i,req in enumerate(['Approved scope only','Assumptions/constraints/dependencies/criteria/acceptance authority','Two approaches and disadvantages','Controlled data with reproducible named evidence','Adverse case and expected safe behavior','Limits and one realistic next improvement','Decision/test record, matrix, source/config applicability, verification and one-page facts/conclusions/recommendations interpretation','Self-check: reproducible; evidence supports conclusion; proportional quality consequences; unfinished scope visible'],1):row(f'A{activity}.{i}',req,artifact,'Preparation complete; execution remains human')
for i,(req,art,status) in enumerate([
 ('E3 analytical examination preparation','defense-viva-preparation; evidence map','Prepared; real examination pending'),
 ('Final demo, panel evaluation, project defense, individual viva','demo guide; technical browser run','Technical rehearsal verified; human examination pending'),
 ('Portfolio verification and final ethical reflection','audit; final review; drafted reflection answers','Portfolio verified; AI-assisted reflection approved by student on 2026-12-02'),
 ('Concept15%, build35%, adverse25%, portfolio/viva25%','E3 review assessment map','Mapped; no marks assigned'),
 ('Documentation permitted unless instructor closes resources','defense-viva preparation','Instructor-specific conditions pending'),
 ('Acknowledge third-party code, AI, libraries and sources','E3 attribution; root guidance','Present; prescribed institutional wording pending'),
 ('Instructor may reproduce tests, trace code or ask contributions','repeatable scripts and viva sheet','Prepared; human assessment pending'),
 ('No secrets, real private records, false results or unacknowledged copying','scan; fictional data; pending-action labels','Verified in reviewed artifacts')],1):row('AS'+str(i),req,art,status)
for i,req in enumerate(['Technical correctness','Traceable reproducible adverse-aware evidence/testing','Justified security/reliability and residual risk','Maintainable setup/decision/recovery documentation','Professional defense connecting requirements/alternatives/evidence/limits'],1):row('R'+str(i),req,'E3 rubric map; actual technical evidence','Prepared; no rubric score or oral result invented')
for i,req in enumerate(['Most consequential reliability/security decision and evidence','Hardest failure to reproduce and better test design','Independently explainable/modifiable artifact and exact contribution','Next authorized-maintainer verification and why outside evidence'],1):row('REF'+str(i),req,'reflection-contribution-preparation.*','Student-approved answer, 2026-12-02; acknowledged AI assistance')
for i,req in enumerate(['Explain concepts independently','Stay in approved scope with controlled data','Exclude live secrets and unnecessary private records','Preserve repeatable success and adverse evidence','Conclusions match results/limits','Diagrams/README/tests/decisions match source','Identify and defend individual contribution'],1):row('EXIT'+str(i),req,'final portfolio and checklist','Human explanation/confirmation pending' if i in [1,7] else 'Verified')
for i,req in enumerate(['Student/adviser/panel/coordinator permissions','Request, confirmation, agenda, meeting status, actions and follow-up','Reminder, missed session, deadline and progress summary automation','Invalid, unauthorized, unavailable and recovery paths','Frontend/backend source, config example and OpenAPI','Architecture/data-flow/decisions','Automation/security/test/performance/deployment/UAT/recovery evidence','README/limits/residual risks/maintenance/contribution'],1):row('P29.'+str(i),req,'E3 course evidence map; prior evidence indexes; final tests; shared source/docs','Verified/prepared; contribution statement approved by student' if i==8 else 'Verified in bounded scope')
header='''# Week 18 Requirement and Submission Checklist

Sources: original teacher DOCX files (hashes/locators in tests/requirement-sources.json), not earlier extracted aids. Status distinguishes preparation/technical verification from human assessment. No score or course acceptance is assigned. Target v6.0.0 is not yet tagged. Evidence dates are actual Asia/Manila dates.

'''
table='| ID | Requirement | Artifact from week-18 unless root path given | Status |\n|---|---|---|---|\n'+'\n'.join('| '+' | '.join(r)+' |' for r in rows)
write('SUBMISSION_CHECKLIST.md',header+table+'''

## Shared decision criteria and review condition

For every topic compare functional fit, security, reliability, performance, implementation effort, available skills, operational ownership and verification. The final selection keeps the existing tested stack and controlled data. Server authorization/backend keys protect the public client boundary; durable state supports local recovery. Current capacity and manual supervision limit reliability under broader demand. Existing skills, low change effort and reproducible tests favor retaining the build for this review. An unverified hosted/multi-worker alternative could improve capacity and supervision but adds secrets, cost, deployment and ownership decisions. Review after approved hosting/data/transport or workload changes. Each topic row states its narrower alternative and disadvantage.

## Unresolved human actions

Reflection/contribution approved by Laurence on 2026-12-02. Remaining: actual examination/panel/viva; authorized peer review; optional real timed practice; instructor template/AI wording; coordinator/institutional acknowledgment where required. Git commits/tag/push are the student's actions. Full screen-reader/cross-browser audit and broader operation remain outside the verified scope.
''')

captions={
 '01':'Empty sign-in validation before API call', '02':'Student desktop; API-created consultation #10 completed with done action', '03':'Agenda validation in actual request dialog', '04':'Browser-created consultation #11 saved successfully', '05':'Assigned adviser confirmation of #11', '06':'Adviser action saved and open for #11', '07':'#11 meeting completed and owned follow-up done', '08':'Authenticated tablet layout, 768x1024', '09':'Authenticated narrow layout, 390x844', '10':'Assigned panel reads #11 without mutation controls', '11':'Delivered records: transient attempt2 and four automation kinds; manual rows above viewport', '12':'Coordinator metrics and permanent/exhausted manual-review records; no human resolution executed', '13':'Student-visible simulated progress/deadline receipts', '14':'Controlled stopped-API network failure; actionable feedback', '15':'Unreachable-database fixture; bounded client timeout feedback', '16':'Missing-schema fixture; safe server error with correlation ID; no details exposed', '17':'Normal API restored; student dashboard usable after failure',
}
images=[]
for p in sorted((W/'screenshots').rglob('*.png')):
 id=p.stem.split('-')[0:3];id='-'.join(id)
 num=p.stem.split('-')[2]
 caption=captions.get(num,'Actual unchanged Automation.php trigger or retry source from allowlisted localhost plain-text viewer') if '/app/' in p.as_posix() else 'Actual Automation.php source; no generated/mock screenshot'
 images.append(dict(id=id,path=p.relative_to(W).as_posix(),saved_at_manila=datetime.fromtimestamp(p.stat().st_mtime,timezone(timedelta(hours=8))).isoformat(),scenario=caption,build='Week18 working tree based on a63da6e; banner polish; source hash manifest',capture='Actual browser screenshot; saved time is capture completion; no image editing'))
write('screenshots/SCREENSHOT_METADATA.json',json.dumps(images,indent=2))
write('EVIDENCE_INDEX.md','''# Final Evidence Index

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
'''+ '\n'.join(f"| {x['id']} | {x['path']} | {x['scenario']} |" for x in images)+'''

## Backup and limits

Use the E3 PDF, PNG files and JSON/logs offline; state their date/build if the live environment fails. Backup files are packaged locally; transfer to a second device has not been performed. The technical browser run is automation, not student oral practice, UAT by new stakeholders or an examination. No real email/SMS, production identity, institutional acceptance, restored database backup or peak-readiness improvement is claimed.
''')
write('tests/final-execution-record.md',f'''# Final Technical Execution Record

Recorded {now()}, Asia/Manila. Source base a63da6e94bca217509f95c4c5f01a59f8c2be517 on master; uncommitted banner/documentation and Week18 assets. Source identity is reinforced by the manifest. Operator: authorized computer automation, not an examiner, participant acceptance authority or the student speaking in a viva.

## Environment and fixtures

Windows, PHP8.2.12, Laravel12.71.0, Composer2.10.2, Flutter3.47.8, Dart3.13.7, Node26.13.1, XAMPP MariaDB10.4.32. No dependency upgrades were selected. API loopback8000, final static Flutter8080, local TLS API8443. Separate private tls-week18 material expires8December2026 UTC; no root trust store change. Simulated notifications, example.test accounts and clearly labeled fictional consultation/action records only. PHPUnit uses the dedicated _test schema. Production/live participant data are absent.

## Predictions and actual outcomes

Normal workflow should return201/200 and complete owned follow-up; invalid422, unauthenticated401, forbidden403, missing404, conflict409, secure-tamper422 and replay409. Actual:20/20 live scenarios match. Final backend27tests/238assertions and Flutter23tests pass; analysis/build pass. Detailed request bodies excluding secrets, expected/actual statuses, timings and correlation IDs are in final-api-results.json. Backend tests add expired/wrong/missing-key and crash/rollback cases.

Automation prediction was written before the run: one success receipt/attempt; transient first failure then one receipt on attempt2; permanent manual_review on attempt1; persistent timeout manual_review at attempt3; repeated scans create no extra event. Actual: all checks true in200.56 real seconds. Receipt and audit rows preserve correlation IDs. No production notification or human resolution is claimed. The start time is20:47:13+08:00; captured_at_manila is completion. The original start field used the PHP process timezone; its instant was normalized to+08:00 after review while the original offset value was preserved. No duration, event or outcome changed.

Recovery prediction: isolated Laravel8001 with unreachable DB65530 keeps /up200, gives safe /ready503, then main8000 remains /ready200. Actual matches; readiness query time1020.68ms in fixture and10.39ms on restored main. This is an isolated dependency exercise, not a database backup restore.

## Initial failures retained and corrected

1. Preflight found no service listeners. The first database-dependent run showed readiness failures and was stopped; it was not a complete suite result. XAMPP was started with its existing my.ini. An intermediate sandbox run could not open vendor/autoload.php despite the file existing; an unrestricted rerun passed27tests. No code/expected outcome changed to hide the failure.
2. The earlier localhost certificate expired22November2026. Fresh isolated test material was generated outside Git; the expired certificate was not bypassed or relabeled valid. Separate TLS verification passes with an explicit CA and rejects missing trust.
3. Initial Python listeners were not reachable through the earlier sandbox. Both API and browser probes timed out. After the environment permission update, a narrow localhost Node test gateway/static server worked; the existing Laravel API was unchanged. The first API output had zero scenarios and was a failed attempt, never a pass. Final20scenario results supersede it; this narrative retains the failure.
4. In-app browser attempts initially timed out. Windows Computer Use rejected Edge access; it was not bypassed. The later supported in-app browser worked against the corrected listener. DOM fill/stale field indices caused invalid sign-ins during automation; stable labeled keyboard paste succeeded. This was an input-method correction, not an invented application defect.
5. Document renderer lacked bundled LibreOffice. The user explicitly authorized the installed LibreOffice exception. Initial render failures and table overflow led to the documented font/table/page-flow correction; final pages were re-rendered for visual QA.

## Browser rehearsal and controlled failure

Created consultation11, adviser confirmed it and added a future action, adviser marked it completed, student completed the owned action, panel saw assigned read-only state, coordinator saw automation/manual-review outcomes, student saw simulated receipts. No coordinator resolution was fabricated. Captures01-13 show the result. Typed Tab moved focus to an action control; labels and feedback were visible. Desktop/tablet768x1024/narrow390x844 and widget390/768/1440 were checked. Complete screen-reader and cross-browser audits remain unverified. Color choices remain the existing Flutter theme; no claim of a certified accessibility audit is made.

For a final controlled adverse rehearsal, the student was signed out and the local API was stopped; login gave safe network feedback (APP14). A temporary process on8000 with DB_PORT65530 gave bounded client timeout feedback (APP15). A temporary process with deliberately nonexistent schema thesis_consultation_w18_missing_fixture gave generic server failure with correlation8d53a677-1c38-4199-9971-89dac7523939 (APP16). No schema was created/deleted, no private .env was edited and no real data was accessed. The temporary process was stopped and normal Laravel restarted with its original environment; student login/read succeeded (APP17), then logout completed. This extends the prepared recovery path with actual browser evidence.

Browser console summary recorded zero errors before intentional failures. Later network/server console failures are expected during injection and do not invalidate that earlier scoped observation. No unexplained Flutter lifecycle error was observed in the normal final run.

## Interpretation and limits

The final results support controlled technical demonstration and evidence-backed preparation. They do not prove peak capacity, production security, external-provider exactly-once delivery, stakeholder/institutional acceptance, student personal experience or oral competence. Week16 peak6.648rps against8rps remains a failed criterion. Real examination, authorized peer session and student timed oral practice remain pending.
''')
write('SUBMISSION_CONTENTS.md','''# Week18 Submission Contents

- reports: six editable Markdown/DOCX preparation documents with matching visually verified PDFs; personal/reflection and activity execution status are explicit.
- diagrams: annotated architecture, editable Mermaid/SVG and exported PNG/PDF.
- screenshots: actual sanitized final app/source captures and timestamped metadata.
- tests/logs: repeatable final HTTPS, recovery, automation, source/prior-artifact audit, PHPUnit XML and safe results; requirement source hashes and complete checklist.
- source: human-readable manifest and exact source-file hashes; local archive output remains ignored under artifacts/week-18.
- root/shared: README, configuration example, OpenAPI, existing source/runbooks and immutable earlier portfolio folders.

No .env, private keyring/certificates, database dump, live token, dependencies, caches, Git repository or teacher-owned complete document is included. Archives are working-tree drafts until a confirmed final source commit is supplied. Reflection/contribution approval is recorded in tests/student-approval.json. Human-only examination, authorized peer review and institutional decisions remain pending; this package is examination preparation, not a record of an examination.
''')
print(f'Prepared {len(rows)} requirement rows and {len(images)} screenshot records.')
