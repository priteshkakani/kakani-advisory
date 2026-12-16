// Firestore security rules tests (role coverage). Run inside the Firestore emulator: npx firebase-tools emulators:exec --only firestore --project demo-kakaniwealth "node --test tests/rules/rules.test.mjs"
import { test, before, beforeEach, after } from "node:test";
import { readFileSync } from "node:fs";
import { initializeTestEnvironment, assertSucceeds, assertFails } from "@firebase/rules-unit-testing";
import { doc, getDoc, getDocs, setDoc, updateDoc, deleteDoc, collection, query, where, writeBatch, serverTimestamp, addDoc } from "firebase/firestore";

const OWNER = "mlWrkruqWTdJG5NnkAsHwpdRCvH3";
let env;
before(async () => {
  env = await initializeTestEnvironment({ projectId: "demo-kakaniwealth", firestore: { rules: readFileSync(new URL("../../firestore.rules", import.meta.url), "utf8"), host: "127.0.0.1", port: 8080 } });
});
after(async () => { await env.cleanup(); });
beforeEach(async () => {
  await env.clearFirestore();
  await env.withSecurityRulesDisabled(async (c) => {
    const db = c.firestore();
    await setDoc(doc(db, "staff/mgr"), { role: "manager", name: "M", email: "m@x.com", active: true });
    await setDoc(doc(db, "staff/exec1"), { role: "exec", name: "E1", email: "e1@x.com", active: true });
    await setDoc(doc(db, "staff/exec2"), { role: "exec", name: "E2", email: "e2@x.com", active: true });
    await setDoc(doc(db, "staff/ref1"), { role: "referrer", name: "R", email: "r@x.com", active: true });
    await setDoc(doc(db, "staff/view"), { role: "viewer", name: "V", email: "v@x.com", active: true });
    await setDoc(doc(db, "staff/gone"), { role: "manager", name: "G", email: "g@x.com", active: false });
    await setDoc(doc(db, "leads/KW-261210-AAAAA"), { leadId: "KW-261210-AAAAA", name: "Asha", phone: "9000000001", stage: "assigned", assignedTo: "exec1" });
    await setDoc(doc(db, "leads/KW-261210-BBBBB"), { leadId: "KW-261210-BBBBB", name: "Ravi", phone: "9000000002", stage: "new", referredBy: "ref1" });
    await setDoc(doc(db, "leads/KW-261210-CCCCC"), { leadId: "KW-261210-CCCCC", name: "Cust", phone: "9000000003", stage: "new", uid: "cust1" });
    await setDoc(doc(db, "invites/new@x.com"), { role: "exec", name: "New" });
    await setDoc(doc(db, "config/products"), { items: {} });
  });
});
const as = (uid, token) => (uid ? env.authenticatedContext(uid, token || { email: uid + "@x.com", email_verified: true }) : env.unauthenticatedContext()).firestore();
const lead = (id, phoneKey, extra = {}) => ({ leadId: id, phoneKey, name: "Test Person", phone: phoneKey, stage: "new", consent: true, consentVersion: "2026-12-v1",
  consentAt: serverTimestamp(), createdAt: serverTimestamp(), product: "Mutual Funds", src: "direct", ...extra });
const publicLead = (db, id, phoneKey, extra) => { const b = writeBatch(db); b.set(doc(db, "leads", id), lead(id, phoneKey, extra)); b.set(doc(db, "rl", phoneKey), { at: serverTimestamp(), lead: id }); return b.commit(); };

test("public can create a valid lead with the rate-limit marker", async () => { await assertSucceeds(publicLead(as(null), "KW-261210-DDDDD", "9111111111")); });
test("public lead without the rate-limit marker is refused", async () => { await assertFails(setDoc(doc(as(null), "leads/KW-261210-DDDDD"), lead("KW-261210-DDDDD", "9111111111"))); });
test("second enquiry from the same mobile within 2 minutes is refused", async () => {
  const db = as(null); await assertSucceeds(publicLead(db, "KW-261210-DDDDD", "9111111111")); await assertFails(publicLead(db, "KW-261210-EEEEE", "9111111111"));
});
test("lead with an unexpected field (PAN) is refused", async () => { await assertFails(publicLead(as(null), "KW-261210-DDDDD", "9111111111", { pan: "ABCDE1234F" })); });
test("lead without consent is refused", async () => { await assertFails(publicLead(as(null), "KW-261210-DDDDD", "9111111111", { consent: false })); });
test("lead with a client-chosen stage is refused", async () => { await assertFails(publicLead(as(null), "KW-261210-DDDDD", "9111111111", { stage: "completed" })); });
test("lead with a malformed reference is refused", async () => { await assertFails(publicLead(as(null), "LEAD-1", "9111111111")); });
test("public cannot read leads or rate-limit markers", async () => {
  await assertFails(getDoc(doc(as(null), "leads/KW-261210-AAAAA"))); await assertFails(getDocs(collection(as(null), "leads"))); await assertFails(getDoc(doc(as(null), "rl/9000000001")));
});
test("founder reads all leads", async () => { await assertSucceeds(getDocs(collection(as(OWNER), "leads"))); });
test("manager reads all leads and updates work fields", async () => {
  await assertSucceeds(getDocs(collection(as("mgr"), "leads")));
  await assertSucceeds(updateDoc(doc(as("mgr"), "leads/KW-261210-AAAAA"), { stage: "contacted", assignedTo: "exec2", updatedAt: serverTimestamp() }));
});
test("manager cannot rewrite customer data on a lead", async () => { await assertFails(updateDoc(doc(as("mgr"), "leads/KW-261210-AAAAA"), { phone: "9999999999" })); });
test("sales executive sees only assigned leads", async () => {
  await assertSucceeds(getDocs(query(collection(as("exec1"), "leads"), where("assignedTo", "==", "exec1"))));
  await assertFails(getDocs(collection(as("exec1"), "leads")));
  await assertFails(getDoc(doc(as("exec2"), "leads/KW-261210-AAAAA")));
});
test("sales executive can update own lead but cannot reassign it", async () => {
  await assertSucceeds(updateDoc(doc(as("exec1"), "leads/KW-261210-AAAAA"), { stage: "contacted", followUp: "2026-12-12" }));
  await assertFails(updateDoc(doc(as("exec1"), "leads/KW-261210-AAAAA"), { assignedTo: "exec1x" }));
  await assertFails(updateDoc(doc(as("exec2"), "leads/KW-261210-AAAAA"), { stage: "lost" }));
});
test("referral partner submits a referral and sees only their own", async () => {
  const db = as("ref1");
  await assertSucceeds(setDoc(doc(db, "leads/KW-261210-FFFFF"), lead("KW-261210-FFFFF", "9222222222", { referredBy: "ref1", channel: "partner" })));
  await assertSucceeds(getDocs(query(collection(db, "leads"), where("referredBy", "==", "ref1"))));
  await assertFails(getDoc(doc(db, "leads/KW-261210-AAAAA")));
  await assertFails(setDoc(doc(db, "leads/KW-261210-GGGGG"), lead("KW-261210-GGGGG", "9333333333", { referredBy: "someone-else", channel: "partner" })));
});
test("referral partner cannot read lead activity, partners or commissions", async () => {
  const db = as("ref1");
  await assertFails(getDocs(collection(db, "leads/KW-261210-BBBBB/activity"))); await assertFails(getDocs(collection(db, "partners"))); await assertFails(getDocs(collection(db, "commissions")));
});
test("read-only viewer can read but not change leads", async () => {
  await assertSucceeds(getDocs(collection(as("view"), "leads"))); await assertFails(updateDoc(doc(as("view"), "leads/KW-261210-AAAAA"), { stage: "lost" }));
});
test("deactivated staff lose access", async () => { await assertFails(getDocs(collection(as("gone"), "leads"))); });
test("customer reads own enquiry only", async () => {
  await assertSucceeds(getDocs(query(collection(as("cust1"), "leads"), where("uid", "==", "cust1")))); await assertFails(getDoc(doc(as("cust1"), "leads/KW-261210-AAAAA")));
});
test("only the founder deletes leads", async () => {
  await assertFails(deleteDoc(doc(as("mgr"), "leads/KW-261210-AAAAA"))); await assertSucceeds(deleteDoc(doc(as(OWNER), "leads/KW-261210-AAAAA")));
});
test("audit log is append-only and written as yourself", async () => {
  const db = as("exec1");
  const ok = await assertSucceeds(addDoc(collection(db, "audit"), { actor: "exec1", actorName: "E1", action: "lead.update", target: "x", detail: "y", at: serverTimestamp() }));
  await assertFails(addDoc(collection(db, "audit"), { actor: "mgr", actorName: "M", action: "lead.update", target: "x", detail: "y", at: serverTimestamp() }));
  await assertFails(updateDoc(doc(as(OWNER), "audit", ok.id), { detail: "changed" }));
  await assertFails(deleteDoc(doc(as(OWNER), "audit", ok.id)));
});
test("product config: public read, founder-only write", async () => {
  await assertSucceeds(getDoc(doc(as(null), "config/products")));
  await assertFails(setDoc(doc(as("mgr"), "config/products"), { items: { mf: { status: "DISABLED" } } }));
  await assertSucceeds(setDoc(doc(as(OWNER), "config/products"), { items: { mf: { status: "ACTIVE" } } }));
});
test("deposit rates: public read, managers write, others refused", async () => {
  const r = { issuer: "SBI", category: "Public sector bank", tenure: "1 year", general: 6.4, senior: 6.9, source: "SBI rate card", sourceUrl: "https://sbi.co.in", checked: "2026-12-10", verified: true, active: true };
  await assertSucceeds(getDocs(collection(as(null), "rates")));
  await assertFails(setDoc(doc(as("exec1"), "rates/x"), r));
  await assertSucceeds(setDoc(doc(as("mgr"), "rates/x"), r));
  await assertFails(setDoc(doc(as("mgr"), "rates/y"), { ...r, general: 45 }));
});
test("staff invite can be claimed only by the invited verified email", async () => {
  await assertSucceeds(setDoc(doc(as("newbie", { email: "new@x.com", email_verified: true }), "staff/newbie"), { role: "exec", name: "New", email: "new@x.com", active: true, createdAt: serverTimestamp() }));
  await assertFails(setDoc(doc(as("other", { email: "other@x.com", email_verified: true }), "staff/other"), { role: "exec", name: "O", email: "other@x.com", active: true, createdAt: serverTimestamp() }));
  await assertFails(setDoc(doc(as("upgr", { email: "new@x.com", email_verified: true }), "staff/upgr"), { role: "founder", name: "U", email: "new@x.com", active: true, createdAt: serverTimestamp() }));
});
test("non-founders cannot change roles", async () => { await assertFails(updateDoc(doc(as("mgr"), "staff/exec1"), { role: "manager" })); });

const claim = (uid, extra = {}) => ({ claimId: "KC-261216-AAAAA", uid, name: "Asha", phone: "9876543210", insurer: "Star Health", policyType: "Health", claimType: "Reimbursement",
  issue: "Claim delayed", status: "received", history: [], consent: true, consentVersion: "claim-2026-12-v1", consentAt: serverTimestamp(), createdAt: serverTimestamp(), ...extra });
test("claims: signed-in customer creates own request; guests, other uids, extra fields and preset status refused", async () => {
  await assertFails(setDoc(doc(as(null), "claims/KC-261216-AAAAA"), claim("x")));
  await assertFails(setDoc(doc(as("cust1"), "claims/KC-261216-AAAAA"), claim("cust2")));
  await assertFails(setDoc(doc(as("cust1"), "claims/KC-261216-AAAAA"), claim("cust1", { medicalReport: "x" })));
  await assertFails(setDoc(doc(as("cust1"), "claims/KC-261216-AAAAA"), claim("cust1", { status: "resolved" })));
  await assertFails(setDoc(doc(as("cust1"), "claims/KC-261216-AAAAA"), claim("cust1", { consent: false })));
  await assertSucceeds(setDoc(doc(as("cust1"), "claims/KC-261216-AAAAA"), claim("cust1")));
});
test("claims: owner and team read; others and the customer cannot update; staff update status", async () => {
  await env.withSecurityRulesDisabled((c) => setDoc(doc(c.firestore(), "claims/KC-261216-BBBBB"), { ...claim("cust1"), claimId: "KC-261216-BBBBB", consentAt: new Date(), createdAt: new Date() }));
  await assertSucceeds(getDoc(doc(as("cust1"), "claims/KC-261216-BBBBB")));
  await assertFails(getDoc(doc(as("cust2"), "claims/KC-261216-BBBBB")));
  await assertFails(getDoc(doc(as("ref1"), "claims/KC-261216-BBBBB")));
  await assertSucceeds(getDoc(doc(as("view"), "claims/KC-261216-BBBBB")));
  await assertFails(updateDoc(doc(as("cust1"), "claims/KC-261216-BBBBB"), { status: "resolved" }));
  await assertFails(updateDoc(doc(as("view"), "claims/KC-261216-BBBBB"), { status: "review", updatedBy: "view", updatedAt: serverTimestamp() }));
  await assertSucceeds(updateDoc(doc(as("exec1"), "claims/KC-261216-BBBBB"), { status: "review", history: [{ status: "review", at: "16 Dec 2026", note: "ok" }], customerNote: "ok", updatedBy: "exec1", updatedAt: serverTimestamp() }));
  await assertFails(updateDoc(doc(as("mgr"), "claims/KC-261216-BBBBB"), { status: "paid", updatedBy: "mgr", updatedAt: serverTimestamp() }));
  await assertFails(updateDoc(doc(as("mgr"), "claims/KC-261216-BBBBB"), { insurer: "LIC", updatedBy: "mgr", updatedAt: serverTimestamp() }));
});
test("bond listings: public read, managers write with a source, others refused", async () => {
  const b = { issuer: "Test Finance", type: "Corporate bond / NCD", rating: "AA", coupon: 9.5, ytm: 10.1, maturity: "2029-06-30", freq: "Monthly", platform: "Example OBPP", source: "copied", asOf: "2026-12-16T10:00", active: true, updatedAt: serverTimestamp() };
  await assertSucceeds(getDocs(collection(as(null), "bondlist")));
  await assertFails(setDoc(doc(as("exec1"), "bondlist/x"), { ...b, updatedBy: "exec1" }));
  await assertSucceeds(setDoc(doc(as("mgr"), "bondlist/x"), { ...b, updatedBy: "mgr" }));
  await assertFails(setDoc(doc(as("mgr"), "bondlist/y"), { ...b, updatedBy: "mgr", platform: "" }));
  await assertFails(setDoc(doc(as("mgr"), "bondlist/z"), { ...b, updatedBy: "mgr", ytm: 40 }));
});
