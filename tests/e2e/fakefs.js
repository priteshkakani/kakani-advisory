// In-memory Firestore fake for UI tests (no rules).
const store = window.__store = window.__store || {};
window.__writes = window.__writes || [];
const rnd = () => Math.random().toString(36).slice(2, 10);
export function getFirestore() { return {}; }
function path(args) { return args.filter((a) => typeof a === "string" || (a && a.__path)).map((a) => (a.__path ? a.__path : a)).join("/"); }
export function collection(db, ...p) { return { __path: path(p), __coll: true }; }
export function doc(a, ...p) { if (a && a.__coll && p.length === 0) return { __path: a.__path + "/" + rnd() }; return { __path: path([a, ...p]) }; }
export function query(c, ...cons) { return { ...c, cons: cons.filter(Boolean) }; }
export function where(f, op, v) { return { f, op, v }; }
export function orderBy() { return null; } export function limit() { return null; }
export const Timestamp = { fromMillis: (m) => ({ seconds: m / 1000 }) };
export function serverTimestamp() { return { seconds: Math.floor(Date.now() / 1000) }; }
const snapDoc = (p) => ({ id: p.split("/").pop(), exists: () => p in store, data: () => store[p], ref: { __path: p } });
function list(q) {
  const base = q.__path, depth = base.split("/").length + 1;
  return Object.keys(store).filter((k) => k.startsWith(base + "/") && k.split("/").length === depth)
    .filter((k) => (q.cons || []).every((c) => c.op !== "==" || store[k][c.f] === c.v)).map(snapDoc);
}
export async function getDocs(q) { const d = list(q); return { size: d.length, docs: d }; }
export async function getDoc(r) { return snapDoc(r.__path); }
const listeners = [];
const fire = () => listeners.forEach(([q, cb]) => cb({ docs: list(q) }));
export async function setDoc(r, v, o) { window.__writes.push(["set", r.__path, v]); store[r.__path] = o && o.merge ? { ...(store[r.__path] || {}), ...v } : v; fire(); }
export async function updateDoc(r, v) { window.__writes.push(["update", r.__path, v]); store[r.__path] = { ...(store[r.__path] || {}), ...v }; fire(); }
export async function addDoc(c, v) { const p = c.__path + "/" + rnd(); window.__writes.push(["add", p, v]); store[p] = v; fire(); return { id: p.split("/").pop() }; }
export async function deleteDoc(r) { window.__writes.push(["delete", r.__path]); delete store[r.__path]; fire(); }
export function writeBatch() { const ops = []; return { set: (r, v) => ops.push(() => setDoc(r, v)), update: (r, v) => ops.push(() => updateDoc(r, v)), commit: async () => { if (window.__failBatch) throw Object.assign(new Error("x"), { code: window.__failBatch }); for (const o of ops) await o(); } }; }
export function onSnapshot(q, cb) { listeners.push([q, cb]); setTimeout(() => cb({ docs: list(q) }), 0); return () => {}; }
