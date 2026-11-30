# Controlled UAT Plan

Prepared 2026-11-18 and technically executed through authorized computer automation on 2026-12-01 Asia/Manila for candidate v5.0.0 from the uncommitted Week 17 working tree based on `7c5b3ce`. This plan does not claim human participant approval or acknowledgment.

## Scope and authority

The bounded workflow covers request, confirmation, agenda, meeting status, action items, follow-up, simulated reminders, missed-session handling, deadlines, progress summaries, and manual review. Real thesis files, grades, plagiarism checks, video, live messaging, production data, and production deployment are excluded.

Representative roles are student researcher, assigned adviser, panel member, and coordinator. The instructor or assigned university-office representative must approve the plan and name the participant(s). The process owner accepts workflow fitness; the security/technical maintainer accepts only technical controls; neither the student developer nor facilitator may self-approve stakeholder acceptance.

## Environment and data

Use the Week 16 controlled local HTTPS topology, current dedicated test schema, simulated transport, and fictional `example.test` identities. Record exact commit or `working tree based on <commit>`, browser, OS, Laravel/PHP/Flutter/MariaDB versions, start/end time, facilitator, participant role, and correlation IDs. Do not record passwords or bearer tokens.

## Session rules

The facilitator reads the task and success criterion without coaching clicks or expected opinions. The participant may stop, ask for clarification, or decline acknowledgment. Record observable behavior separately from comments. A blocker prevents a required scenario; a major finding materially impairs it; a minor finding does not prevent completion; a change request is outside the accepted requirement. Only the authorized decision role may accept, reject, defer, or approve a fix.

## Acceptance threshold

All eight core scenarios must be attempted. UAT can be accepted only when UAT-01 through UAT-06 pass, no open blocker or major finding remains, validation and unauthorized cases fail safely, recovery succeeds, evidence is complete, and the authorized process owner acknowledges the result. UAT-07 and UAT-08 support resilience and usability interpretation but do not override the Week 16 failed peak-throughput criterion.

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

A finding must include scenario, reproduction, expected/actual result, severity, evidence, owner, and authority disposition. Implementation begins only after an authorized `approve fix` disposition. Retest must repeat the original case and the relevant regression suite. The 2026-12-01 technical run produced two actual defects and retests recorded in `uat-retest-record.md`; they are not attributed to a human participant. Human comments and acceptance remain pending.
