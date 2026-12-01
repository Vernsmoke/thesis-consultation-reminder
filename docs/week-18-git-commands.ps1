# REVIEWED COMMANDS FOR THE STUDENT — NOT EXECUTED BY THE AGENT.
# Run one coherent group at a time from the repository root and review the staged diff.
# These groups organize the final verified working tree; they do not claim historical
# intermediate builds. No Git mutation was performed in preparing this file.
# Explicit paths exclude unrelated MAC_SETUP_CHECKLIST.md, earlier untracked renders,
# tools/extract_docx_structure.py, ignored tmp/build/dependency files and local ZIPs.
# Technical preparation and student-approved reflection are ready; peer/examination actions remain
# labeled pending. Do not describe this tag as examination or production acceptance.
Set-Location 'C:/Users/Laure/Documents/ChatGPT/IPT'
if ((git branch --show-current) -ne 'master') { throw 'Expected reviewed branch master; inspect before proceeding.' }
if ((git remote get-url origin) -ne 'https://github.com/Vernsmoke/thesis-consultation-reminder.git') { throw 'Remote differs from reviewed target.' }
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) { throw 'Existing staged content needs review before using these groups.' }
git status --short

# Polish final boundary labels
$sourcePaths = @(
    'frontend/lib/main.dart',
    'README.md',
    'CHANGELOG.md'
)
git add -- $sourcePaths
if ($LASTEXITCODE -ne 0) { throw 'Staging failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Staged whitespace check failed.' }
git diff --cached --stat
git diff --cached
git commit -m "chore(week18): reconcile final prototype boundary and guidance"
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; inspect before continuing.' }

# Preserve final verification and evidence
$verificationPaths = @(
    'submissions/week-18/logs/artifact-validation.json',
    'submissions/week-18/logs/automation-run.txt',
    'submissions/week-18/logs/backend-tests.txt',
    'submissions/week-18/logs/final-readiness.json',
    'submissions/week-18/logs/flutter-analysis.txt',
    'submissions/week-18/logs/flutter-build.txt',
    'submissions/week-18/logs/flutter-tests.txt',
    'submissions/week-18/logs/openapi-verification.txt',
    'submissions/week-18/logs/remote-state-submission.txt',
    'submissions/week-18/logs/remote-state.txt',
    'submissions/week-18/logs/secret-scan.json',
    'submissions/week-18/logs/visual-review.json',
    'submissions/week-18/screenshots/SCREENSHOT_METADATA.json',
    'submissions/week-18/screenshots/app/W18-APP-01-client-validation.png',
    'submissions/week-18/screenshots/app/W18-APP-02-student-follow-up-desktop.png',
    'submissions/week-18/screenshots/app/W18-APP-03-request-validation.png',
    'submissions/week-18/screenshots/app/W18-APP-04-browser-request-saved.png',
    'submissions/week-18/screenshots/app/W18-APP-05-adviser-confirmed.png',
    'submissions/week-18/screenshots/app/W18-APP-06-adviser-action-open.png',
    'submissions/week-18/screenshots/app/W18-APP-07-follow-up-done.png',
    'submissions/week-18/screenshots/app/W18-APP-08-tablet-layout.png',
    'submissions/week-18/screenshots/app/W18-APP-09-narrow-layout.png',
    'submissions/week-18/screenshots/app/W18-APP-10-panel-read-only.png',
    'submissions/week-18/screenshots/app/W18-APP-11-automation-retry-manual-review.png',
    'submissions/week-18/screenshots/app/W18-APP-12-coordinator-manual-review.png',
    'submissions/week-18/screenshots/app/W18-APP-13-simulated-updates.png',
    'submissions/week-18/screenshots/app/W18-APP-14-network-failure.png',
    'submissions/week-18/screenshots/app/W18-APP-15-timeout-feedback.png',
    'submissions/week-18/screenshots/app/W18-APP-16-safe-server-error.png',
    'submissions/week-18/screenshots/app/W18-APP-17-browser-recovered.png',
    'submissions/week-18/screenshots/source/W18-SRC-01-automation-trigger-source.png',
    'submissions/week-18/screenshots/source/W18-SRC-02-bounded-retry-source.png',
    'submissions/week-18/tests/audit-final.py',
    'submissions/week-18/tests/automation-results.json',
    'submissions/week-18/tests/browser-console-summary.json',
    'submissions/week-18/tests/check-submission.py',
    'submissions/week-18/tests/final-api-results.json',
    'submissions/week-18/tests/final-execution-record.md',
    'submissions/week-18/tests/phpunit-results.xml',
    'submissions/week-18/tests/prior-portfolio-audit.json',
    'submissions/week-18/tests/recovery-results.json',
    'submissions/week-18/tests/rehearse-automation.php',
    'submissions/week-18/tests/rehearse-recovery.py',
    'submissions/week-18/tests/requirement-sources.json',
    'submissions/week-18/tests/serve-final.mjs',
    'submissions/week-18/tests/student-approval.json',
    'submissions/week-18/tests/tls-results.json',
    'submissions/week-18/tests/verify-final-api.py'
)
git add -- $verificationPaths
if ($LASTEXITCODE -ne 0) { throw 'Staging failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Staged whitespace check failed.' }
git diff --cached --stat
git diff --cached
git commit -m "test(week18): rehearse workflow automation and recovery"
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; inspect before continuing.' }

# Prepare E3 defense portfolio
$portfolioPaths = @(
    'submissions/week-18/EVIDENCE_INDEX.md',
    'submissions/week-18/SUBMISSION_CHECKLIST.md',
    'submissions/week-18/SUBMISSION_CONTENTS.md',
    'submissions/week-18/SUBMISSION_READINESS.md',
    'submissions/week-18/diagrams/annotated-architecture.mmd',
    'submissions/week-18/diagrams/annotated-architecture.pdf',
    'submissions/week-18/diagrams/annotated-architecture.png',
    'submissions/week-18/diagrams/annotated-architecture.svg',
    'submissions/week-18/reports/E3-final-integration-review.docx',
    'submissions/week-18/reports/E3-final-integration-review.md',
    'submissions/week-18/reports/E3-final-integration-review.pdf',
    'submissions/week-18/reports/README.md',
    'submissions/week-18/reports/activity-1-peer-review-preparation.docx',
    'submissions/week-18/reports/activity-1-peer-review-preparation.md',
    'submissions/week-18/reports/activity-1-peer-review-preparation.pdf',
    'submissions/week-18/reports/activity-2-timed-defense-preparation.docx',
    'submissions/week-18/reports/activity-2-timed-defense-preparation.md',
    'submissions/week-18/reports/activity-2-timed-defense-preparation.pdf',
    'submissions/week-18/reports/defense-viva-preparation.docx',
    'submissions/week-18/reports/defense-viva-preparation.md',
    'submissions/week-18/reports/defense-viva-preparation.pdf',
    'submissions/week-18/reports/demonstration-recovery-handover.docx',
    'submissions/week-18/reports/demonstration-recovery-handover.md',
    'submissions/week-18/reports/demonstration-recovery-handover.pdf',
    'submissions/week-18/reports/reflection-contribution-preparation.docx',
    'submissions/week-18/reports/reflection-contribution-preparation.md',
    'submissions/week-18/reports/reflection-contribution-preparation.pdf',
    'submissions/week-18/tests/build-diagram.py',
    'submissions/week-18/tests/build-portfolio.py',
    'submissions/week-18/tests/prepare-indexes.py'
)
git add -- $portfolioPaths
if ($LASTEXITCODE -ne 0) { throw 'Staging failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Staged whitespace check failed.' }
git diff --cached --stat
git diff --cached
git commit -m "docs(week18): prepare E3 demonstration and defense portfolio"
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; inspect before continuing.' }

# Record provenance and handover
$handoffPaths = @(
    'submissions/week-18/tests/package-final.py',
    'submissions/week-18/tests/review-package.py',
    'submissions/week-18/tests/prepare-git-commands.py',
    'submissions/week-18/source/MANIFEST.md',
    'submissions/week-18/source/source-files.json',
    'docs/week-18-git-commands.ps1',
    'prompts/week-18.md',
    'PROJECT_STATUS.md'
)
git add -- $handoffPaths
if ($LASTEXITCODE -ne 0) { throw 'Staging failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Staged whitespace check failed.' }
git diff --cached --stat
git diff --cached
git commit -m "docs(week18): record source provenance and final handover"
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; inspect before continuing.' }

# Regenerate committed source and portfolio archives after the reviewed commits.
# This command only reads Git and writes ignored local artifacts.
$workspacePython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
& $workspacePython 'submissions/week-18/tests/package-final.py' --source-ref HEAD
if ($LASTEXITCODE -ne 0) { throw 'Committed archive validation failed.' }

# Inspect the commit history and confirm pending human actions remain honestly labeled.
git log -4 --oneline
git status --short
git show --stat HEAD

# Never recreate or move an existing milestone tag.
git rev-parse --verify refs/tags/v6.0.0 2>$null
if ($LASTEXITCODE -eq 0) { throw 'v6.0.0 already exists locally; do not move it.' }
git ls-remote --exit-code origin refs/tags/v6.0.0
if ($LASTEXITCODE -eq 0) { throw 'v6.0.0 already exists remotely; do not recreate it.' }
if ($LASTEXITCODE -ne 2) { throw 'Could not establish remote tag absence.' }
git tag -a v6.0.0 -m "Week 18: final integration verification and E3 defense preparation"
if ($LASTEXITCODE -ne 0) { throw 'Tag creation failed.' }
git push origin master
if ($LASTEXITCODE -ne 0) { throw 'Branch push failed; inspect without force-pushing.' }
git push origin v6.0.0
if ($LASTEXITCODE -ne 0) { throw 'Tag push failed; inspect without moving the tag.' }
git ls-remote origin refs/heads/master 'refs/tags/v6.0.0*'
