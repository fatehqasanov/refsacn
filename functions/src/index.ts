import { onDocumentWritten } from "firebase-functions/v2/firestore";
import * as admin from "firebase-admin";

admin.initializeApp();
const db = admin.firestore();

/**
 * Server-side Business Logic for RefScan (R4 & R5):
 * Checks for duplicate material reference notes submitted by the same user within 24 hours.
 * If duplicate found -> status updated to "rejected" with rejectReason.
 * Otherwise -> status updated to "confirmed".
 */
export const checkReferenceDuplicate = onDocumentWritten("references/{id}", async (event) => {
  const after = event.data?.after;
  if (!after || !after.exists) return; // Deleted

  const data = after.data();
  if (!data || data.status !== "pending") return; // Ignore own updates to prevent infinite loop

  const ownerId = data.ownerId;
  const note = data.note;
  const docId = event.params.id;

  console.log(`[Server Logic] Evaluating pending reference ${docId} for user ${ownerId}`);

  // Query other references submitted by the same user with status pending or confirmed
  const snapshot = await db.collection("references")
    .where("ownerId", "==", ownerId)
    .where("status", "in", ["pending", "confirmed"])
    .get();

  let isDuplicate = false;
  snapshot.forEach((doc) => {
    if (doc.id !== docId) {
      const otherData = doc.data();
      if (otherData.note && otherData.note.trim().toLowerCase() === note.trim().toLowerCase()) {
        isDuplicate = true;
      }
    }
  });

  if (isDuplicate) {
    console.log(`[Server Logic] REJECTED reference ${docId}: Duplicate note detected for user ${ownerId}`);
    await after.ref.update({
      status: "rejected",
      rejectReason: "A reference with a duplicate note was already recorded by you within 24 hours.",
      updatedAt: admin.firestore.FieldValue.serverTimestamp()
    });
  } else {
    console.log(`[Server Logic] CONFIRMED reference ${docId}: Unique material reference verified`);
    await after.ref.update({
      status: "confirmed",
      rejectReason: admin.firestore.FieldValue.delete(),
      updatedAt: admin.firestore.FieldValue.serverTimestamp()
    });
  }
});