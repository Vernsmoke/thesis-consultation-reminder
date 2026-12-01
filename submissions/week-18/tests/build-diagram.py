from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import html,subprocess,sys
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'submissions/week-18/diagrams'
OUT.mkdir(parents=True,exist_ok=True)
nodes=[
 (35,100,240,105,'1. Flutter Web public client',['Forms, labels and responsive states','Session token in memory; no service key','Untrusted input; server validates']),
 (350,100,240,105,'2. Controlled transport',['Browser rehearsal: loopback HTTP','Separate API verification: local HTTPS','Gateway-to-API hop: loopback HTTP']),
 (665,100,285,105,'3. Laravel trusted API',['Stored roles and assignment checks','Validation, idempotency and safe errors','GCM envelope checks; backend-only keys']),
 (665,320,285,105,'4. XAMPP MariaDB',['Consultations, actions, hashed sessions','Unique event/request/message keys','Outbox, receipts and safe audit trail']),
 (350,320,240,105,'5. Scheduled automation',['Operator-owned minute tick; batch 50','Three total attempts with backoff','Transactional simulated receipt']),
 (35,320,240,105,'6. Human exception handling',['Coordinator reviews retained failures','Record real decision; no auto resend','Institutional acceptance remains external']),
]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="610" viewBox="0 0 1000 610">','<rect width="1000" height="610" fill="white"/>']
pdf=canvas.Canvas(str(OUT/'annotated-architecture.pdf'),pagesize=(1000,610))
def text(x,y,value,size=12,bold=False):
 pdf.setFillColor(HexColor('#172c39'));pdf.setFont('Helvetica-Bold' if bold else 'Helvetica',size);pdf.drawString(x,610-y,value)
 svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="#172c39" font-weight="{"bold" if bold else "normal"}">{html.escape(value)}</text>')
text(35,38,'Project 29: annotated architecture and defense boundaries',22,True)
text(35,63,'Week 18 working tree based on a63da6e; fictional data; controlled educational demonstration',12)
pdf.setStrokeColor(HexColor('#6c8991'));pdf.setDash(5,4);pdf.roundRect(325,610-452,650,370,10,stroke=1,fill=0);pdf.setDash()
svg.append('<rect x="325" y="82" width="650" height="370" rx="10" fill="none" stroke="#6c8991" stroke-dasharray="5 4"/>')
for x,y,w,h,title,lines in nodes:
 pdf.setFillColor(HexColor('#eef4f3'));pdf.setStrokeColor(HexColor('#6c8991'));pdf.roundRect(x,610-y-h,w,h,8,stroke=1,fill=1)
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#eef4f3" stroke="#6c8991"/>')
 text(x+12,y+23,title,13,True)
 for i,line in enumerate(lines):text(x+12,y+47+i*18,line,11)
def arrow(x1,y1,x2,y2,label,lx,ly):
 pdf.setStrokeColor(HexColor('#294b59'));pdf.setLineWidth(1.5);pdf.line(x1,610-y1,x2,610-y2)
 import math
 angle=math.atan2(y2-y1,x2-x1)
 for a in [angle+2.65,angle-2.65]:
  pdf.line(x2,610-y2,x2+9*math.cos(a),610-(y2+9*math.sin(a)))
 svg.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#294b59" stroke-width="1.5"/>')
 text(lx,ly,label,10)
arrow(275,151,350,151,'API calls',284,140)
arrow(590,151,665,151,'Identity',601,140)
arrow(805,205,805,320,'Validated writes and reads',818,263)
arrow(665,365,590,365,'Due work',598,352)
arrow(350,365,275,365,'Exceptions',285,352)
arrow(665,190,590,190,'Safe result',595,228)
arrow(590,410,665,410,'Receipt / audit',595,442)
text(35,484,'Trust and failure notes',14,True)
for i,line in enumerate([
 'A. Private .env, keyring and TLS keys stay on the server and outside archives; allowlisted logs exclude request bodies.',
 'B. /up = process liveness; /ready = database health. An isolated DB failure gives safe 503; preserve work and recover.',
 'C. Real email/SMS, maintained staging, encrypted restore and institutional identity/acceptance remain unverified.',
 'D. Transactional receipt guarantees apply to the simulated database transport; an external provider needs reconciliation.'
]):text(35,510+i*21,line,11)
pdf.save();svg.append('</svg>');(OUT/'annotated-architecture.svg').write_text('\n'.join(svg))
poppler=Path(sys.executable).parents[1]/'native/poppler/Library/bin/pdftoppm.exe'
subprocess.run([str(poppler),'-png','-singlefile','-r','108',str(OUT/'annotated-architecture.pdf'),str(OUT/'annotated-architecture')],check=True)
(OUT/'annotated-architecture.mmd').write_text('''flowchart LR
  F["Flutter public client: validation and UI states"] -->|"untrusted input / session"| G["Loopback development or controlled HTTPS gateway"]
  subgraph Server["Trusted local server boundary; operator owns services"]
    G -->|"loopback HTTP"| A["Laravel: role, assignment, validation, idempotency"]
    K["Ignored env / keyring; backend only"] --> A
    A --> D[("MariaDB: workflow, unique keys, outbox, receipts")]
    D --> W["Minute tick: batch 50; three total attempts"]
    W -->|"simulated delivery transaction"| D
    A --> L["Allowlisted correlation audit; no secrets"]
    W --> L
  end
  W -->|"permanent or exhausted"| H["Coordinator manual decision; no auto resend"]
  A -->|"safe error, 401/403/409/422"| F
  D -.-> R["Failure fixture: up 200 / ready 503; restore then ready 200"]
  H -.-> N["Institutional acceptance and real transport remain external"]
''')
print('Exported editable Mermaid/SVG and readable PNG/PDF architecture.')
