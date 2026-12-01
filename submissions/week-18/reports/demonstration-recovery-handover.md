# Final Demonstration and Recovery Guide

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. 1 December 2026, Asia/Manila. Target v6.0.0; uncommitted working tree based on a63da6e.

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
| 10:00-11:00 | Run isolated failure fixture: /up = 200, /ready = 503, no secret error detail; return to main /ready = 200. Show the prepared offline evidence if live services are unavailable. |
| 11:00-12:00 | Interpret regression counts, peak-throughput limitation, maintenance ownership and next verification. Leave time for questions; never claim the panel accepted the result. |

## Observable acceptance criteria

Each normal mutation returns its documented 200/201 and appears after refresh. Invalid requests return 422; missing token 401; forbidden role/owner 403; unknown entity 404; duplicate conflicts/invalid transitions 409. Replayed identical create returns the original ID. The isolated dependency failure produces safe 503 without changing the main dataset. Final API tests use a ten-second bound; small local timings do not establish capacity or an availability SLA.



# Recovery and bounded handover

## Prepared failure and fallback

Run tests/rehearse-recovery.py with the bundled Python runtime from the repository root. It launches an isolated Laravel instance on 8001 with unreachable database port 65530, captures liveness/readiness and terminates its own fixture. The primary environment is never redirected. The prediction is recorded before the probes. Final tests/recovery-results.json records the actual safe 503 and main 200.

If the primary service actually fails, stop the affected demonstration, note the time and correlation reference, preserve safe logs, and distinguish process health from database readiness. The local operator restores the existing dependency and reruns readiness, login and read checks before resuming. Rerun consultations:tick only after recovery; retain attempts and manual-review state. Never delete work or substitute a screenshot while calling it live.

Backup order: final PDF and evidence index; Week 18 screenshots; final API, automation and recovery JSON; prior Week 13-17 evidence with original dates. Explain the limitation if an offline viewer or backup device is unavailable. A second-device or removable-drive transfer has not been performed or claimed.

## Operations and maintenance ownership

- Student owner: review source/evidence, provide personal reflection, perform Git/release actions and independently explain the solution.
- Assigned adviser: confirm schedules, record meeting status and define actions. Student owner completes follow-up; panel reads assigned consultations.
- Coordinator: inspect manual-review queue and record an actual human handling decision. Automated test resolution proves code behavior only.
- Local maintainer: supervise MariaDB, API and scheduler; inspect readiness, queue age and safe logs each session; patch dependencies with regression evidence; rotate private configuration and short-lived certificates before expiry.
- Institutional owner/instructor: decide authorized data, participant scope, deployment/acceptance and examination outcomes. These powers are not inferred from student technical acceptance.

## Handover limit and next work

Handover covers the controlled educational prototype, setup/example configuration, API contract, test scripts, diagrams, evidence and runbooks. No production secrets or databases are packaged. Setup needs the existing private fixture password or a newly chosen local password and server-only key provisioning.

Before broader use, an authorized owner must verify peak capacity with maintained multi-worker staging, supervised restart, centralized alerts, encrypted backup restoration and recovery targets, institutional identity/privacy, certificate/secret lifecycle and real notification transport. Week 16 achieved 6.648 rps against 8 rps; a successful final functional run cannot erase that failure. No actual database-restore rehearsal or production approval is claimed.

## Release and source provenance

Use source/MANIFEST.md and the reviewed docs/week-18-git-commands.ps1. The local source snapshot identifies the exact base commit and per-file hashes for the uncommitted final polish. It is labeled a working-tree draft. After the student creates the source commit, regenerate from that commit and record its full SHA. Do not call the current ZIP v6.0.0 before the tag exists. Never move previous tags.
