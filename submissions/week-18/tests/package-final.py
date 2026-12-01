"""Allowlisted source/portfolio packaging. Read-only Git; archives stay ignored."""
from pathlib import Path,PurePosixPath
from datetime import datetime,timezone,timedelta
import argparse,hashlib,json,subprocess,zipfile
ROOT=Path(__file__).resolve().parents[3];W=ROOT/'submissions/week-18';OUT=ROOT/'artifacts/week-18'
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp():return datetime.now(timezone(timedelta(hours=8))).isoformat()
def allowed(p):
 parts=PurePosixPath(p).parts
 if any(x in {'.git','vendor','node_modules','.dart_tool','build','tmp','__pycache__'}for x in parts):return False
 if '/storage/' in p and not p.endswith('/.gitignore'):return False
 if p.endswith(('.zip','.log','.key','.pem','.crt','.sqlite','.db')) or PurePosixPath(p).name=='.env':return False
 return True
def source_path(p):return p.startswith(('backend/','frontend/','docs/','tools/')) or p in {'README.md','AGENTS.md','CHANGELOG.md','PROJECT_STATUS.md','.gitignore'}
def entries(ref=None):
 paths=git('ls-tree','-r','--name-only',ref).decode().splitlines() if ref else git('ls-files').decode().splitlines()
 if not ref:paths+=['docs/week-18-git-commands.ps1']
 selected=sorted({p for p in paths if source_path(p) and allowed(p) and (ref or (ROOT/p).is_file())})
 return {p:git('show',ref+':'+p) if ref else (ROOT/p).read_bytes()for p in selected}
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--manifest-only',action='store_true');parser.add_argument('--source-ref');args=parser.parse_args()
 ref=git('rev-parse',args.source_ref+'^{commit}').decode().strip()if args.source_ref else None
 head=git('rev-parse','HEAD').decode().strip();files=entries(ref)
 rows=[dict(path=p,bytes=len(b),sha256=sha(b))for p,b in files.items()]
 record={'created_at':stamp(),'status':'committed source snapshot' if ref else 'WORKING-TREE DRAFT; not v6.0.0','source_commit':ref,'base_commit':head,'source_digest':sha(json.dumps(rows,sort_keys=True).encode()),'files':rows,'excluded':'Git metadata, dependencies/builds/caches, private configuration/keyring/TLS, databases, secret logs, unrelated untracked files and teacher documents'}
 if args.manifest_only:
  (W/'source/source-files.json').write_text(json.dumps(record,indent=2)+'\n')
  (W/'source/MANIFEST.md').write_text(f'''# Week18 Source and Portfolio Manifest

Status: **WORKING-TREE DRAFT**, target milestone v6.0.0, not a tagged release. Base commit `{head}` on verified branch `master`. Remote origin/master was verified at that same SHA. Existing v5.0.0 remains immutable; v6.0.0 did not exist at remote verification.

The final application change is the descriptive banner in frontend/lib/main.dart. Shared README/changelog/status and Week18 evidence/preparation are additional working-tree changes. No schema or workflow feature was added. Exact paths, sizes and SHA256 values are in source-files.json; source digest `{record['source_digest']}`. The manifest identifies an uncommitted source state honestly rather than assigning it a future commit.

Archives are local ignored outputs under artifacts/week-18. Source includes lockfiles, migrations, controlled seeders, configuration example, OpenAPI, tests and setup/runbooks. The full portfolio combines this source with tracked historical Week13-17 artifacts and reviewed Week18 materials, preserving original dates/builds. Private .env, keyring/TLS keys, databases, installed dependencies, build/cache/tmp directories, Git metadata, teacher DOCX files and unrelated untracked files are excluded.

Repeat from the repository root with the bundled Python runtime: `submissions/week-18/tests/package-final.py --manifest-only`, validate the artifacts, then `submissions/week-18/tests/package-final.py`. The draft package requires a passed artifact-validation.json gate and a current source manifest.

After the student's reviewed commits, run `submissions/week-18/tests/package-final.py --source-ref HEAD`. This reads committed bytes through read-only Git and creates a new source/portfolio archive named for the full resolved commit. It does not stage/commit/tag/push or rewrite this tracked draft record. Its embedded SOURCE_MANIFEST.json records the exact committed SHA and all source hashes. Record the resulting archive name/hash alongside the submission. A documentation-only later commit can be identified separately; never relabel a later source tree as an earlier tag.

The package is E3 preparation and technical evidence, including the reflection/contribution statement approved by Laurence on 2026-12-02. Authorized peer review, actual oral practice/examination and institutional acknowledgments remain explicitly pending as listed in the checklist.
''')
  print(f'Manifest: {len(rows)} source files; digest {record["source_digest"]}');return
 gate=json.loads((W/'logs/artifact-validation.json').read_text())
 if not gate.get('passed'):raise SystemExit('Artifact validation gate has not passed.')
 if not ref:
  previous=json.loads((W/'source/source-files.json').read_text())
  if previous['files']!=rows:raise SystemExit('Source changed after manifest review; regenerate manifest and validate again.')
 OUT.mkdir(parents=True,exist_ok=True)
 label=ref[:12]if ref else 'working-tree-draft'
 def save(name,data):
  dest=OUT/(name+'-'+label+'.zip')
  with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED)as z:
   for p,b in sorted(data.items()):
    if not allowed(p):raise ValueError(p)
    z.writestr(p,b)
   z.writestr('SOURCE_MANIFEST.json',json.dumps(record,indent=2))
  with zipfile.ZipFile(dest)as z:
   if z.testzip():raise ValueError('Archive integrity failed')
  return dict(file=dest.name,bytes=dest.stat().st_size,sha256=sha(dest.read_bytes()),entries=len(data)+1)
 archives=[save('project29-source',files)]
 portfolio=dict(files)
 historical=git('ls-tree','-r','--name-only',ref,'--','submissions','prompts').decode().splitlines()if ref else git('ls-files','submissions','prompts').decode().splitlines()
 if not ref:
  historical += [p.relative_to(ROOT).as_posix()for p in W.rglob('*')if p.is_file()]
  historical += ['prompts/week-18.md']
 for p in sorted(set(historical)):
  if allowed(p) and (ref or (ROOT/p).is_file()):portfolio[p]=git('show',ref+':'+p)if ref else(ROOT/p).read_bytes()
 archives.append(save('project29-final-portfolio',portfolio))
 final={'created_at':stamp(),'status':record['status'],'source_commit':ref,'base_commit':head,'source_digest':record['source_digest'],'archives':archives,'human_actions_pending':'Authorized peer session, real oral practice/examination, institutional/instructor decisions and student-owned Git/release actions'}
 (OUT/('package-manifest-'+label+'.json')).write_text(json.dumps(final,indent=2)+'\n')
 (OUT/('CONTENTS-'+label+'.txt')).write_text('Project29 final preparation package\n'+json.dumps(final,indent=2)+'\nSource excludes private configuration/dependencies. Portfolio includes historical evidence with its original provenance.\n')
 print(json.dumps(final,indent=2))
if __name__=='__main__':main()
