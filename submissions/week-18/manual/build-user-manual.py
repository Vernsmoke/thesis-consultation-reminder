"""Create the illustrated user manual from existing source and real screenshots."""
from pathlib import Path
import json, hashlib, subprocess
from datetime import datetime, timezone, timedelta
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
W = ROOT / 'submissions/week-18'
META = {x['id']: x for x in json.loads((W/'screenshots/SCREENSHOT_METADATA.json').read_text())}
doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(.67)
section.bottom_margin = Inches(.65)
section.left_margin = section.right_margin = Inches(.72)
section.header_distance = section.footer_distance = Inches(.28)
for name in ['Normal', 'Body Text', 'List Number', 'List Bullet']:
    s = doc.styles[name]
    s.font.name = 'Calibri'
    s.font.size = Pt(11)
    s.paragraph_format.space_after = Pt(6)
    s.paragraph_format.line_spacing = 1.06
for name, size in [('Title', 28), ('Heading 1', 20), ('Heading 2', 13)]:
    s = doc.styles[name]
    s.font.name = 'Calibri'
    s.font.size = Pt(size)
    s.font.color.rgb = RGBColor.from_string('000000' if name == 'Title' else '24574C')
    s.paragraph_format.space_after = Pt(10)
doc.styles['Caption'].font.size = Pt(9)
doc.styles['Caption'].font.color.rgb = RGBColor.from_string('42544E')
# The bundled Word default carries a blue title border; remove inherited rules.
for style in doc.styles:
    for border in list(style.element.iter(qn('w:pBdr'))):
        border.getparent().remove(border)
doc.core_properties.title = 'Thesis Consultation Reminder System User Manual'
doc.core_properties.author = 'Laurence Matthew B Manuel'
doc.core_properties.subject = 'Illustrated guide for students advisers panel members and coordinators'
doc.core_properties.keywords = 'Project 29, v6.0.0, user manual'
header = section.header.paragraphs[0]
header.text = 'THESIS CONSULTATION REMINDER SYSTEM  |  USER MANUAL'
header.style = doc.styles['Caption']
foot = section.footer.paragraphs[0]
foot.alignment = WD_ALIGN_PARAGRAPH.RIGHT
foot.add_run('Version 1.0  |  Page ')
f = OxmlElement('w:fldSimple'); f.set(qn('w:instr'), 'PAGE'); foot._p.append(f)
for r in foot.runs: r.font.size = Pt(9)
outline = []; figures = []

def p(text, style=None):
    return doc.add_paragraph(text, style)

def page(title):
    heading = doc.add_heading(title, 1)
    heading.paragraph_format.page_break_before = True
    outline.append(title)

def steps(lines):
    # Explicit numbers restart reliably for every task in Word and LibreOffice.
    for i, text in enumerate(lines, 1):
        q = p(f'{i}. {text}')
        q.paragraph_format.left_indent = Inches(.18)
        q.paragraph_format.first_line_indent = Inches(-.18)

def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.autofit = False
    if widths:
        for col, width in zip(t.columns, widths): col.width = Inches(width)
    for c, text in zip(t.rows[0].cells, headers):
        c.text = text
        sh = OxmlElement('w:shd'); sh.set(qn('w:fill'), 'E2EEE9'); c._tc.get_or_add_tcPr().append(sh)
        for r in c.paragraphs[0].runs: r.bold = True
    repeat = OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(repeat)
    for row in rows:
        cells = t.add_row().cells
        for c, text in zip(cells, row): c.text = text
    for row in t.rows:
        tr = OxmlElement('w:cantSplit'); row._tr.get_or_add_trPr().append(tr)
        for i, c in enumerate(row.cells):
            if widths: c.width = Inches(widths[i])
            for q in c.paragraphs:
                q.paragraph_format.space_after = Pt(5)
                for r in q.runs: r.font.size = Pt(10)
    p('')
    return t

def image(eid, description, max_height=4.65):
    m = META[eid]; path = W/m['path']
    with Image.open(path) as im: iw, ih = im.size
    width = min(6.78, max_height*iw/ih)
    q = p(''); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
    q.paragraph_format.space_after = Pt(3)
    shape = q.add_run().add_picture(str(path), width=Inches(width))
    shape._inline.docPr.set('descr', description)
    n = len(figures)+1
    p(f'Figure {n}. {description} ({eid}).', 'Caption')
    figures.append(dict(figure=n, **m, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))

doc.add_heading('Thesis Consultation Reminder System', 0)
p('User Manual', 'Subtitle')
p('Illustrated instructions for students, advisers, panel members and coordinators.')
p('Laurence Matthew B Manuel  |  BSIT 3A\nIndividual Project 29\nManual version 1.0  |  2 December 2026  |  Asia/Manila')
doc.add_heading('About this manual', 2)
p('Use this guide to request and confirm consultations, record action items, follow up on tasks and review reminders. Instructions match the Flutter Web application released as v6.0.0. Use the section for your assigned role; the system controls which records and buttons you can access.')
p('This is a controlled educational system using fictional data. Notifications appear as simulated updates inside the application. They do not send email, SMS or push notifications. The local operator must keep the application, database and scheduled worker running.')
doc.add_heading('Find your task', 2)
table(['Section', 'Page'], [
('Roles and workspace','2'), ('Sign in and sign out','3'), ('Request a consultation and enter time','4'),
('Read consultation status','5'), ('Confirm or close a meeting','6'), ('Add an action item','7'),
('Complete follow up','8'), ('Review as a panel member','9'), ('Handle coordinator alerts','10'),
('Read reminders and progress updates','11'), ('Exchange a protected consultation record','12'),
('Use a narrow or tablet screen','13'), ('Troubleshoot common problems','14'),
('Get help and use the daily checklist','15'), ('Screenshot and version reference','16')], [5.8,.6])

page('Roles and workspace')
p('The account supplied by the local operator determines your role. There is no role switch, public registration or account-management screen in this version. Ask the coordinator or operator to correct an account or assignment.')
table(['Role', 'Visible consultations', 'Allowed tasks'], [
('Student','Own requests','Request a consultation; read meeting details and simulated updates; complete own action items.'),
('Adviser','Assigned consultations','Confirm, complete or cancel meetings; add action items; receive protected records addressed to that adviser.'),
('Panel member','Consultations assigned to that panel member','Read agenda, schedule, meeting status and action items. The panel view is read only.'),
('Coordinator','All consultations','Supervise meeting status and action items; complete follow up; prepare protected records; review automation and record human handling.')], [1,1.8,4])
doc.add_heading('Recognize the workspace', 2)
p('The top bar shows Thesis Consultations and the Sign out icon. Below the introduction, your name and role identify the active account. Refresh reloads your visible consultations and updates. Students also have Request consultation.')
p('Each consultation card has a reference number, meeting status, Manila schedule, agenda, and Action items & follow-up. Buttons appear according to your role and the current meeting status. Scroll down for additional cards, simulated updates, and coordinator controls.')
doc.add_heading('Before you begin', 2)
steps(['Obtain the application web address and your assigned email and password from the local operator. The address depends on the running environment; an API address is not the application page.',
       'Open that address in a browser. Ask the operator to resolve an unavailable page or certificate warning before signing in.',
       'Use controlled data and check the intended adviser and panel assignment. Keep passwords and private configuration out of screenshots.'])
p('This guide covers everyday browser use. Server installation, database setup, backup and certificate maintenance belong to the local operator; see the repository README and docs/week-17-handover.md.')

page('Sign in and sign out')
steps(['Enter your assigned account in Email and your password in Password. Select Sign in, or press Enter while in the password field.',
       'Wait for loading to finish. Confirm that your displayed name and role are correct before using a consultation.',
       'If the fields are empty or the email format is invalid, correct the message beneath the field. Invalid credentials are rejected; ask the operator if the assigned details do not work.',
       'To leave, select the exit-shaped Sign out icon at the top right and wait for the Sign in form. Do this before sharing the computer.'])
image('W18-APP-01', 'Sign in form with required field validation')
p('Sessions expire after two hours. The browser keeps its access token only in memory, so reloading the browser page requires signing in again. Refresh inside the workspace reloads records without signing out. If sign-out fails because the service is unavailable, close the tab and tell the operator; server-side session revocation may not have completed.')

page('Request a consultation and enter time')
steps(['Sign in as a student and select Request consultation.',
       'Enter an Agenda of 5 to 1000 characters. Describe the specific topics you want to discuss.',
       'Enter a future Proposed time (UTC) using YYYY-MM-DDTHH:MM. Subtract eight hours from Manila time, including any date change. For example, 10 December 2026 at 2:30 PM Manila becomes 2026-12-10T06:30.',
       'Choose an Adviser. Optionally choose a Panel member. If no adviser is available, contact the coordinator.',
       'Select Save once and wait. Close leaves the form without saving. Successful saving closes the form and reloads the consultation list.'])
image('W18-APP-03', 'Request form showing agenda validation and UTC time entry')
p('Dates shown in screenshots are historical examples. Always choose a future date. The consultation card displays the saved time in Manila time; check it after saving. There is no time picker or automatic Manila-to-UTC entry conversion.')

page('Read consultation status')
table(['Status', 'Meaning and next action'], [
('requested','The student saved a request. Wait for the assigned adviser or coordinator to confirm.'),
('confirmed','The schedule is confirmed. Prepare the agenda and attend the consultation.'),
('completed','The meeting has been recorded as completed. Review any remaining action items.'),
('missed','The worker found a confirmed meeting at least 30 minutes past its time without completion or cancellation. Ask the adviser to reconcile the record.'),
('cancelled','The meeting is closed as cancelled. Ask the adviser about next steps; a new time requires a new student request.')], [1.1,5.6])
image('W18-APP-04', 'A saved student consultation awaiting confirmation', max_height=4.4)
p('Note the consultation number when asking for help. The list shows the latest records first. Select Refresh to see another role\'s changes. A meeting being completed does not automatically mark its action items done.')
p('Students cannot edit the agenda, change the requested time, cancel a meeting or delete records through this version. Ask the adviser or coordinator to handle a correction. If more than 100 consultations are visible, the interface warns that more records exist; ask the operator to retrieve older records through the documented API.')

page('Confirm or close a meeting')
p('For the assigned adviser or a coordinator. Review the consultation number, agenda and Manila schedule before changing the status.')
steps(['Find a requested consultation and select Confirm schedule. The proposed time must still be in the future. Confirmed status appears after the request succeeds.',
       'After the meeting has actually occurred, select Mark completed on a confirmed or missed consultation. Record real meeting facts; a missed label can be reconciled after checking what happened.',
       'If the meeting will not proceed, select Cancel consultation on a requested, confirmed or missed card. The button sends the change immediately; there is no extra confirmation dialog.',
       'Check the resulting status and success notice. Completed and cancelled meetings have no reopen control. Contact the coordinator about a mistaken change.'])
image('W18-APP-05', 'Assigned adviser view after confirming the schedule')
p('The supported meeting path is requested to confirmed to completed. Requested, confirmed and missed meetings can be cancelled. A missed meeting can be completed after reconciliation. The application does not offer rescheduling or automatic conflict detection.')

page('Add an action item')
p('For the assigned adviser or a coordinator. A consultation must be confirmed, completed or missed before an action item can be added.')
steps(['On the correct consultation card, select Add action item.',
       'Enter an Action description of 5 to 500 characters. State the follow-up work clearly.',
       'Enter a future Due time (UTC) in YYYY-MM-DDTHH:MM format. Subtract eight hours from the intended Manila deadline.',
       'Select Save. When the form closes, find the description, Manila due time and open status under Action items & follow-up.',
       'Ask the student to review the task. Multiple tasks can be added separately. Check the list before repeating a save after an uncertain response.'])
image('W18-APP-06', 'An adviser action item saved with open status')
p('The student owner or coordinator completes the task. Advisers create the action items but do not have the completion button. This version has no task edit, delete, reopen, attachment upload or written completion-note form.')

page('Complete follow up')
steps(['Sign in as the student who owns the consultation and locate Action items & follow-up.',
       'Read the description and Manila deadline. Carry out the work outside the system.',
       'When the work is finished, select Complete action item beside the open task. This sends the update immediately.',
       'Confirm that the task now says done and the notice says Follow-up saved. Select Refresh if you need the latest record.',
       'If you selected completion by mistake, tell the adviser or coordinator. There is no reopen button in the current interface.'])
image('W18-APP-07', 'Student follow up saved and action status changed to done')
p('Coordinators can also complete an action item when handling a verified follow-up decision. A student cannot complete a task belonging to another student. Completing a task does not change the meeting status or upload a thesis document.')

page('Review as a panel member')
steps(['Sign in using the assigned panel account and confirm that the displayed role is panel.',
       'Review the consultations assigned to you. Read their Manila schedule, agenda and meeting status.',
       'Review Action items & follow-up to see descriptions, deadlines and open or done status.',
       'Select Refresh to retrieve new adviser or student changes. Report a missing or incorrect assignment to the coordinator.',
       'Sign out after reviewing the records.'])
image('W18-APP-10', 'Panel member view with consultation details and no editing controls')
p('The panel view is read only. It does not offer request creation, confirmation, task completion, grading, feedback entry or thesis-file access. An empty list means there are no visible assigned consultations; it does not authorize access to another account.')

page('Handle coordinator alerts')
steps(['Sign in as coordinator. Review all consultation cards and scroll to Automation & human handling.',
       'Read Pending, Delivered, Manual review and Attempts. Pending includes waiting retries; Delivered counts simulated receipts, and Attempts counts delivery attempts.',
       'For manual_review, note the event number, kind, failure code and Reference. Check the associated consultation and ask the operator to inspect protected audit records.',
       'After a real handling decision is made, select Record human handling. Enter a Handling decision of 10 to 500 characters and select Save.',
       'Refresh and confirm resolved status and the saved Handling text. Resolution closes the alert; it does not resend a notification or prove receipt.'])
image('W18-APP-12', 'Coordinator manual review queue with a human handling control')
p('Do not reset attempt counters or delete failed events. Ask the operator to investigate pending work older than five minutes. The page lists the latest 100 automation events; overall metrics can exceed the displayed list.')

page('Read reminders and progress updates')
p('Sign in as the student and scroll to Simulated updates. Select Refresh to see newly delivered records. The list contains the latest 50 receipts for your account; no separate notification inbox or read/unread control is provided.')
table(['Update kind', 'When the running worker creates it'], [
('consultation_reminder','A confirmed future meeting is within 24 hours.'),
('missed_session','A confirmed meeting reaches its scheduled time plus 30 minutes without completion or cancellation.'),
('action_deadline','An action item is still open when its due time is reached.'),
('progress_summary','Once per current day per student at or after 17:00 Manila, with completed meetings, missed meetings and open actions.')], [1.5,5.2])
image('W18-APP-13', 'Student simulated updates with progress and deadline information', max_height=4.25)
p('Match Reference # to the relevant consultation or action item. A simulated delivery is a saved local receipt, not email or SMS. The scheduled worker must be running. It suppresses duplicate events and stale work; prior-day summaries are not backfilled after an outage.')
p('Temporary delivery failures can retry up to three total attempts with increasing delays. Permanent or exhausted failures go to manual_review. Contact the coordinator if expected updates do not appear; do not repeatedly create the same request.')

page('Exchange a protected consultation record')
p('This optional workflow transfers a minimized consultation summary from the coordinator to its assigned adviser. The normal consultation list remains available. Only the backend handles the encryption key; never request, copy or share that key.')
doc.add_heading('Coordinator prepares the record', 2)
steps(['Find the intended consultation and select Prepare secure envelope.',
       'Wait for Short-lived authenticated envelope prepared and locate Encrypted adviser envelope below the consultation list.',
       'Select and copy the complete JSON envelope exactly as displayed, including its braces and all fields. Do not edit it.',
       'Transfer it promptly to the assigned adviser through the approved controlled handoff. The application provides no send-to-adviser button or delivery channel. Keep it out of public messages and screenshots.'])
doc.add_heading('Assigned adviser verifies the record', 2)
steps(['Sign in as the assigned adviser and scroll below the consultation cards to Receive protected consultation record.',
       'Paste the complete coordinator-provided text into Encrypted envelope JSON.',
       'Select Verify and receive. On success, read Accepted consultation, the agenda, status, Manila time and open action count.',
       'If reception fails, use the guidance below. Do not edit metadata or ciphertext to bypass a rejection.'])
table(['Problem', 'Correct response'], [
('Invalid JSON or altered envelope','Copy the complete original again or ask the coordinator for a fresh envelope.'),
('Expired envelope','Ask for a new envelope. Default validity is five minutes; deployment configuration can change it.'),
('Wrong adviser or assignment','Use the intended assigned account; ask the coordinator to check the assignment.'),
('Already accepted','A second acceptance is rejected. Review the normal consultation record; do not treat this as a new transfer.'),
('Service or key unavailable','Give the visible reference to the operator. Do not share keys or change security configuration.')], [1.8,4.9])
p('The encrypted envelope includes only the consultation summary and open-action count. It is not a thesis document, a signature, or proof that a third-party communication channel is secure. The coordinator control is visible in Figure 8 on page 10.')

page('Use a narrow or tablet screen')
steps(['Open the same application web address in a supported browser at the required screen size. The assessed application runs in the browser; no Android package is required.',
       'Scroll vertically to reach lower consultation cards, action buttons, updates or coordinator controls. Buttons may wrap onto another line.',
       'Use browser zoom if needed. In forms, scroll within the dialog to reach all fields, then Save or Close.',
       'With a keyboard, use Tab and Shift+Tab to move between controls. Enter submits the password field; use normal keyboard activation on focused buttons.'])
image('W18-APP-09', 'The student workspace on a narrow 390 pixel display', max_height=5.1)
p('The same permissions and time-entry rules apply at every width. If an essential control is obscured, maximize the window or use a wider screen and report the problem. Tested widths include desktop, tablet 768 and narrow 390 pixels; broader browser and assistive-technology certification is not claimed.')

page('Troubleshoot common problems')
table(['What you see', 'What to do'], [
('Email or password field error','Correct the highlighted field. Ask the operator for assigned credentials if sign-in details are rejected.'),
('Future time or character-limit error','Use UTC YYYY-MM-DDTHH:MM and a valid future date. Agenda needs 5 to 1000 characters; action text needs 5 to 500.'),
('Sign-in form returns during a task','The session may have expired. Sign in again and check current records before repeating an update.'),
('Access denied or outside assignment','Confirm your active role and assignment with the coordinator. Do not borrow another user\'s credentials.'),
('No consultations or no adviser','An empty list can be valid for your account. Ask the coordinator to check assignments or the adviser directory.'),
('Conflict or invalid transition','Select Refresh and inspect the latest status. Past schedules cannot be confirmed; closed meetings cannot be reopened.'),
('Cannot reach the service','Check that the application address is correct and tell the operator. Backend or local network access may be unavailable.'),
('Service timed out while saving','The write may have saved. Keep the request dialog open and retry the same form if instructed; it retains the request key. For other actions, inspect current status before retrying.'),
('Unexpected response or server error','Record the visible Reference, time, role and consultation number. Ask the operator to check the service; do not expose configuration or database details.'),
('No expected reminder','Select Refresh; verify the confirmed schedule or open due task. Ask the coordinator to check the worker, pending age and manual-review queue.')], [1.9,4.8])
image('W18-APP-14', 'Safe feedback when the API cannot be reached', max_height=2.65)
p('Avoid opening a second request form after an uncertain save: a new form uses a new request key and could create another consultation. For an action item or status change, do not assume that a timeout means failure. Ask the coordinator to reconcile the record when the result remains unclear.')

page('Get help and use the daily checklist')
doc.add_heading('Report a problem safely', 2)
p('Contact the coordinator for account roles, assignments, meeting corrections and failed-notification handling. Contact the local operator for an unavailable page, service error, database, worker or certificate problem. Use the contact route supplied for your class or deployment; the application has no built-in help desk.')
table(['Include in a help request', 'Keep private'], [
('Your role and the task you were attempting','Passwords and session tokens'),
('Consultation or action number and the visible status','Private configuration, encryption keys and full envelopes'),
('Time in Manila and the exact displayed message','Real student details and unrelated browser content'),
('Visible Reference or event reference, if present','Raw database dumps and unfiltered server logs')], [3.35,3.35])
doc.add_heading('Before ending your session', 2)
steps(['Verify the saved meeting status and any open or done action items. A green notice should be followed by checking the actual record.',
       'Check the Manila schedule against the intended appointment. Confirm that any deadline was entered in UTC correctly.',
       'Review simulated updates. Coordinators also inspect pending and manual-review counts and retain handling decisions.',
       'Record only factual decisions. Do not mark a meeting or task complete merely to remove a reminder.',
       'Select Sign out and confirm the sign-in form before leaving a shared computer.'])
doc.add_heading('Terms used in this manual', 2)
table(['Term', 'Meaning'], [('Agenda','Topics the student wants to discuss.'), ('Action item','A follow-up task with a deadline and open or done status.'), ('UTC','The time-entry standard, eight hours behind Manila.'), ('Reference','A correlation identifier that helps an operator locate a request or event.'), ('Envelope','A short-lived encrypted consultation summary for one assigned adviser.'), ('Manual review','A retained automation failure that needs a coordinator decision.')], [1.2,5.5])
p('The current system has no thesis-file storage, grading, plagiarism checking, live video, public registration, password reset, search or export button. Meeting attendance and actual follow-up work happen outside the application.')

page('Screenshot and version reference')
p('Manual version 1.0 was prepared on 2 December 2026 for application milestone v6.0.0. The tag identifies source commit 69aed39de7f73468269780583a2ef9ee5edd7e54; subsequent commit 7ba5113 records publication. All illustrations are actual, unaltered application captures from 1 December 2026, Asia/Manila, using fictional accounts and records. They are historical examples, not live data.')
p('Screens were captured during final verification before the same application changes were committed. Consultation numbers, dates, counters and messages will vary. Screen text and control behavior were cross-checked against frontend/lib/main.dart, frontend/lib/api.dart, backend/app/Http/Controllers/ConsultationController.php and the backend automation and secure-exchange configuration.')
table(['Figure', 'Original evidence', 'Captured Manila time'], [(str(x['figure']),x['id'],x['saved_at_manila'][0:19].replace('T',' ')) for x in figures], [.7,2,4])
p('The companion screenshot-register.json records each original file path, capture metadata and SHA256 hash. Images are embedded in the Word document, so they remain available when the manual is opened offline. Their source captures remain in submissions/week-18/screenshots/app.')
doc.add_heading('Operator references', 2)
p('Repository README.md covers installation and starting the local application. docs/automation.md covers reminder rules, retries and recovery. docs/week-17-handover.md covers maintenance responsibilities. docs/openapi.yaml describes the API. These are operator references; everyday users should follow the browser procedures in this manual.')
p('The system and this manual were developed with acknowledged AI assistance. The guide documents existing behavior; it does not claim examination results, production approval, or real email or SMS delivery.')

path = OUT/'Thesis-Consultation-Reminder-System-User-Manual.docx'
doc.save(path)
(OUT/'screenshot-register.json').write_text(json.dumps(figures,indent=2)+'\n')
(OUT/'coverage.json').write_text(json.dumps({'prepared_at':datetime.now(timezone(timedelta(hours=8))).isoformat(),'application_tag':'v6.0.0','manual_version':'1.0','sections':outline,'figures':len(figures),'source_head_at_authoring':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT).decode().strip(),'roles':['student','adviser','panel','coordinator'],'git_mutations':False},indent=2)+'\n')
print(path)
print('Illustrations:',len(figures),'Intended pages:',len(outline)+1)
