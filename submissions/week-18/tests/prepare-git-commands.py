"""Write reviewed user commands as text; never execute Git mutations."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[3];W=ROOT/'submissions/week-18'
def paths(folder):return sorted(p.relative_to(ROOT).as_posix()for p in(W/folder).rglob('*')if p.is_file()and'__pycache__'not in p.parts)
builders=['submissions/week-18/tests/'+x for x in ['build-portfolio.py','build-diagram.py','prepare-indexes.py']]
handoff=['submissions/week-18/tests/'+x for x in ['package-final.py','review-package.py','prepare-git-commands.py']]
tests=[p for p in paths('tests')if p not in builders+handoff]
logs=paths('logs')+['submissions/week-18/logs/artifact-validation.json']
groups=[('Polish final boundary labels','sourcePaths',['frontend/lib/main.dart','README.md','CHANGELOG.md'],'chore(week18): reconcile final prototype boundary and guidance'),
 ('Preserve final verification and evidence','verificationPaths',sorted(set(tests+logs+paths('screenshots'))),'test(week18): rehearse workflow automation and recovery'),
 ('Prepare E3 defense portfolio','portfolioPaths',sorted(set(paths('reports')+paths('diagrams')+builders+['submissions/week-18/'+x for x in ['EVIDENCE_INDEX.md','SUBMISSION_CHECKLIST.md','SUBMISSION_CONTENTS.md','SUBMISSION_READINESS.md']])),'docs(week18): prepare E3 demonstration and defense portfolio'),
 ('Record provenance and handover','handoffPaths',handoff+['submissions/week-18/source/MANIFEST.md','submissions/week-18/source/source-files.json','docs/week-18-git-commands.ps1','prompts/week-18.md','PROJECT_STATUS.md'],'docs(week18): record source provenance and final handover')]
text='''# REVIEWED COMMANDS FOR THE STUDENT — NOT EXECUTED BY THE AGENT.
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

'''
for title,var,files,message in groups:
 text+='# '+title+'\n$'+var+' = @(\n'+',\n'.join("    '"+p+"'"for p in files)+'\n)\n'
 text+='git add -- $'+var+'\nif ($LASTEXITCODE -ne 0) { throw \'Staging failed.\' }\n'
 text+='git diff --cached --check\nif ($LASTEXITCODE -ne 0) { throw \'Staged whitespace check failed.\' }\ngit diff --cached --stat\ngit diff --cached\n'
 text+='git commit -m "'+message+'"\nif ($LASTEXITCODE -ne 0) { throw \'Commit failed; inspect before continuing.\' }\n\n'
text+='''# Regenerate committed source and portfolio archives after the reviewed commits.
# This command only reads Git and writes ignored local artifacts.
$workspacePython = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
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
'''
text=text.replace('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe',Path(sys.executable).as_posix())
(ROOT/'docs/week-18-git-commands.ps1').write_text(text,encoding='utf-8')
print([(title,len(files))for title,_,files,_ in groups])
