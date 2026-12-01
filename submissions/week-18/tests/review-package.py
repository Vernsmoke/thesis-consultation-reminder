from pathlib import Path
from datetime import datetime,timezone,timedelta
import json,hashlib,zipfile,xml.etree.ElementTree as ET,re,ast
from pypdf import PdfReader
from PIL import Image
ROOT=Path(__file__).resolve().parents[3];W=ROOT/'submissions/week-18'
checks={};details={}
expected={'E3-final-integration-review':3,'demonstration-recovery-handover':3,'defense-viva-preparation':2,'activity-1-peer-review-preparation':2,'activity-2-timed-defense-preparation':2,'reflection-contribution-preparation':1}
for name,pages in expected.items():
 with zipfile.ZipFile(W/'reports'/(name+'.docx'))as z:
  checks[name+'_docx']=z.testzip()is None
  text=' '.join(ET.fromstring(z.read('word/document.xml')).itertext())
  checks[name+'_human_boundary']=('approved' in text.lower() and 'ai assisted' in text.lower()) if name=='reflection-contribution-preparation' else any(x in text.lower()for x in ['prepared','preparation','pending'])
 reader=PdfReader(W/'reports'/(name+'.pdf'));checks[name+'_pdf']=len(reader.pages)==pages
 details[name+'_pages']=len(reader.pages)
qa=json.loads((W/'logs/visual-review.json').read_text())
checks['visual_review_record']=qa['pages_inspected']==13 and all(hashlib.sha256((W/item['path']).read_bytes()).hexdigest()==item['sha256']for item in qa['artifacts'])
details['visual_review']='All 13 final document pages and annotated diagram inspected. Table widths, fonts, pagination, no clipped/overlapping text or missing glyphs. Initial overflowing versions were corrected. Installed LibreOffice use expressly authorized by user.'
api=json.loads((W/'tests/final-api-results.json').read_text());checks['api']=api['passed']==api['total']==20
for name in ['automation','recovery']:
 checks[name]=json.loads((W/f'tests/{name}-results.json').read_text())['passed']
tls=json.loads((W/'tests/tls-results.json').read_text());checks['tls']=tls['missing_trust_anchor_rejected']
root=ET.parse(W/'tests/phpunit-results.xml').getroot()
suites=root.find('testsuite')
checks['backend']=suites is not None and suites.attrib.get('tests')=='27' and suites.attrib.get('failures')=='0' and suites.attrib.get('errors')=='0'
checks['flutter']='All tests passed!'in(W/'logs/flutter-tests.txt').read_text(encoding='utf-8-sig')
checks['analysis']='No issues found!'in(W/'logs/flutter-analysis.txt').read_text(encoding='utf-8-sig')
checks['build']='Built build'in(W/'logs/flutter-build.txt').read_text(encoding='utf-8-sig')
checks['secret_scan']=json.loads((W/'logs/secret-scan.json').read_text(encoding='utf-8-sig'))['passed']
inventory=json.loads((W/'tests/prior-portfolio-audit.json').read_text());changed=[]
for item in inventory['records']:
 if item['path'].startswith(tuple('submissions/week-'+str(i)+'/'for i in range(13,18))):
  if hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()!=item['sha256']:changed.append(item['path'])
checks['earlier_evidence_unchanged']=not changed;details['earlier_changed']=changed
meta=json.loads((W/'screenshots/SCREENSHOT_METADATA.json').read_text());checks['screenshot_register']=len(meta)==19
for item in meta:
 with Image.open(W/item['path'])as im:im.verify()
checks['screenshots_decode']=True
for p in (W/'tests').glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
checks['python_syntax']=True
private=[]
env=(ROOT/'backend/.env').read_text()
for key in ['DEMO_PASSWORD','APP_KEY','DB_PASSWORD']:
 match=re.search(r'^'+key+r'=(.*)$',env,re.M)
 if match:
  value=match.group(1).strip().strip('\"\'')
  if len(value)>=8:private.append(value)
ring=json.loads((ROOT/'backend/storage/app/private/secure-exchange-keyring.json').read_text());private+=list(ring['keys'].values())
findings=[]
for p in W.rglob('*'):
 if not p.is_file()or'tmp'in p.relative_to(W).parts or'__pycache__'in p.parts:continue
 if p.suffix=='.docx':
  with zipfile.ZipFile(p)as z:text=' '.join(ET.fromstring(z.read('word/document.xml')).itertext())
 elif p.suffix=='.pdf':text=' '.join(page.extract_text()or''for page in PdfReader(p).pages)
 elif p.suffix in {'.md','.json','.txt','.py','.php','.mjs','.ps1','.mmd','.svg','.xml'}:text=p.read_text(encoding='utf-8-sig',errors='replace')
 else:continue
 if any(value in text for value in private):findings.append(p.relative_to(W).as_posix())
checks['final_artifact_secret_values']=not findings;details['sensitive_matches']=findings
source=json.loads((W/'source/source-files.json').read_text())
checks['source_hashes_current']=all(hashlib.sha256((ROOT/item['path']).read_bytes()).hexdigest()==item['sha256']for item in source['files'])
approval=json.loads((W/'tests/student-approval.json').read_text())
checks['student_reflection_approval']=approval['approved'] is True and approval['approval_date']=='2026-12-02'
result={'verified_at':datetime.now(timezone(timedelta(hours=8))).isoformat(),'checks':checks,'details':details,'passed':all(checks.values()),'limits':'Structural/content checks plus separately observed visual review; reflection/contribution approved; human examination and authorized peer review remain pending.'}
(W/'logs/artifact-validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if not result['passed']:raise SystemExit(1)
