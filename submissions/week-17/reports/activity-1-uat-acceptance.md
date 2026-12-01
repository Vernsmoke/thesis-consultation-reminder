# Activity 1 Measurable UAT Acceptance and Decision Authority

**Student:** Laurence Matthew B Manuel | **Section:** BSIT 3A | **Assessment:** Week 17 Activity 1 | **Date:** 18 November 2026 Asia Manila

## Decision question

What observable criteria, evidence, and authorized decisions are required before the bounded Thesis Consultation Reminder System can be accepted for controlled ordinary-use evaluation?

## Selected approach

Use scenario-based UAT with role-specific tasks, measurable outcomes, controlled fictional data, and an independent acknowledgment record. The alternative was a developer-led demonstration followed by a general satisfaction question. That approach is faster but was rejected because it encourages coaching, produces vague acceptance, and cannot trace a decision to a requirement or adverse case.

The selected approach costs more participant time and requires an authorized process owner. It also requires the facilitator to separate observations from participant comments and prevents the developer from self-approving acceptance.

## Measurable criteria

| Vague statement | Measurable criterion | Authorized decision role | Acceptance evidence |
|---|---|---|---|
| Requests work | A student creates exactly one future request within 5 seconds; identical replay creates no duplicate | Process owner | UI/API result, record ID and time |
| Advisers can manage meetings | Assigned adviser confirms and adds an action; unassigned actor receives 403 | Adviser plus process owner | Before/after state and denial |
| Follow-up works | Student owner completes the assigned action; status remains after refresh | Process owner | State evidence and audit ID |
| Panel access is safe | Panel reads only assigned consultations and cannot mutate restricted operations | Process owner | Visible set and forbidden response |
| Validation is clear | Invalid agenda/date returns understandable feedback and creates no row | Process owner | UI feedback, 422, record check |
| Automation is reliable | Coordinator resolves manual-review item with reason; no automatic resend occurs | Coordinator/process owner | Queue state and audit record |
| Failure is recoverable | Isolated database failure produces safe 503 within 5 seconds, then 200 after restoration | Technical maintainer | Timings and recovery log |
| Interface is usable | Principal task completes by keyboard at desktop and 640px without task-blocking overflow | Process owner | Observation sheet and viewport evidence |

## Acceptance rule and evidence

UAT-01 through UAT-06 must pass, no open blocker or major finding may remain, adverse cases must fail safely, and the authorized process owner must acknowledge the decision. Technical verification may support but cannot replace participant judgment. Files use descriptive evidence IDs; logs exclude tokens, passwords, keys, and unnecessary personal text.

## Adverse case

The participant attempts an invalid past schedule and an unassigned-role mutation. Expected behavior is clear validation or 403, no state mutation, a safe correlation identifier, and no secret disclosure. A success response, data change, raw exception, or inaccessible recovery path is a failed criterion.

## Limitations and improvement

The student tester reviewed the controlled technical evidence and supplied a typed Accept decision on 2026-12-01. This is genuine student acknowledgment, but it is not institutional process-owner or coordinator approval. UAT-06 remains pending if the instructor requires a real coordinator resolution. The next improvement is an instructor-approved session representing the process-owner perspective.

## Interpretation

**Observed facts.** Automated and live technical evidence covers normal and adverse behavior. Laurence Matthew B Manuel reviewed it and electronically acknowledged Accept as the student tester; no adviser, panel, coordinator, or institutional process-owner acknowledgment exists.

**Reasoned conclusion.** Measurable role-based criteria reduce ambiguity and make rejection as informative as acceptance. They also expose that stakeholder authority is an external dependency.

**Recommendation.** Retain the student's controlled acceptance, keep UAT-06 and institutional acceptance explicitly pending, and obtain external authority only if required by the instructor.
