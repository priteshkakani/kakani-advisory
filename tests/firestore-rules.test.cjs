const fs = require("node:fs");
const { initializeTestEnvironment, assertSucceeds, assertFails } = require("@firebase/rules-unit-testing");
const { doc, getDoc, setDoc, updateDoc, writeBatch, serverTimestamp } = require("firebase/firestore");

const PROJECT = "kakani-wealth-rules-test";
const OWNER = "mlWrkruqWTdJG5NnkAsHwpdRCvH3";
const RULES = fs.readFileSync("firestore.rules", "utf8");

async function createLead(db, id, phone, extra = {}) {
  const phoneKey = phone.replace(/\D/g, "").slice(-10);
  const lead = {
    leadId: id, phoneKey, name: "QA Synthetic", phone,
    product: "Mutual funds", pkey: "mf", channel: "form", form: "qa-test",
    page: "Automated QA", stage: "new", consent: true,
    consentVersion: "2026-12-v1", consentAt: serverTimestamp(),
    createdAt: serverTimestamp(), ...extra,
  };
  const batch = writeBatch(db);
  batch.set(doc(db, "rl", phoneKey), { at: serverTimestamp(), lead: id });
  batch.set(doc(db, "leads", id), lead);
  await batch.commit();
  return { id, phoneKey };
}

(async () => {
  const env = await initializeTestEnvironment({
    projectId: PROJECT,
    firestore: { rules: RULES, host: "127.0.0.1", port: 8080 },
  });
  try {
    await env.clearFirestore();
    const publicDb = env.unauthenticatedContext().firestore();
    const valid = await assertSucceeds(createLead(publicDb, "KW-261210-QA001", "9876543210"));
    console.log("PASS: anonymous consented lead creation with atomic rate-limit marker");
    await assertFails(getDoc(doc(publicDb, "leads", valid.id)));
    console.log("PASS: anonymous visitor cannot read lead data");
    await assertFails(getDoc(doc(publicDb, "rl", valid.phoneKey)));
    console.log("PASS: anonymous visitor cannot read rate-limit markers");
    await assertFails(updateDoc(doc(publicDb, "leads", valid.id), { stage: "completed" }));
    console.log("PASS: anonymous visitor cannot change CRM stages");

    const ownerDb = env.authenticatedContext(OWNER).firestore();
    await assertSucceeds(getDoc(doc(ownerDb, "leads", valid.id)));
    await assertSucceeds(updateDoc(doc(ownerDb, "leads", valid.id), { stage: "contacted" }));
    console.log("PASS: configured founder can read and update CRM leads");

    const otherDb = env.authenticatedContext("unprivileged-qa-user").firestore();
    await assertFails(getDoc(doc(otherDb, "leads", valid.id)));
    console.log("PASS: unrelated signed-in user cannot read another customer's lead");

    const badBatch = writeBatch(publicDb);
    const badId = "KW-261210-QA002";
    const badPhone = "9876543211";
    badBatch.set(doc(publicDb, "rl", badPhone), { at: serverTimestamp(), lead: badId });
    badBatch.set(doc(publicDb, "leads", badId), {
      leadId: badId, phoneKey: badPhone, name: "QA Missing Consent", phone: badPhone,
      stage: "new", createdAt: serverTimestamp(),
    });
    await assertFails(badBatch.commit());
    console.log("PASS: lead without explicit consent is rejected");

    await assertFails(setDoc(doc(publicDb, "config", "products"), { bonds: { status: "PARTNER_ENABLED" } }));
    console.log("PASS: public visitor cannot change product availability");
    await assertSucceeds(setDoc(doc(ownerDb, "config", "products"), {
      bonds: { status: "ENQUIRY_ONLY", partner: "" },
    }));
    console.log("PASS: founder can change product availability configuration");
    console.log("Firestore rules QA completed successfully.");
  } finally {
    await env.cleanup();
  }
})().catch(error => {
  console.error(error);
  process.exit(1);
});
