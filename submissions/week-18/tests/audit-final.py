"""Read/hash prior portfolio and application files without altering old evidence."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,subprocess,zipfile,xml.etree.ElementTree as ET
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'submissions/week-18'
def sha(b):return hashlib.sha256(b).hexdigest()
tracked=subprocess.check_output(['git','ls-files','backend','frontend','docs','submissions/week-13','submissions/week-14','submissions/week-15','submissions/week-16','submissions/week-17'],cwd=ROOT,text=True).splitlines()
records=[];errors=[];summaries={};texts=0
for rel in tracked:
 p=ROOT/rel;b=p.read_bytes();record={'path':rel,'bytes':len(b),'sha256':sha(b)}
 if p.suffix in {'.docx'}:
  with zipfile.ZipFile(p) as z:
   record['archive_error']=z.testzip()
   text=' '.join(ET.fromstring(z.read('word/document.xml')).itertext())
   record['text_characters']=len(text)
 elif p.suffix=='.pdf':
  reader=PdfReader(p);record['pages']=len(reader.pages)
  text='\n'.join(page.extract_text() or '' for page in reader.pages)
  record['text_characters']=len(text)
 elif p.suffix.lower() in {'.md','.php','.dart','.json','.txt','.yaml','.yml','.xml','.ps1','.py','.mmd','.example','.lock'} or p.name=='.env.example':
  text=b.decode('utf-8-sig',errors='replace');texts+=1
  record['lines']=len(text.splitlines())
  if p.name in {'EVIDENCE_INDEX.md','SUBMISSION_CHECKLIST.md'}:
   summaries[rel]=[x for x in text.splitlines() if any(w in x.lower() for w in ['pending','blocked','limitation','[ ]','not production'])][:14]
 elif p.suffix=='.png':
  from PIL import Image
  with Image.open(p) as im: im.verify()
  record['image_verified']=True
 if record.get('archive_error'):errors.append(rel)
 records.append(record)
result={'audited_at':datetime.now(timezone(timedelta(hours=8))).isoformat(),'scope':'tracked application/shared documentation and immutable Week13-17 artifacts; structural and text extraction audit does not replace prior visual QA or human acceptance','head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'files':len(records),'text_files_read':texts,'errors':errors,'records':records,'prior_pending_summary':summaries}
(OUT/'tests/prior-portfolio-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['audited_at','head','files','text_files_read','errors','prior_pending_summary']},indent=2))
