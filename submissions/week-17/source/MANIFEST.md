# Week 17 Source Manifest

The Week 17 application-source fixes are recorded in commit `493cf96` on top of confirmed Week 16 continuity. Laurence supplied a typed student-tester Accept decision and confirmed the reflection on 2026-12-01. Annotated tag `v5.0.0` points to evidence revision `eefc856` and was pushed to `origin`.

The continuous source remains in `frontend/`, `backend/`, `docs/`, root guidance, and the Week 17 verification assets. Earlier `submissions/week-13` through `week-16` folders are preserved as historical evidence and must not be refreshed with Week 17 code.

Any source archive labeled `v5.0.0` must be generated directly from the existing tag without moving it. Exclude `.git`, `vendor`, `.dart_tool`, Flutter `build`, `.env`, databases, logs with secrets, private keys, TLS material, caches, temporary render folders, and submission ZIPs. Preserve lockfiles, migrations, fictional seeders, `.env.example`, OpenAPI, tests, and run instructions. A regenerated post-review documentation package must identify its later documentation commit separately because the immutable milestone tag predates the reconciliation.
