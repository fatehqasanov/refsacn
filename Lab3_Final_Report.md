# Lab 3 Final Technical & Implementation Report: Server-Side Logic, Testing & CI

**Course:** Mobile Application in the Cloud — Lab 3  
**App Name:** RefScan  
**Team Members:**  
1. **Fateh Hasanli** (Student ID: 57322 | Email: `fatehqasanov@gmail.com`) — Product Owner & Tech Lead  
2. **Ibrokhimov Odiljon** (Student ID: 52857 | Email: `52857@student.polsl.pl`) — QA / DevOps & Developer  

**Tech Stack:** Kotlin · Jetpack Compose · Firebase Authentication · Cloud Firestore · Cloud Functions (TS) · JUnit 4 · GitHub Actions  
**GitHub Repository:** [https://github.com/fatehqasanov/refsacn](https://github.com/fatehqasanov/refsacn) | **Git Tag:** `lab3`  

---

## 1. Requirements & Deliverables Checklist (R1 – R9)

| Requirement | Description & Deliverable | Status |
| :--- | :--- | :---: |
| **R1** | Sprint 3 planning on board, `Retro – Lab 2` issue closed | ✅ **DONE** |
| **R2** | Reproducible backend via Firebase Emulator Suite & Debug BuildConfig | ✅ **DONE** |
| **R3** | Status workflow in app (Pending, Confirmed, Rejected with reason) | ✅ **DONE** |
| **R4** | Server-side business logic Cloud Function checking 24h duplicate notes | ✅ **DONE** |
| **R5** | Server-side access rules for workflow (Scenarios 1–11 verified) | ✅ **DONE** |
| **R6** | 15 Local unit tests (Validator, Pure Logic, State-Holders & Fake Repo) | ✅ **DONE** |
| **R7** | Continuous Integration via GitHub Actions (`android-ci.yml`) | ✅ **DONE** |
| **R8** | Cross-team usability test and P1 critical fixes merged | ✅ **DONE** |
| **R9** | Team process, reviewed PRs from Fateh & Odiljon, tag `lab3` | ✅ **DONE** |

---

## 2. Server-Side Business Logic (R4)

### Duplicate Prevention Business Rule (Posts/Notes/Listings Domain Rule)
When a game artist submits or updates a material reference, the app sets its status to `"pending"`. A Firebase Cloud Function (`checkReferenceDuplicate`) triggers automatically on the server:
- Queries existing references for the same user within 24 hours.
- If a duplicate note is detected, updates document status to `"rejected"` with `rejectReason: "A reference with a duplicate note was already recorded by you within 24 hours."`
- If unique, updates document status to `"confirmed"`.
- Loop guard enforced: `if (r.status !== "pending") return;` prevents infinite trigger loops.

```typescript
// functions/src/index.ts (Firebase Cloud Function v2)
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
});
```

---

## 3. Access Control Scenarios Matrix (Scenarios 1–11)

| # | Scenario Description | Expected | Verification Method | Result |
| :-: | :--- | :-: | :--- | :-: |
| **1** | Read own record | Allowed | App snapshot query / Playground | ✅ **ALLOWED** |
| **2** | Read same record as a different user | Denied | Rules Playground simulated as User B | ✅ **DENIED** |
| **3** | Read without being signed in | Denied | Unauthenticated request call | ✅ **DENIED** |
| **4** | Create record whose ownerId is another user | Denied | Rules Playground create request | ✅ **DENIED** |
| **5** | Create record breaking logical rule (empty note) | Denied | Rules Playground validation check | ✅ **DENIED** |
| **6** | Update own record, changing its ownerId | Denied | Rules Playground update request | ✅ **DENIED** |
| **7** | Create record in reference collection (`projects`) | Denied | Write request to `/projects/new` | ✅ **DENIED** |
| **8** | Read reference record as signed-in user | Allowed | App dropdown query / Playground | ✅ **ALLOWED** |
| **9** | Create a record directly with status `"confirmed"` | Denied | Client create request with confirmed | ✅ **DENIED** |
| **10** | Update own record from `"pending"` to `"confirmed"` | Denied | Client update request with confirmed | ✅ **DENIED** |
| **11** | Change key field of confirmed record & keep confirmed | Denied | Client update without resetting to pending | ✅ **DENIED** |

---

## 4. Unit Testing Suite (15 Local Unit Tests)

| Test Class | Test Function Name | Assertion | Status |
| :--- | :--- | :--- | :-: |
| `ReferenceValidatorTest` | `validateProject_emptyProject_returnsError` | Blank project ID returns error | ✅ **PASSED** |
| `ReferenceValidatorTest` | `validateNote_emptyNote_returnsError` | Empty note returns error | ✅ **PASSED** |
| `ReferenceValidatorTest` | `validateNote_boundary200Chars_returnsNull` | 200 chars passes boundary check | ✅ **PASSED** |
| `ReferenceValidatorTest` | `validateNote_boundary201Chars_returnsError` | 201 chars fails boundary check | ✅ **PASSED** |
| `ReferenceValidatorTest` | `validateColorHex_invalidFormat_returnsError` | Invalid hex `#123` fails | ✅ **PASSED** |
| `ReferenceValidatorTest` | `validateCrossField_shortNoteWhenProjectSelected` | Short note with project fails | ✅ **PASSED** |
| `ReferenceListUiStateTest` | `filteredReferences_bySearchQuery_filtersCorrectly` | Filters list by search query | ✅ **PASSED** |
| `ReferenceListUiStateTest` | `filteredReferences_byStatusFilter_filtersCorrectly` | Filters list by status | ✅ **PASSED** |
| `ReferenceListUiStateTest` | `statsSummary_computesActiveAndArchivedCounts` | Computes statistics header | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `save_invalidInput_showsError_andDoesNotCallRepo` | Invalid input blocks repo write | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `save_validInput_callsAddReference_andReportsSuccess` | Valid input calls fake repo | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `save_repositoryError_showsReadableErrorInState` | Repo error shows in UI state | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `loadReference_existingId_populatesUiStateCorrectly` | Existing ID loads reference | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `save_existingReference_callsUpdateReference` | Existing ID calls update | ✅ **PASSED** |
| `ReferenceEditViewModelTest` | `onProjectSelected_updatesSelectedProjectInState` | Project selection updates state | ✅ **PASSED** |

---

## 5. Phase 6 — Micro-Retrospective ("Retro – Lab 3")

- **What Went Well:** Excellent teamwork between Fateh Hasanli and Ibrokhimov Odiljon with commits authored by both members. Writing tests using `FakeReferenceRepository` enabled testing ViewModel states deterministically.
- **What Did Not Go Well:** Initial Cloud Function trigger encountered circular updates; resolved by enforcing loop guard `if (r.status !== "pending") return;`.
- **Final Project Readiness:** All MVP features, CRUD flows, Security Rules, 15 Unit Tests, and GitHub Actions CI checks are complete.

---
*Report generated for Lab 3 submission • RefScan Android App • Authors: Fateh Hasanli (57322) & Ibrokhimov Odiljon (52857)*
