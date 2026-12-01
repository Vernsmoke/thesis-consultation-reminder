# Activity 2 Timed Mock Defense Preparation

Laurence Matthew B Manuel, BSIT 3A. Individual Project 29. 1 December 2026, Asia/Manila. Target v6.0.0; uncommitted working tree based on a63da6e.

## Status and decision

Prepared script only. No student oral practice, speaking time, feedback or score is claimed. The instructor retains assessment authority. Computer-assisted technical testing is separate.

Question: how can a short defense reveal evidence-based understanding? Select an eight-minute artifact-led practice over a memorized recital. It tests code tracing and diagnosis but needs a timer, prepared artifacts and honest records. A recital is simpler but may conceal reasoning gaps. Use fictional data, bounded scope and the existing build; no source/config change is required.

## Eight-minute timing matrix

| Interval | Prompt and evidence |
|---|---|
| 0:00-2:00 Trade-off | Compare the durable outbox with client timers or managed workers. Trace Automation.php and the Week 17 ADR. Include database load, ownership and limited capacity. |
| 2:00-4:00 Diagnose | Given /up = 200 and /ready = 503, identify the dependency, safe signal and recovery probes in recovery-results.json. Preserve work and secrets. |
| 4:00-6:00 Interpret | Explain attempts, available_at and one receipt in automation-results.json. Distinguish unit clock travel from real backoff. |
| 6:00-8:00 Residual risk | Interpret Week 16 peak 6.648 rps against 8 rps. Explain staging, real transport, backup and identity work still unverified. |

## Acceptance and actual-practice record

Target all four prompts within eight minutes, trace one source/test independently and separate observation from inference. Missing evidence requires a verification step. After real practice, record date/time/timezone, participants, revision/data, actual segment times, artifact IDs, answer/uncertainty notes, genuine feedback and one next target. Do not invent a signature or mark.

---PAGE---


# Activity 2 Interpretation

## Observed facts

The Module 18 task requires a timed mock defense covering one design trade-off, one failure diagnosis, one evidence interpretation and one residual risk. An eight-minute sequence and artifact matrix have been prepared. No actual student speaking time, question response, practice recording, score or reviewer judgment exists in this Week 18 record.

The technical artifacts support meaningful questions: the final live API collection has 20 passing scenarios; Laravel has 27 passing tests with 238 assertions; Flutter has 23 passing tests; the isolated dependency fixture records safe failure and primary readiness afterward. Real-time automation records and prior workload measurements provide further evidence to interpret. These results establish tested behavior in a controlled environment, not the student's independent oral competence.

## Reasoned conclusions

An artifact-led practice is more likely to reveal a gap than repeating a prepared conclusion. A learner must explain why a duplicate event is suppressed, distinguish authentication from authorization and explain why zero observed errors cannot compensate for failed throughput. A timed failure prompt also tests whether the learner can preserve work and propose recovery without exposing secrets or inventing successful restoration.

The selected approach meets the four task categories with low additional implementation effort. It keeps privacy risks small by using fictional records and sanitized artifacts. Its reliability depends on preflight and offline evidence; performance is judged against the timing target only after real practice. The student owns answers, the reviewer owns genuine feedback and the instructor owns assessment. Its disadvantages are preparation overhead and the possibility of overfitting answers to familiar artifacts.

## Recommendations and next improvement

Conduct the real eight-minute practice using a timer, record actual segment times and identify one weak explanation. Repeat that explanation with a different artifact or hypothetical failure so the student must reason rather than recite. Preserve uncertainty and improvements honestly. Use one realistic next goal, such as tracing the idempotency transaction without reading the prepared answer.

An appropriate adverse prompt is a timed-out create whose save outcome is unknown. The safe explanation is to inspect the current result and retry the same payload/key, rather than generate another key blindly. No fixture attack or workflow feature is required. Keep the packet labeled preparation until an actual session supplies its missing human evidence.
