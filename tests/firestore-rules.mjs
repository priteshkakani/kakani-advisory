import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {
  initializeTestEnvironment,
  assertFails,
  assertSucceeds,
} from "@firebase/rules-unit-testing";
import {
  collection, doc, getDoc, getDocs, query, serverTimestamp, setDoc,
  where, writeBatch,
} from "firebase/firestore";

const projectId = "demo-kakaniwealth";
const rules = await readFile(new URL("../firestore.rules", import.meta.url), "utf8");
const env = await initializeTestEnvironment({
  projectId,
  firestore: { rules },
});
const date = new Date().toISOString().slice(2, 10).replaceAll("-", "");
const suffix = Math.random().toString(36).slice(2, 7).toUpperCase().replace(/[^A-Z0-9]/g, "A").padEnd(5, "A").slice(0, 5);

function lead(id, phone, extras = {}) {
  return {
    leadId: id,
    phoneKey: phone,
    name: "Automated test lead",
    phone,
    city: "CI Test",
    product: "CI / automated test",
    pkey: "test",
    form: "ci-test",
    page: "Automated security-rules test",
    channel: "form",
    stage: "new",
    consent: true,
    consentVersion: "ci-test-v1",
    consentAt: serverTimestamp(),
    createdAt: serverTimestamp(),
    ...extras,
  };
}

async function createPublicLead(db, id, phone, consent = true) {
  const batch = writeBatch(db);
  batch.set(doc(db, "leads", id), lead(id, phone, { consent }));
  batch.set(doc(db, "rl", phone), { at: serverTimestamp(), lead: id });
  await batch.commit();
}

try {
  const publicDb = env.unauthenticatedContext().firestore();
  const goodId = `KW-${date}-${suffix}`;
  const goodPhone = "9876500011";
  await assertSucceeds(createPublicLead(publicDb, goodId, goodPhone, true));
  await assertFails(getDoc(doc(publicDb, "leads", goodId)));

  const badId = `KW-${date}-BAD2A`;
  const badPhone = "9876500012";
  await assertFails(createPublicLead(publicDb, badId, badPhone, false));

  // The founder CRM role can read leads; an ordinary unauthenticated visitor cannot.
  const founderDb = env.authenticatedContext("mlWrkruqWTdJG5NnkAsHwpdRCvH3").firestore();
  const founderLeads = await assertSucceeds(getDocs(collection(founderDb, "leads")));
  assert(founderLeads.docs.some((snapshot) => snapshot.id === goodId), "Founder CRM must see a valid lead");

  // Referral-partner writes require their own customer-consent assertion and remain scoped to that referrer.
  await env.withSecurityRulesDisabled(async (context) => {
    await setDoc(doc(context.firestore(), "staff", "ci-referrer"), {
      role: "referrer", active: true, name: "CI Referrer", email: "ci-referrer@example.invalid",
    });
  });
  const refDb = env.authenticatedContext("ci-referrer").firestore();
  const refId = `KW-${date}-REF2A`;
  await assertSucceeds(setDoc(doc(refDb, "leads", refId), lead(refId, "9876500013", {
    channel: "partner",
    referredBy: "ci-referrer",
    referrerName: "CI Referrer",
    form: "referral",
    consentVersion: "referrer-ci-v1",
  })));
  const ownReferrals = await assertSucceeds(getDocs(query(
    collection(refDb, "leads"), where("referredBy", "==", "ci-referrer"),
  )));
  assert(ownReferrals.docs.some((snapshot) => snapshot.id === refId), "Referrer must see their own referral");
  await assertFails(getDoc(doc(refDb, "leads", goodId)));

  console.log("Firestore rules tests passed: public consent, denied no-consent write, founder CRM read, referrer scoping.");
} finally {
  await env.cleanup();
}
