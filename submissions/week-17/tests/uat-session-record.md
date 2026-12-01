# UAT Session and Acknowledgment Record

Status: **COMPUTER-ASSISTED TECHNICAL RUN COMPLETE; STUDENT TESTER DECISION: ACCEPT; INSTITUTIONAL ACCEPTANCE NOT CLAIMED**

Plan version: `v5.0.0`. A student-authorized computer-assisted technical run was completed on 2026-12-01 Asia/Manila using controlled fictional data. Laurence Matthew B Manuel later reviewed the preserved results and supplied the typed decision **Accept** in the Week 17 chat. That electronic acknowledgment is recorded as his genuine student-tester decision; it is not represented as coordinator, process-owner, instructor, or institutional approval. No signature or third-party feedback has been fabricated.

## Technical run provenance

- Operator: authorized computer automation acting for the project developer; not an acceptance authority
- Date/time: 2026-12-01, approximately 01:09-01:24 Asia/Manila
- Build: application fixes `493cf96`; annotated `v5.0.0` evidence revision `eefc856`
- Environment: Windows, Flutter Web development server `127.0.0.1:8080`, Laravel `127.0.0.1:8000`, XAMPP MariaDB, simulated notification transport
- Dataset: fictional `example.test` fixtures plus consultation #9 created for this run
- Personal participant comment and acceptance decision: **Accept**, supplied by Laurence Matthew B Manuel on 2026-12-01 Asia/Manila

## Recorded student acknowledgment details

| Field | Human-provided value |
|---|---|
| Approved participant name or assigned anonymized code | Laurence Matthew B Manuel |
| Participant role and decision authority | Student tester/developer; may acknowledge his own controlled test, but is not the institutional process owner or coordinator |
| Facilitator and approval basis | Computer automation under the student's explicit Week 17 testing request; no external-office approval claimed |
| Date, start/end time and timezone | Technical run 2026-12-01, approximately 01:09-01:24 Asia/Manila; later typed acknowledgment on 2026-12-01, exact chat time not independently recorded |
| Build, environment and browser | Application fix `493cf96`; Windows; Flutter Web; Laravel; XAMPP MariaDB; in-app browser |
| Controlled dataset and consent/approval reference | Fictional `example.test` data; student explicitly requested and accepted the controlled test in the Week 17 chat |

## Scenario results

| Scenario | Expected | Actual observation | Pass/Fail/Blocked | Evidence ID | Participant comment |
|---|---|---|---|---|---|
| UAT-01 | Student request appears within 5 seconds; duplicate protected | Consultation #9 was created and displayed after a CORS fix; duplicate behavior remains covered by Laravel regression | Technical pass; accepted by student tester | W17-APP-06, W17-TEST-02 | Accepted based on reviewed evidence |
| UAT-02 | Adviser confirms request and adds future action | Request #9 changed to confirmed and a future action appeared after refresh | Technical pass; accepted by student tester | W17-APP-07 to W17-APP-09 | Accepted based on reviewed evidence; no adviser acknowledgment claimed |
| UAT-03 | Student completes owned action; other student denied | Owned action changed from open to done; cross-owner denial remains covered by Laravel regression | Technical pass; accepted by student tester | W17-APP-11, W17-APP-12, W17-TEST-02 | Accepted based on reviewed evidence |
| UAT-04 | Panel sees assigned data and no adviser/coordinator controls | Panel role view displayed without mutation controls; assignment filtering remains covered by regression | Technical pass; accepted by student tester | W17-APP-15, W17-TEST-02 | Accepted based on reviewed evidence; no panel acknowledgment claimed |
| UAT-05 | Invalid values and transitions fail safely | Empty login/request forms showed inline validation; invalid sign-in showed safe feedback with a correlation reference | Technical pass; accepted by student tester | W17-APP-02, W17-APP-04, W17-APP-14 | Accepted based on reviewed evidence |
| UAT-06 | Coordinator resolves manual-review item without resend | Coordinator summary and two manual-review records were visible; resolution was intentionally not recorded without a human coordinator decision | Blocked on coordinator decision authority | W17-APP-17 to W17-APP-19 | Not claimed as passed; real coordinator action remains pending if required |
| UAT-07 | Database failure gives safe 503 and recovers | Preserved Week 17 failure/recovery record passed before this browser run | Technical pass; accepted by student tester | W17-TEST-01 | Accepted based on reviewed evidence |
| UAT-08 | Desktop and narrow task remain readable and operable | Desktop workflow and 390x844 narrow result were captured; automated 390/768/1440 widget checks passed | Technical pass; accepted by student tester | W17-APP-03, W17-APP-13, W17-TEST-03 | Accepted based on reviewed evidence |

## Findings and dispositions

| Finding ID | Reproduction and evidence | Severity | Decision and authority | Owner/due date | Retest |
|---|---|---|---|---|---|
| W17-F-01 | Development UI could not call API because CORS allowed only `https://localhost:8444`; login showed service-unavailable feedback | Major for documented development workflow | Technical fix approved within requested implementation scope; accepted by the student tester after retest | Student developer / 2026-12-01 | Allowed explicit comma-separated origins; preflight 204 and full browser path passed |
| W17-F-02 | Valid request was created, then Flutter displayed a dialog lifecycle assertion (`_dependents.isEmpty`) | Major usability defect | Technical fix approved within requested implementation scope; accepted by the student tester after retest | Student developer / 2026-12-01 | Kept caller-owned controllers alive through dialog exit; new widget regression and browser workflow passed |

## Acknowledgment

Student-tester decision: [x] Accept  [ ] Accept with conditions  [ ] Reject  [ ] Acknowledgment pending

Scope note: Accept applies to the controlled student test and reviewed technical evidence. UAT-06 remains blocked on a real coordinator decision; no institutional process-owner acceptance, production approval, or peak-readiness claim is made.

Participant/decision maker name and role: Laurence Matthew B Manuel, student tester/developer, BSIT 3A

Verifiable electronic acknowledgment: typed **“all accept”** in the Week 17 chat on 2026-12-01

Date and timezone: 2026-12-01 Asia/Manila
