# Week 18 Submission Readiness

Review date: 2026-12-02, Asia/Manila. Laurence Matthew B Manuel, BSIT 3A, individual Project 29.

## Published release update

The user subsequently authorized Git publication. The reviewed groups and annotated `v6.0.0` are now pushed. Final ZIPs were regenerated from source commit `69aed39de7f73468269780583a2ef9ee5edd7e54` and passed exact committed-byte verification. See [the authoritative release record](source/RELEASE.md). The draft decision below records the earlier checkpoint and is superseded for Git/package readiness; real assessment boundaries remain unchanged.

## Original prepublication decision

The documents and evidence are prepared for E3 portfolio review. The reflection and contribution statement now carry Laurence's genuine typed approval dated 2026-12-02. No unanswered personal prompts or pending personal-wording approval remain.

The source/portfolio ZIPs are valid **working-tree drafts**, not yet a final committed `v6.0.0` release. Before submitting a versioned final-source package, the student must execute the reviewed commit groups, regenerate archives from the resulting commit, and create/push the milestone tag and branch. The agent has performed no Git mutation. The local independent ZIP check is `artifacts/week-18/submission-readiness-check.json`.

## Reviewed artifacts

| Item | Review basis | Status |
|---|---|---|
| E3 review, evidence map and readiness guidance | Complete Module 18 and Project 29 requirement mapping; 118 checklist rows | Prepared |
| Reflection and individual contribution | Four answered prompts, exact artifacts, AI acknowledgment; `tests/student-approval.json` | Approved by student |
| Six DOCX and matching PDFs | 13 rendered pages, hash-bound visual review, readable tables and page flow | Verified |
| Actual screenshots | 17 app and two source captures, saved timestamps, fictional data, build/scenario metadata | Verified |
| Functional/security evidence | 27 Laravel tests/238 assertions; 23 Flutter tests; 20 live HTTPS cases; TLS and OpenAPI records | Verified recorded runs |
| Automation and recovery | Four triggers, duplicate prevention, 200.56-second real backoff run, bounded/manual failures, isolated and browser recovery | Verified recorded runs |
| Prior portfolio continuity | Historical artifact hashes remain unchanged; original dates/builds retained | Verified |
| Private-data exclusions | Private environment, keys, databases, dependencies/builds/caches and teacher documents excluded; exact-secret and archive checks | Verified by repeatable checks |
| Source provenance | Base commit plus per-file hashes recorded; no future commit/tag invented | Draft until student commits and repackages |
| Release commands | Explicit reviewed file groups on actual branch `master` and remote `origin`; no broad staging or force push | Prepared for student |

The independent archive checker verifies CRC integrity, safe paths, duplicates, private/dependency exclusions, every member against the workspace, source-manifest hashes, required files and unchanged application source since the verified run. It writes its result outside the ZIP to avoid a self-referential manifest.

## Release step still required

Use `docs/week-18-git-commands.ps1` from the repository root. Review and perform its four commit groups, then run the included `package-final.py --source-ref HEAD` command. The new archive names and embedded manifest identify that exact commit. The guarded annotated tag and push commands follow in the same file. Do not relabel the existing working-tree ZIP as a committed/tagged release.

## Assessment boundaries

Activity 1 remains an instructor-authorized peer-review preparation packet; no peer session is fabricated. Activity 2 is a timed mock-defense script, not an invented oral-practice record. Actual demonstration, examination, panel evaluation, independent viva and any required instructor/coordinator signatures or decisions remain real human actions. These limits are disclosed in the packet; documents do not certify completion of those events.

No instructor-specific Week 18 deadline, upload format or mandatory template has been supplied. Apply one if required. Institutional wording/acceptance and real assessment activity completion cannot be inferred from this technical readiness check.
