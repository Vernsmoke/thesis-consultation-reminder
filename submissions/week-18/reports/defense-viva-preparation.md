# Architecture Defense and Viva Preparation

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. 1 December 2026, Asia/Manila. Target v6.0.0; uncommitted working tree based on a63da6e.

## Architecture and trust boundaries

See diagrams/annotated-architecture.png and editable Mermaid/SVG. Flutter owns interaction and UI feedback. Laravel owns identity, authorization and business rules. MariaDB stores workflow state, hashed sessions, unique keys, outbox, receipts and audits. Only the operator runs the scheduled worker.

The gateway terminates local TLS and forwards over loopback HTTP. Browser captures use the development origin; separate HTTPS tests validate transport. These are nonproduction modes. Private config/keyring are excluded; logs contain event/entity/correlation metadata.

## Decision record and alternatives

Question: how can the final demonstration remain reproducible and explainable without introducing new unverified infrastructure?

Select the existing modular Laravel application, relational outbox and controlled live demonstration with offline evidence fallback. A managed multi-worker staging alternative could improve supervision and capacity, but needs hosting, owner, credentials, privacy decisions, migration and fresh tests. Client timers are simpler but cannot run reliably after the browser closes and cannot own privileged work.

Fit, skills, low change effort and existing tests favor this stack. Backend controls protect the client boundary; durable state supports recovery. Limited capacity, one host, manual supervision and certificate upkeep are accepted disadvantages. Review after workload/deployment/data/transport changes. Week 17 scores favor it 440 to 345, but capacity weighting reverses the result 385 to 410.

## Security and reliability explanation

Password verification uses framework hashing; sessions store SHA256 hashes of random bearer tokens with two-hour expiry. Roles come from the stored actor. The secure exchange uses PHP OpenSSL AES-256-GCM, random 12-byte nonce, 16-byte tag and authenticated metadata. Five-minute expiry and unique accepted message IDs address freshness/replay; encryption alone does not. Keys remain outside Flutter and source. Shared-key authenticated encryption does not establish independent nonrepudiation.

Unique user/request keys prevent duplicate creates and reject changed payloads. Unique event keys prevent duplicate scan work; row locks and one unique receipt protect simulated delivery. Three total attempts use 60 x 2^(attempt-1) seconds plus 0-15 seconds jitter. Permanent failures stop immediately for manual review. A batch stops after three transient outcomes. These local transactions cannot guarantee exactly-once effects at an external email/SMS provider.



# Evidence-grounded viva sheet

Use each prompt to trace a requirement, source location, test, rejected alternative and limitation. Speak in your own words; these are study prompts and reasoning anchors, not a recorded oral defense.

1. Trace a request from Flutter requestDialog through Api.call, ApiContext, ConsultationController.store and the database. Explain server validation, ownership and the idempotency transaction. Evidence: F02-F05 and WorkflowTest.
2. Why does a panel mutation fail even if a caller constructs the request manually? Trace visible/item and transition; compare UI hiding with trusted authorization. Evidence: F07 and owner/role regressions.
3. What happens when a request times out after saving? Explain retaining the same idempotency key; compare a safe replay with a new-key duplicate. For action writes without a key, inspect current state before retrying.
4. Diagnose /up = 200 and /ready = 503. Identify the database dependency, inspect the safe error and retained logs, then propose readiness/login/read checks after restoration. Do not infer data loss from a liveness result.
5. Interpret a transient event's attempts and available_at. Explain why an early tick does not retry, why the final receipt count is one, and why three total attempts is bounded. Evidence: real automation JSON plus unit clock-travel tests, clearly distinguished.
6. Explain how a permanent or exhausted failure becomes actionable without claiming delivery. Who may resolve it? Distinguish automated fixture tests from a real coordinator decision.
7. Why are hashing, TLS and GCM different controls? Identify what each protects, why Flutter cannot protect a service key, and how replay is rejected separately from authenticated decryption.
8. Interpret Week 16 peak 6.648 rps against 8 rps with zero errors and p95 under 2 seconds. Throughput still fails; zero observed errors does not prove adequate capacity. Propose measured staging work without claiming it already succeeds.
9. Explain the Week 17 architecture score reversal when priorities change. Identify the operational owner and evidence still needed for managed staging.
10. Identify a source file you can independently explain and safely modify. Demonstrate a small change only if requested in the actual viva, rerun the relevant tests and acknowledge AI assistance. This claim must come from the student.

## Uncertainty and ethical response

When evidence is missing, state what is known, what is uncertain and the next bounded test. Do not guess a production guarantee, instructor rule, stakeholder reaction or personal experience. Keep the approved Project 29 scope and fictional data visible. Instructor closed-resource directions override this preparation packet during examination.
