# UAT Session and Acknowledgment Record

Status: **COMPUTER-ASSISTED TECHNICAL RUN COMPLETE; STUDENT ACKNOWLEDGMENT PENDING**

Plan version: v5.0.0 candidate. A student-authorized computer-assisted technical run was completed on 2026-12-01 Asia/Manila using controlled fictional data. This is not represented as the student's personal observation or acknowledgment. No signature, feedback, acceptance, or approval has been fabricated.

## Technical run provenance

- Operator: authorized computer automation acting for the project developer; not an acceptance authority
- Date/time: 2026-12-01, approximately 01:09-01:24 Asia/Manila
- Build: uncommitted v5.0.0 candidate based on `7c5b3ce`
- Environment: Windows, Flutter Web development server `127.0.0.1:8080`, Laravel `127.0.0.1:8000`, XAMPP MariaDB, simulated notification transport
- Dataset: fictional `example.test` fixtures plus consultation #9 created for this run
- Personal participant comment and acceptance decision: pending Laurence Matthew B Manuel

## Session details to complete during the real session

| Field | Human-provided value |
|---|---|
| Approved participant name or assigned anonymized code | Pending |
| Participant role and decision authority | Pending |
| Facilitator and approval basis | Pending |
| Date, start/end time and timezone | Pending |
| Build, environment and browser | Pending |
| Controlled dataset and consent/approval reference | Pending |

## Scenario results

| Scenario | Expected | Actual observation | Pass/Fail/Blocked | Evidence ID | Participant comment |
|---|---|---|---|---|---|
| UAT-01 | Student request appears within 5 seconds; duplicate protected | Consultation #9 was created and displayed after a CORS fix; duplicate behavior remains covered by Laravel regression | Technical pass; participant judgment pending | W17-APP-06, W17-TEST-02 | Pending |
| UAT-02 | Adviser confirms request and adds future action | Request #9 changed to confirmed and a future action appeared after refresh | Technical pass; participant judgment pending | W17-APP-07 to W17-APP-09 | Pending |
| UAT-03 | Student completes owned action; other student denied | Owned action changed from open to done; cross-owner denial remains covered by Laravel regression | Technical pass; participant judgment pending | W17-APP-11, W17-APP-12, W17-TEST-02 | Pending |
| UAT-04 | Panel sees assigned data and no adviser/coordinator controls | Panel role view displayed without mutation controls; assignment filtering remains covered by regression | Technical pass; participant judgment pending | W17-APP-15, W17-TEST-02 | Pending |
| UAT-05 | Invalid values and transitions fail safely | Empty login/request forms showed inline validation; invalid sign-in showed safe feedback with a correlation reference | Technical pass | W17-APP-02, W17-APP-04, W17-APP-14 | Pending |
| UAT-06 | Coordinator resolves manual-review item without resend | Coordinator summary and two manual-review records were visible; resolution was intentionally not recorded without a human coordinator decision | Blocked on decision authority | W17-APP-17 to W17-APP-19 | Pending |
| UAT-07 | Database failure gives safe 503 and recovers | Preserved Week 17 failure/recovery record passed before this browser run | Technical pass | W17-TEST-01 | Pending |
| UAT-08 | Desktop and narrow task remain readable and operable | Desktop workflow and 390x844 narrow result were captured; automated 390/768/1440 widget checks passed | Technical pass; participant judgment pending | W17-APP-03, W17-APP-13, W17-TEST-03 | Pending |

## Findings and dispositions

| Finding ID | Reproduction and evidence | Severity | Decision and authority | Owner/due date | Retest |
|---|---|---|---|---|---|
| W17-F-01 | Development UI could not call API because CORS allowed only `https://localhost:8444`; login showed service-unavailable feedback | Major for documented development workflow | Technical fix approved within requested implementation scope; human acceptance authority still pending | Student developer / 2026-12-01 | Allowed explicit comma-separated origins; preflight 204 and full browser path passed |
| W17-F-02 | Valid request was created, then Flutter displayed a dialog lifecycle assertion (`_dependents.isEmpty`) | Major usability defect | Technical fix approved within requested implementation scope; human acceptance authority still pending | Student developer / 2026-12-01 | Kept caller-owned controllers alive through dialog exit; new widget regression and browser workflow passed |

## Acknowledgment

Decision: [ ] Accept  [ ] Accept with conditions  [ ] Reject  [x] Acknowledgment pending

Conditions or reason:

Participant/authorized decision maker name and role:

Signature or verifiable electronic acknowledgment:

Date and timezone:

The student developer must personally complete this section. The technical run does not authorize the automation operator to select an acceptance decision or supply a signature.
