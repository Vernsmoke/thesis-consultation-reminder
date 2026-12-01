# Controlled UAT Plan

Prepared 2026-11-18 and technically executed through authorized computer automation on 2026-12-01 Asia/Manila. The final application fixes are in `493cf96`; the annotated `v5.0.0` tag points to the student-acknowledged evidence revision `eefc856`. Laurence Matthew B Manuel subsequently reviewed the controlled results and supplied a typed **Accept** decision as the student tester. That acknowledgment does not claim institutional process-owner or coordinator approval.

## Scope and authority

The bounded workflow covers request, confirmation, agenda, meeting status, action items, follow-up, simulated reminders, missed-session handling, deadlines, progress summaries, and manual review. Real thesis files, grades, plagiarism checks, video, live messaging, production data, and production deployment are excluded.

Representative roles are student researcher, assigned adviser, panel member, and coordinator. Laurence may acknowledge his own student-facing controlled test and technical work. The instructor or assigned university-office representative must approve any claim of institutional stakeholder acceptance and name any adviser, panel, coordinator, or process-owner participant. The process owner accepts office workflow fitness; the security/technical maintainer accepts only technical controls. Student acknowledgment is therefore recorded separately from institutional acceptance.

## Environment and data

Use the Week 16 controlled local HTTPS topology, current dedicated test schema, simulated transport, and fictional `example.test` identities. Record exact commit or `working tree based on <commit>`, browser, OS, Laravel/PHP/Flutter/MariaDB versions, start/end time, facilitator, participant role, and correlation IDs. Do not record passwords or bearer tokens.

## Session rules

The facilitator reads the task and success criterion without coaching clicks or expected opinions. The participant may stop, ask for clarification, or decline acknowledgment. Record observable behavior separately from comments. A blocker prevents a required scenario; a major finding materially impairs it; a minor finding does not prevent completion; a change request is outside the accepted requirement. Only the authorized decision role may accept, reject, defer, or approve a fix.

## Acceptance threshold

All eight scenarios were reviewed; seven have technical pass evidence and UAT-06 remains blocked because a real coordinator resolution was not authorized. Laurence accepted the controlled student test and reviewed technical evidence. Full stakeholder acceptance still requires UAT-01 through UAT-06 to pass, no open blocker or major finding, safe adverse behavior, successful recovery, complete evidence, and an authorized process-owner acknowledgment. UAT-07 and UAT-08 support resilience and usability interpretation but do not override the Week 16 failed peak-throughput criterion.

| ID | Participant task and measurable criterion | Authority | Required evidence |
|---|---|---|---|
| UAT-01 | Student signs in and submits one future consultation with agenda; one request appears within 5 seconds and a repeated identical submission creates no duplicate. | Process owner | Screen, API result, record ID, time |
| UAT-02 | Assigned adviser confirms the request and adds one future-due action; both states appear after refresh within 5 seconds. | Adviser/process owner | Before/after screens, audit correlation |
| UAT-03 | Student completes the owned action; status becomes done while an unassigned student is denied. | Process owner | Success and 403 evidence |
| UAT-04 | Panel sees only assigned consultation data and cannot mutate adviser/coordinator actions. | Process owner | Role-filtered view and denial |
| UAT-05 | Invalid agenda/date and invalid transition are rejected with understandable feedback and no state change. | Process owner | UI message, 422/409, unchanged record |
| UAT-06 | Coordinator records a 10-500 character resolution for a manual-review item; no resend occurs. | Coordinator/process owner | Queue view, resolution, audit |
| UAT-07 | With database unavailable, readiness returns safe 503 within 5 seconds; after restoration it returns 200 without data corruption. | Technical maintainer | Timings, safe response, recovery log |
| UAT-08 | At desktop and 640px width, participant completes the principal task by keyboard with readable labels, visible focus, and no horizontal task-blocking overflow. | Process owner | Viewport, observation, screenshot |

## Finding and fix gate

A finding must include scenario, reproduction, expected/actual result, severity, evidence, owner, and authority disposition. Implementation begins only after an authorized `approve fix` disposition. Retest must repeat the original case and the relevant regression suite. The 2026-12-01 technical run produced two actual defects and retests recorded in `uat-retest-record.md`; they are not attributed to a separate adviser, panel member, or coordinator. Laurence later accepted the controlled results as the student tester. Institutional stakeholder acceptance and UAT-06 remain pending.
