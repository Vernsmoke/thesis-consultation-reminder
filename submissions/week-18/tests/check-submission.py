"""Independent final ZIP/readiness audit. Read-only Git; writes only ignored audit output."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone,timedelta
import hashlib,importlib.util,json,re,subprocess,zipfile

ROOT=Path(__file__).resolve().parents[3]
W=ROOT/'submissions/week-18'
OUT=ROOT/'artifacts/week-18'
def sha(data):return hashlib.sha256(data).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT).decode().strip()
checks={};findings=[];archives=[]
spec=importlib.util.spec_from_file_location('packaging_policy',W/'tests/package-final.py')
policy=importlib.util.module_from_spec(spec);spec.loader.exec_module(policy)
source=json.loads((W/'source/source-files.json').read_text())
gate=json.loads((W/'logs/artifact-validation.json').read_text())
checks['artifact_gate_passed']=gate['passed']
checks['student_approval_recorded']=json.loads((W/'tests/student-approval.json').read_text())['approved'] is True
baseline=json.loads((W/'tests/prior-portfolio-audit.json').read_text())
app_files=[x for x in baseline['records']if x['path'].startswith(('backend/','frontend/'))]
checks['application_matches_verified_run']=all(sha((ROOT/x['path']).read_bytes())==x['sha256']for x in app_files)
checks['source_manifest_matches_workspace']=all(sha((ROOT/x['path']).read_bytes())==x['sha256']for x in source['files'])
private=[]
env=(ROOT/'backend/.env').read_text()
for key in ['DEMO_PASSWORD','APP_KEY','DB_PASSWORD']:
 match=re.search(r'^'+key+r'=(.*)$',env,re.M)
 if match:
  value=match.group(1).strip().strip('\"\'')
  if len(value)>=8:private.append(value.encode())
ring=json.loads((ROOT/'backend/storage/app/private/secure-exchange-keyring.json').read_text())
private += [value.encode()for value in ring['keys'].values()]
teacher_names={'PFEBSIT_002_Weeks_13-18_Student_Module_Flutter_Web.docx','35_Project_Options_Weeks_13_18_Individual_Student_Project_Guide.docx'}
for stem in ['project29-source','project29-final-portfolio']:
 path=OUT/(stem+'-working-tree-draft.zip')
 local=[]
 with zipfile.ZipFile(path)as z:
  names=z.namelist()
  if z.testzip()is not None:local.append('CRC integrity failure')
  if len(names)!=len(set(names)):local.append('Duplicate member names')
  embedded=json.loads(z.read('SOURCE_MANIFEST.json'))
  if embedded['files']!=source['files']or embedded['base_commit']!=source['base_commit']:local.append('Embedded source manifest differs')
  for name in names:
   if name=='SOURCE_MANIFEST.json':continue
   parts=PurePosixPath(name)
   if parts.is_absolute()or'..'in parts.parts or'\\'in name or not policy.allowed(name)or parts.name in teacher_names:
    local.append('Unsafe or excluded member: '+name);continue
   data=z.read(name)
   current=ROOT/name
   if not current.is_file()or data!=current.read_bytes():local.append('Member differs from workspace: '+name)
   if any(secret in data for secret in private):local.append('Generated secret value found in: '+name)
   if re.search(rb'-----BEGIN (RSA |EC |)PRIVATE KEY-----',data):local.append('Private key found in: '+name)
  required={x['path']for x in source['files']}|{'SOURCE_MANIFEST.json'}
  if stem.endswith('source'):
   if set(names)!=required:local.append('Source archive member set differs from source manifest')
  else:
   required|={p.relative_to(ROOT).as_posix()for p in W.rglob('*')if p.is_file()and policy.allowed(p.relative_to(ROOT).as_posix())}
   if not required.issubset(names):local.append('Required final artifact missing from portfolio')
  archives.append({'file':path.name,'members':len(names),'bytes':path.stat().st_size,'sha256':sha(path.read_bytes()),'passed':not local})
  findings+=local
checks['archives_match_and_are_safe']=not findings
commands=(ROOT/'docs/week-18-git-commands.ps1').read_text()
listed=re.findall(r"^    '([^']+)'[,]?$",commands,re.M)
checks['explicit_commit_paths_exist']=all((ROOT/p).is_file()for p in listed)
checks['commit_paths_unique']=len(listed)==len(set(listed))
checks['no_broad_staging']=not re.search(r'(?m)^git add (\.|-A|--all)\s*$',commands)
head=git('rev-parse','HEAD')
tag=subprocess.run(['git','rev-parse','--verify','refs/tags/v6.0.0^{}'],cwd=ROOT,capture_output=True,text=True)
tag_commit=tag.stdout.strip()if tag.returncode==0 else None
checks['head_matches_documented_base']=head==source['base_commit']
technical_ready=all(checks.values())
result={'checked_at':datetime.now(timezone(timedelta(hours=8))).isoformat(),'preparation_documents_and_working_tree_package_ready':technical_ready,'versioned_final_release_ready':technical_ready and source.get('source_commit')==head and tag_commit==head,'checks':checks,'findings':findings,'archives':archives,'git':{'branch':git('branch','--show-current'),'head':head,'source_commit':source.get('source_commit'),'v6_commit':tag_commit,'mutations_performed':False},'required_release_action':'Student commits reviewed groups, regenerates archives from exact committed source with --source-ref HEAD, and creates/pushes v6.0.0 using reviewed commands. Current ZIPs remain working-tree drafts.','assessment_boundary':'Reflection approved by student. Real peer review, oral practice, examination/viva and institutional decisions are not claimed; apply instructor-specific requirements.'}
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'submission-readiness-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not technical_ready:raise SystemExit(1)
