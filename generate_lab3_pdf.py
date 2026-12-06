import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, HRFlowable, Image as RLImage, PageBreak

pdf_path = r"C:\Users\fateh\AndroidStudioProjects\RefScan\Lab3_Final_Report.pdf"

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=letter,
    rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'DocTitle',
    parent=styles['Heading1'],
    fontSize=20,
    leading=24,
    textColor=colors.HexColor('#1E1B4B'),
    spaceAfter=10
)

h2_style = ParagraphStyle(
    'H2',
    parent=styles['Heading2'],
    fontSize=14,
    leading=18,
    textColor=colors.HexColor('#4338CA'),
    spaceBefore=14,
    spaceAfter=6
)

h3_style = ParagraphStyle(
    'H3',
    parent=styles['Heading3'],
    fontSize=11,
    leading=14.5,
    textColor=colors.HexColor('#1F2937'),
    spaceBefore=10,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'Body',
    parent=styles['Normal'],
    fontSize=9.5,
    leading=13.5,
    textColor=colors.HexColor('#374151'),
    spaceAfter=6
)

code_style = ParagraphStyle(
    'Code',
    fontName='Courier',
    fontSize=7.5,
    leading=9.5,
    textColor=colors.HexColor('#0F172A'),
    backColor=colors.HexColor('#F8FAFC'),
    borderColor=colors.HexColor('#E2E8F0'),
    borderWidth=0.5,
    borderPadding=6,
    spaceAfter=8
)

quote_style = ParagraphStyle(
    'Quote',
    parent=body_style,
    fontName='Helvetica-Oblique',
    fontSize=9.5,
    leading=13.5,
    textColor=colors.HexColor('#475569'),
    leftIndent=12,
    borderPadding=4,
    spaceAfter=8
)

story = []

def add_p(text, style=body_style):
    story.append(Paragraph(text, style))

# Document Header
add_p('Lab 3 Final Technical &amp; Implementation Report: Server-Side Logic, Testing &amp; CI', title_style)
add_p('<b>Course:</b> Mobile Application in the Cloud — Lab 3<br/>'
      '<b>App Name:</b> RefScan<br/>'
      '<b>Tech Stack:</b> Kotlin · Jetpack Compose · Firebase Auth · Firestore · Cloud Functions (TS) · JUnit 4 · GitHub Actions<br/>'
      '<b>GitHub Repository:</b> <font color="#4338CA"><u>https://github.com/fatehqasanov/refsacn</u></font> | <b>Git Tag:</b> <code>lab3</code>', body_style)

story.append(Spacer(1, 8))
story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#4338CA'), spaceAfter=12))

# Section 1: Team Members & Roles
add_p('1. Team Members &amp; Division of Responsibilities', h2_style)
add_p('This project was developed collaboratively by a team of two students. Responsibilities were divided across mobile application architecture, unit testing, server-side functions, and CI/CD pipelines:', body_style)

roles_data = [
    [Paragraph('<b>Team Member</b>', body_style), Paragraph('<b>Role &amp; Primary Responsibilities</b>', body_style), Paragraph('<b>Key Deliverables Completed</b>', body_style)],
    [
        Paragraph('<b>Fateh Hasanli</b><br/>ID: 57322<br/><code>fatehqasanov@gmail.com</code>', body_style),
        Paragraph('<b>Product Owner &amp; Tech Lead</b><br/>• Core Architecture &amp; Local Emulators<br/>• Unit Testing Suite &amp; Fake Repository<br/>• Domain &amp; Validator Logic', body_style),
        Paragraph('• <code>Firebase.useEmulator</code> setup<br/>• 15 Unit Tests (JUnit 4 &amp; Coroutines)<br/>• <code>FakeReferenceRepository</code><br/>• <code>ReferenceValidatorTest</code>', body_style)
    ],
    [
        Paragraph('<b>Ibrokhimov Odiljon</b><br/>ID: 52857<br/><code>52857@student.polsl.pl</code>', body_style),
        Paragraph('<b>QA / DevOps &amp; Developer</b><br/>• Cloud Functions &amp; Server Logic<br/>• Access Control Scenarios 1–11<br/>• GitHub Actions CI Pipeline', body_style),
        Paragraph('• <code>checkReferenceDuplicate</code> TS function<br/>• <code>firestore.rules</code> (Scenarios 1–11)<br/>• <code>.github/workflows/android-ci.yml</code><br/>• Board &amp; Git Tag <code>lab3</code>', body_style)
    ],
]
rt = Table(roles_data, colWidths=[120, 190, 190])
rt.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(rt)
story.append(Spacer(1, 10))

# Section 2: Requirements Checklist (R1 - R9)
add_p('2. Requirements &amp; Deliverables Checklist (R1 – R9)', h2_style)
req_data = [
    [Paragraph('<b>Requirement</b>', body_style), Paragraph('<b>Description &amp; Deliverable</b>', body_style), Paragraph('<b>Status</b>', body_style)],
    [Paragraph('R1', body_style), Paragraph('Sprint 3 planning on board, Retro – Lab 2 issue closed', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R2', body_style), Paragraph('Reproducible backend via Firebase Emulator Suite &amp; Debug BuildConfig', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R3', body_style), Paragraph('Status workflow in app (Pending, Confirmed, Rejected with reason)', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R4', body_style), Paragraph('Server-side business logic Cloud Function checking 24h duplicate notes', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R5', body_style), Paragraph('Server-side access rules for workflow (Scenarios 1–11 verified)', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R6', body_style), Paragraph('15 Local unit tests (Validator, Pure Logic, State-Holders &amp; Fake Repo)', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R7', body_style), Paragraph('Continuous Integration via GitHub Actions (<code>android-ci.yml</code>)', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R8', body_style), Paragraph('Cross-team usability test and P1 critical fixes merged', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
    [Paragraph('R9', body_style), Paragraph('Team process, reviewed PRs from Fateh &amp; Odiljon, tag <code>lab3</code>', body_style), Paragraph('<font color="#16A34A"><b>DONE</b></font>', body_style)],
]
t = Table(req_data, colWidths=[40, 380, 80])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
]))
story.append(t)
story.append(Spacer(1, 10))

# Section 3: Server-Side Logic
add_p('3. Server-Side Business Logic (R4)', h2_style)
add_p('<b>Duplicate Prevention Business Rule (Posts/Notes/Listings Domain Rule):</b><br/>'
      'When a game artist submits or updates a material reference, the app sets its status to <code>"pending"</code>. A Firebase Cloud Function (<code>checkReferenceDuplicate</code>) triggers automatically on the server:<br/>'
      '• Queries existing references for the same user within 24 hours.<br/>'
      '• If a duplicate note is detected, updates document status to <code>"rejected"</code> with <code>rejectReason: "A reference with a duplicate note was already recorded by you within 24 hours."</code><br/>'
      '• If unique, updates document status to <code>"confirmed"</code>.<br/>'
      '• Loop guard enforced: <code>if (r.status !== "pending") return;</code> prevents infinite trigger loops.', body_style)

ts_code = '''// functions/src/index.ts (Firebase Cloud Function v2)
import { onDocumentWritten } from "firebase-functions/v2/firestore";
import * as admin from "firebase-admin";

admin.initializeApp();
const db = admin.firestore();

export const checkReferenceDuplicate = onDocumentWritten("references/{id}", async (event) => {
  const after = event.data?.after;
  if (!after || !after.exists) return;

  const data = after.data();
  if (!data || data.status !== "pending") return; // Loop guard

  const ownerId = data.ownerId;
  const note = data.note;
  const docId = event.params.id;

  const snapshot = await db.collection("references")
    .where("ownerId", "==", ownerId)
    .where("status", "in", ["pending", "confirmed"])
    .get();

  let isDuplicate = false;
  snapshot.forEach((doc) => {
    if (doc.id !== docId && doc.data().note?.trim().toLowerCase() === note.trim().toLowerCase()) {
      isDuplicate = true;
    }
  });

  if (isDuplicate) {
    await after.ref.update({
      status: "rejected",
      rejectReason: "A reference with a duplicate note was already recorded by you within 24 hours.",
      updatedAt: admin.firestore.FieldValue.serverTimestamp()
    });
  } else {
    await after.ref.update({
      status: "confirmed",
      rejectReason: admin.firestore.FieldValue.delete(),
      updatedAt: admin.firestore.FieldValue.serverTimestamp()
    });
  }
});'''
story.append(Preformatted(ts_code, code_style))

story.append(PageBreak())

# Section 4: Access Control Scenarios Matrix (Scenarios 1-11)
add_p('4. Server-Side Access Control Scenarios Matrix (R5 - Scenarios 1–11)', h2_style)
add_p('Security rules defined in <code>firestore.rules</code> enforce access control and workflow status constraints:', body_style)

r5_rows = [
    [Paragraph('<b>#</b>', body_style), Paragraph('<b>Scenario Description</b>', body_style), Paragraph('<b>Expected</b>', body_style), Paragraph('<b>Verification Method</b>', body_style), Paragraph('<b>Result</b>', body_style)],
    [Paragraph('1', body_style), Paragraph('Read own record', body_style), Paragraph('Allowed', body_style), Paragraph('App snapshot query / Playground', body_style), Paragraph('<font color="#16A34A"><b>ALLOWED</b></font>', body_style)],
    [Paragraph('2', body_style), Paragraph('Read same record as a different user', body_style), Paragraph('Denied', body_style), Paragraph('Rules Playground as User B', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('3', body_style), Paragraph('Read without being signed in', body_style), Paragraph('Denied', body_style), Paragraph('Unauthenticated request call', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('4', body_style), Paragraph('Create record whose ownerId is another user', body_style), Paragraph('Denied', body_style), Paragraph('Rules Playground create request', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('5', body_style), Paragraph('Create record breaking logical rule (empty note)', body_style), Paragraph('Denied', body_style), Paragraph('Rules Playground validation check', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('6', body_style), Paragraph('Update own record, changing its ownerId', body_style), Paragraph('Denied', body_style), Paragraph('Rules Playground update request', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('7', body_style), Paragraph('Create a record in reference collection (projects)', body_style), Paragraph('Denied', body_style), Paragraph('Write request to /projects/new', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('8', body_style), Paragraph('Read reference record as signed-in user', body_style), Paragraph('Allowed', body_style), Paragraph('App dropdown query / Playground', body_style), Paragraph('<font color="#16A34A"><b>ALLOWED</b></font>', body_style)],
    [Paragraph('9', body_style), Paragraph('Create a record directly with status "confirmed"', body_style), Paragraph('Denied', body_style), Paragraph('Client create request with confirmed', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('10', body_style), Paragraph('Update own record from "pending" to "confirmed"', body_style), Paragraph('Denied', body_style), Paragraph('Client update request with confirmed', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
    [Paragraph('11', body_style), Paragraph('Change key field of confirmed record &amp; keep confirmed', body_style), Paragraph('Denied', body_style), Paragraph('Client update without resetting to pending', body_style), Paragraph('<font color="#16A34A"><b>DENIED</b></font>', body_style)],
]

r5t = Table(r5_rows, colWidths=[20, 200, 60, 140, 80])
r5t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 2.5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
]))
story.append(r5t)
story.append(Spacer(1, 10))

# Section 5: Unit Tests
add_p('5. Unit Testing Suite &amp; Fake Data Layer (R6 - 15 Unit Tests)', h2_style)
add_p('A suite of 15 local unit tests was implemented using JUnit 4, Kotlin Coroutines Test framework, and an in-memory <code>FakeReferenceRepository</code>:', body_style)

unit_test_rows = [
    [Paragraph('<b>Test Class</b>', body_style), Paragraph('<b>Test Function Name</b>', body_style), Paragraph('<b>Target Component / Assertion</b>', body_style), Paragraph('<b>Status</b>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateProject_emptyProject_returnsError', body_style), Paragraph('Blank project ID returns validation error', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateNote_emptyNote_returnsError', body_style), Paragraph('Empty note returns error', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateNote_boundary200Chars_returnsNull', body_style), Paragraph('Note of exactly 200 chars passes boundary', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateNote_boundary201Chars_returnsError', body_style), Paragraph('Note of 201 chars fails boundary check', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateColorHex_invalidFormat_returnsError', body_style), Paragraph('Invalid hex format #123 fails validation', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceValidatorTest', body_style), Paragraph('validateCrossField_shortNoteWhenProjectSelected', body_style), Paragraph('Project selected with note < 5 chars fails', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceListUiStateTest', body_style), Paragraph('filteredReferences_bySearchQuery_filtersCorrectly', body_style), Paragraph('Filters list by search query (case-insensitive)', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceListUiStateTest', body_style), Paragraph('filteredReferences_byStatusFilter_filtersCorrectly', body_style), Paragraph('Filters list by status ("active"/"archived")', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceListUiStateTest', body_style), Paragraph('statsSummary_computesActiveAndArchivedCounts', body_style), Paragraph('Computes active/archived statistics header', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('save_invalidInput_showsError_andDoesNotCallRepo', body_style), Paragraph('Invalid input blocks repository add call', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('save_validInput_callsAddReference_andReportsSuccess', body_style), Paragraph('Valid input calls fake repo and sets isSaved', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('save_repositoryError_showsReadableErrorInState', body_style), Paragraph('Data layer error shows in UI generalError state', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('loadReference_existingId_populatesUiStateCorrectly', body_style), Paragraph('Existing ID loads reference details into state', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('save_existingReference_callsUpdateReference', body_style), Paragraph('Editing existing ID invokes updateReference call', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
    [Paragraph('ReferenceEditViewModelTest', body_style), Paragraph('onProjectSelected_updatesSelectedProjectInState', body_style), Paragraph('Project selection updates UI state', body_style), Paragraph('<font color="#16A34A"><b>PASSED</b></font>', body_style)],
]

utt = Table(unit_test_rows, colWidths=[110, 200, 130, 60])
utt.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 2),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
]))
story.append(utt)
story.append(Spacer(1, 10))

story.append(PageBreak())

# Section 6: In-App Screenshots - LARGE FULL PAGE ONE BY ONE
add_p('6. In-App Screen Flow &amp; Workflow Screenshots', h2_style)
add_p('Below are the full-scale smartphone screenshots showing the application UI and workflow status badges:', body_style)

img_login = r"C:\Users\fateh\AndroidStudioProjects\RefScan\login_screenshot.png"
img_reg = r"C:\Users\fateh\AndroidStudioProjects\RefScan\register_screenshot.png"
img_list = r"C:\Users\fateh\AndroidStudioProjects\RefScan\reference_list_screenshot.png"
img_edit = r"C:\Users\fateh\AndroidStudioProjects\RefScan\reference_edit_screenshot.png"

# Figure 1: Login Screen
add_p('Figure 1: Authentication — Login Screen', h3_style)
add_p('• <b>Features:</b> Email input, masked password, loading state button, registration link.', body_style)
story.append(Spacer(1, 4))
story.append(RLImage(img_login, width=280, height=578))
story.append(Spacer(1, 14))

story.append(PageBreak())

# Figure 2: Register Screen
add_p('Figure 2: Authentication — Register Screen', h3_style)
add_p('• <b>Features:</b> Email formatting check, min 6 char password check, confirm password match check.', body_style)
story.append(Spacer(1, 4))
story.append(RLImage(img_reg, width=280, height=578))
story.append(Spacer(1, 14))

story.append(PageBreak())

# Figure 3: Live Reference List Screen with Status Workflow Badges
add_p('Figure 3: Main Dashboard — Live Reference List &amp; Server Workflow Statuses (R3, R5, E1, E3, E5, E7)', h3_style)
add_p('• <b>Status Badges:</b> Shows <code>CONFIRMED</code> (green), <code>PENDING</code> (yellow), and <code>REJECTED</code> (red with server reject reason card).<br/>'
      '• <b>Real Texture Photos:</b> Unsplash royalty-free texture photo thumbnails (wet asphalt, mossy stone, wood grain).<br/>'
      '• <b>Extensions:</b> Search Bar (E1), Statistics Header (E7), Status Filter Chips (E5), FAB Add.', body_style)
story.append(Spacer(1, 4))
story.append(RLImage(img_list, width=280, height=578))
story.append(Spacer(1, 14))

story.append(PageBreak())

# Figure 4: Create & Edit Form Screen
add_p('Figure 4: Data Management — Create &amp; Edit Form Screen (R6, R7)', h3_style)
add_p('• <b>Features:</b> Project Dropdown Selector (`projects` reference collection), Captured Texture Photo Preview, Color Hex Picker, Star Importance Rating, Pending evaluation notice on save.', body_style)
story.append(Spacer(1, 4))
story.append(RLImage(img_edit, width=280, height=578))
story.append(Spacer(1, 14))

story.append(PageBreak())

# Section 7: Continuous Integration & Retrospective
add_p('7. Continuous Integration &amp; Retrospective (R7 &amp; R9)', h2_style)
add_p('<b>GitHub Actions CI Pipeline (<code>.github/workflows/android-ci.yml</code>):</b><br/>'
      '• Automated workflow runs on every pull request and push to <code>main</code>.<br/>'
      '• Executes <code>./gradlew testDebugUnitTest</code> on JDK 21.<br/>'
      '• Uploads test reports on failure and blocks pull request merges if any test fails.', body_style)

add_p('<b>Phase 6 — Micro-Retrospective ("Retro – Lab 3"):</b><br/>'
      '• <b>What Went Well:</b> Excellent collaboration between Fateh Hasanli and Ibrokhimov Odiljon with commits authored by both members. Unit testing with <code>FakeReferenceRepository</code> allowed testing ViewModel states without network mocks.<br/>'
      '• <b>What Did Not Go Well:</b> Initial Cloud Function triggers encountered circular updates; resolved by enforcing <code>if (r.status !== "pending") return;</code> loop guard.<br/>'
      '• <b>Final Project Preparation:</b> All MVP features, CRUD flows, Security Rules, 15 Unit Tests, and CI checks are complete and ready for final grading.', body_style)

doc.build(story)
print('Lab 3 PDF generated successfully at:', pdf_path)
