# Final Reflection and Individual Contribution

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. Approved 2 December 2026, Asia/Manila. Evidence captured 1 December; working tree based on a63da6e.

AI assisted reflection and contribution statement reviewed and approved by Laurence through typed approval in this chat on 2 December 2026. It draws on recorded results and his confirmed Week 17 reflection. Approval does not imply an examination result or unaided work history.

## Reliability and security decision

The strongest reliability choice was keeping automation in a durable server-side outbox with unique event keys, bounded retries and visible manual review. The final real-time run supports this choice: a transient failure recovered on attempt two with one receipt, permanent failure stopped on attempt one, and persistent timeout stopped after three attempts. This is stronger evidence than one successful demonstration. Backend authorization and server-only keys also keep privileged decisions outside the public Flutter client.

## Difficult failure and better test design

Dependency-failure timing was the most difficult reproducibility issue identified in the recorded work and the previously confirmed reflection. Connection behavior and stopped services affected results. The isolated unavailable-database fixture made the failure explainable: liveness remained 200, readiness returned safe 503, and the main service remained ready afterward. Repeated staging trials with controlled delay, synchronized timestamps and measured recovery would improve the test. A client timeout alone cannot establish whether a write saved.

## Individual contribution and explainability

This is my registered individual Project 29, developed with acknowledged AI assistance. My previously confirmed reflection identifies the bounded consultation and automation flow as independently explainable. Supporting artifacts are ConsultationController.php, Automation.php, frontend/lib/api.dart, the tests and OpenAPI contract. An independent demonstration should trace a request through validation, authorization, idempotency, persistence and follow-up. A suitable modification exercise is changing a reminder interval in backend/config/automation.php and rerunning the relevant automation tests; this exercise is proposed, not claimed as performed. The Week 18 technical runs were computer-assisted, not an independent student viva.

## Responsible next steps

The next priority is maintained multi-worker staging and renewed peak testing: Week 16 achieved 6.648 rps against the 8 rps target. A maintainer should also verify alerts, supervised restart, encrypted backup restoration, institutional identity/privacy, certificate and secret lifecycle, and real notification behavior. These remain outside the single-machine, fictional-data, simulated-transport evidence. Successful functional tests therefore support a controlled demonstration, not production readiness or institutional acceptance.
