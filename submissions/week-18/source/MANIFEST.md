# Week18 Source and Portfolio Manifest

Status: **WORKING-TREE DRAFT**, target milestone v6.0.0, not a tagged release. Base commit `a63da6e94bca217509f95c4c5f01a59f8c2be517` on verified branch `master`. Remote origin/master was verified at that same SHA. Existing v5.0.0 remains immutable; v6.0.0 did not exist at remote verification.

The final application change is the descriptive banner in frontend/lib/main.dart. Shared README/changelog/status and Week18 evidence/preparation are additional working-tree changes. No schema or workflow feature was added. Exact paths, sizes and SHA256 values are in source-files.json; source digest `4c121fdab38e8390b42283f3f8c646334246fb448749267337e34e274c24dc5c`. The manifest identifies an uncommitted source state honestly rather than assigning it a future commit.

Archives are local ignored outputs under artifacts/week-18. Source includes lockfiles, migrations, controlled seeders, configuration example, OpenAPI, tests and setup/runbooks. The full portfolio combines this source with tracked historical Week13-17 artifacts and reviewed Week18 materials, preserving original dates/builds. Private .env, keyring/TLS keys, databases, installed dependencies, build/cache/tmp directories, Git metadata, teacher DOCX files and unrelated untracked files are excluded.

Repeat from the repository root with the bundled Python runtime: `submissions/week-18/tests/package-final.py --manifest-only`, validate the artifacts, then `submissions/week-18/tests/package-final.py`. The draft package requires a passed artifact-validation.json gate and a current source manifest.

After the student's reviewed commits, run `submissions/week-18/tests/package-final.py --source-ref HEAD`. This reads committed bytes through read-only Git and creates a new source/portfolio archive named for the full resolved commit. It does not stage/commit/tag/push or rewrite this tracked draft record. Its embedded SOURCE_MANIFEST.json records the exact committed SHA and all source hashes. Record the resulting archive name/hash alongside the submission. A documentation-only later commit can be identified separately; never relabel a later source tree as an earlier tag.

The package is E3 preparation and technical evidence, including the reflection/contribution statement approved by Laurence on 2026-12-02. Authorized peer review, actual oral practice/examination and institutional acknowledgments remain explicitly pending as listed in the checklist.
