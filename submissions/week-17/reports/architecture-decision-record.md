# Activity 2 Architecture Alternatives and Final Recommendation

**Student:** Laurence Matthew B Manuel | **Section:** BSIT 3A | **Assessment:** Week 17 Activity 2 | **Date:** 18 November 2026 Asia Manila

## Decision question

Which architecture should carry Project 29 through controlled UAT while preserving explainability, security controls, evidence reproducibility, and a credible path to broader nonproduction evaluation?

## Context and constraints

The implemented solution is Flutter Web, Laravel, MariaDB, a scheduler, a simulated notification transport, and a controlled HTTPS gateway. It runs on one Windows/XAMPP machine. Ordinary load passed, while peak throughput reached 6.648 requests per second against the declared 8 rps threshold. There is no approved hosting budget, institutional identity provider, public domain, production certificate, monitored staging platform, real notification provider, or production-data authorization.

## Alternatives

**A. Retain the controlled modular monolith for UAT.** Flutter remains a public client; Laravel owns authorization and workflow logic; MariaDB owns state; the scheduler processes the durable outbox; the local gateway provides controlled HTTPS. Advantages are low cost, individual explainability, existing test evidence, and small change risk. Disadvantages are a single-machine failure domain, manual supervision, limited peak capacity, and local certificate/key operations.

**B. Deploy a managed multi-worker staging topology.** A maintained reverse proxy terminates institutional TLS, multiple Laravel workers serve the API, a dedicated queue/scheduler worker handles automation, managed MariaDB provides backups, and monitoring/alerts are centralized. Advantages are better capacity, supervision, observability, and operational separation. Disadvantages are cost, deployment complexity, new credentials, institutional ownership decisions, migration/backup work, and a much larger verification surface.

## Weighted comparison

Scores use 1 poor through 5 strong. Weights reflect the immediate controlled-UAT decision, not a permanent production architecture.

| Criterion | Weight | A score | A weighted | B score | B weighted |
|---|---:|---:|---:|---:|---:|
| Functional fit | 20 | 5 | 100 | 5 | 100 |
| Security within approved scope | 15 | 4 | 60 | 4 | 60 |
| Reliability evidence | 15 | 4 | 60 | 3 | 45 |
| Performance capacity | 10 | 2 | 20 | 5 | 50 |
| Implementation effort | 15 | 5 | 75 | 2 | 30 |
| Available skills and ownership | 10 | 5 | 50 | 2 | 20 |
| Cost | 5 | 5 | 25 | 2 | 10 |
| Verification and explainability | 10 | 5 | 50 | 3 | 30 |
| **Total out of 500** | **100** |  | **440** |  | **345** |

## Sensitivity analysis

The recommendation was tested by changing priorities rather than assuming the initial weights were neutral.

| Weighting case | Main change | A total | B total | Result |
|---|---|---:|---:|---|
| Controlled UAT baseline | Effort, skills and verification remain important | 440 | 345 | A wins |
| Capacity and operations | Performance 25, reliability 20, effort 5, skills 5, cost 5 | 385 | 410 | B wins |
| Security and privacy review | Security 30, reliability 20, ownership 15 | 420 | 365 | A wins narrowly because B lacks assigned institutional ownership/evidence |

The result is sensitive to the decision horizon. Alternative A is the defensible UAT choice. Alternative B becomes preferable when broader concurrency and supervised operation are authorized and funded.

## Decision and consequences

Select Alternative A for controlled Week 17 UAT. Do not describe it as production-ready. Its existing evidence makes stakeholder evaluation reproducible without introducing unverified infrastructure. The decision accepts limited capacity, manual operations, and a single failure domain. It creates responsibilities to preserve controlled data, keep the scheduler and readiness checks supervised, rotate local credentials, and stop if the environment differs materially.

Adopt Alternative B only after an authorized system owner supplies the staging environment, operational roles, secret/certificate lifecycle, backup requirements, monitoring thresholds, and data-governance approval. Then migrate in a reversible release and rerun functional, security, recovery, endurance, and peak tests.

## Adverse case and review condition

If UAT concurrency or peak-deadline demand is required, Alternative A fails the existing throughput criterion and must not be accepted for that use. Review this decision after real UAT, any material workflow change, approval of institutional hosting, or evidence that peak capacity and restore targets are required.

## Interpretation

**Observed facts.** Alternative A is implemented and verified across Weeks 13-16. It passed ordinary load but failed the peak throughput target. Alternative B has not been deployed or measured.

**Reasoned conclusion.** Evidence maturity and bounded scope outweigh theoretical capacity for the immediate UAT decision. Changed capacity weights reverse the result, demonstrating that the recommendation is conditional rather than universal.

**Recommendation.** Use A for controlled UAT and treat B as the next architecture evaluation, not as an unverified claim of improvement.
