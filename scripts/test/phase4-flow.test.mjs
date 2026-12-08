import "next/dist/server/node-environment-baseline.js";
import assert from "node:assert/strict";
import { createHmac, randomUUID } from "node:crypto";
import { readFile } from "node:fs/promises";
import test from "node:test";
import { NextRequest } from "next/server.js";
import { workAsyncStorage } from "next/dist/server/app-render/work-async-storage.external.js";
import { workUnitAsyncStorage } from "next/dist/server/app-render/work-unit-async-storage.external.js";
import { fixtureFetch, fixtureKey } from "./supabase-fixture.mjs";

// Run with node --conditions=react-server --import tsx --test scripts/test/phase4-flow.test.mjs.
const origin = "http://portal.test";
const database = "http://supabase.test";
const password = "local-test-admin";
const accessSecret = "local-test-access-secret-32-characters";
const premium = "/belajar/kalkulus/materi/07-aplikasi-integral/luas-antara-dua-kurva";

function request(path, { json, cookies, method = "GET", body } = {}) {
  const headers = new Headers({ origin });
  if (cookies) headers.set("cookie", cookies);
  if (json) headers.set("content-type", "application/json");
  return new NextRequest(origin + path, { method, headers, body: json ? JSON.stringify(json) : body });
}

async function result(response, expected) {
  const body = await response.json();
  assert.equal(response.status, expected, JSON.stringify(body));
  return body;
}

function cookieHeader(response, names) {
  const relevant = response.headers.getSetCookie().filter((cookie) =>
    names.includes(cookie.slice(0, cookie.indexOf("="))));
  assert.equal(relevant.length, names.length);
  for (const cookie of relevant) {
    assert.match(cookie, /; HttpOnly/i);
    assert.match(cookie, /; Secure/i);
    assert.match(cookie, /; SameSite=Lax/i);
  }
  return relevant.map((cookie) => cookie.split(";", 1)[0]).join("; ");
}

function oldAccessCookie(cookies) {
  const [token, device] = cookies.split("; ").sort();
  const [header, payload] = token.slice("akses=".length).split(".");
  const claims = JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
  claims.iat -= 2 * 86400;
  claims.exp -= 2 * 86400;
  const value = header + "." + Buffer.from(JSON.stringify(claims)).toString("base64url");
  const signature = createHmac("sha256", accessSecret).update(value).digest("base64url");
  return "akses=" + value + "." + signature + "; " + device;
}

async function fixtureRows(query) {
  const response = await fixtureFetch(database + "/rest/v1/" + query, { headers: {
    apikey: fixtureKey, authorization: "Bearer " + fixtureKey,
  } });
  return result(response, 200);
}

function requestContext(req, run) {
  return workAsyncStorage.run({ route: req.nextUrl.pathname }, () =>
    workUnitAsyncStorage.run({ type: "request", phase: "render", cookies: req.cookies }, run));
}

function defineTestEnvironment(t) {
  const values = {
    SITE: "statistika", NODE_ENV: "production", NEXT_PUBLIC_SITE_URL: origin,
    SUPABASE_URL: database, SUPABASE_SERVICE_ROLE_KEY: fixtureKey,
    ACCESS_JWT_SECRET: accessSecret, ADMIN_PASSWORD: password,
    ADMIN_JWT_SECRET: "local-test-admin-secret-32-characters", EMAIL_MODE: "log",
    TELEGRAM_BOT_TOKEN: "", TELEGRAM_CHAT_ID: "", NEXT_PUBLIC_UMUM_URL: "http://umum.portal.test",
  };
  const prior = Object.fromEntries(Object.keys(values).map((key) => [key, process.env[key]]));
  Object.assign(process.env, values);
  t.after(() => {
    for (const [key, value] of Object.entries(prior)) {
      if (value === undefined) delete process.env[key];
      else process.env[key] = value;
    }
  });
  t.mock.method(globalThis, "fetch", (input, init) => {
    assert.equal(new URL(input).origin, database);
    return fixtureFetch(input, init);
  });
}

test("manual purchase, approval, redemption, and revocation", async (t) => {
  defineTestEnvironment(t);
  const [{ POST: purchase }, { POST: login }, { POST: lookup }, { POST: redeem }, { proxy }, { GET: asset }] = await Promise.all([
    import("../../src/app/api/orders/route.ts"),
    import("../../src/app/api/admin/login/route.ts"),
    import("../../src/app/api/orders/status/route.ts"),
    import("../../src/app/api/redeem/route.ts"),
    import("../../src/proxy.ts"),
    import("../../src/app/materi-berbayar/[...path]/route.ts"),
  ]);
  const email = "flow_" + randomUUID() + "+receipt@example.test";
  const visit = (path, cookies) => proxy(request(path, { cookies }));
  const post = (handler, path, json, cookies, params) => {
    const req = request(path, { method: "POST", json, cookies });
    return requestContext(req, () => handler(req, { params: Promise.resolve(params) }));
  };

  const guest = await visit(premium);
  assert.equal(guest.status, 307);
  assert.equal(new URL(guest.headers.get("location")).pathname, "/masuk");
  await result(await visit("/api/search?query=integral"), 401);
  const assetRequest = request("/materi-berbayar/fixture.png");
  await result(await requestContext(assetRequest, () => asset(assetRequest, {
    params: Promise.resolve({ path: ["fixture.png"] }),
  })), 401);

  const form = new FormData();
  form.set("fullName", "Pembeli Uji Portal");
  form.set("email", email);
  form.set("terms", "true");
  form.set("idempotencyKey", randomUUID());
  const png = await readFile(new URL("../../public/materi/msp/bentuk-tlp.png", import.meta.url));
  form.set("proof", new File([png], "bukti-uji.png", { type: "image/png" }));
  const submit = () => purchase(request("/api/orders", { method: "POST", body: form }));
  const receipt = await result(await submit(), 201);
  const { publicId } = receipt;
  assert.equal(receipt.email, email);
  assert.match(publicId, /^ORD-/);
  assert.equal((await result(await submit(), 200)).publicId, publicId);
  const status = () => post(lookup, "/api/orders/status", { publicId, email: receipt.email });
  assert.equal((await result(await status(), 200)).status, "pending");
  const manualLookup = { publicId: ` ${publicId.toLowerCase()} `, email: ` ${receipt.email.toUpperCase()} ` };
  assert.equal((await result(await post(lookup, "/api/orders/status", manualLookup), 200)).publicId, publicId);
  await result(await post(lookup, "/api/orders/status", { publicId, email: "wrong@example.test" }), 404);
  const [order] = await fixtureRows("orders?public_id=eq." + publicId);
  assert.match(order.proof_path, /\.webp$/);
  const stored = await fixtureFetch(database + "/storage/v1/object/payment-proofs/" + order.proof_path, {
    headers: { apikey: fixtureKey, authorization: "Bearer " + fixtureKey },
  });
  assert.equal(stored.status, 200);
  assert.equal(stored.headers.get("content-type"), "image/webp");
  assert.ok((await stored.arrayBuffer()).byteLength > 0);

  const loggedIn = await post(login, "/api/admin/login", { password });
  const admin = cookieHeader(loggedIn, ["admin"]);
  await result(loggedIn, 200);
  const { GET: dashboard } = await import("../../src/app/api/admin/dashboard/route.ts");
  const dashboardTab = async (query) => {
    const req = request("/api/admin/dashboard?" + query, { cookies: admin });
    return result(await requestContext(req, () => dashboard(req)), 200);
  };
  const pending = await dashboardTab("tab=pending");
  assert.equal(pending.pendingCount, 1);
  assert.equal(pending.orders[0].public_id, publicId);
  const signedProof = await fixtureFetch(pending.orders[0].proofUrl);
  assert.equal(signedProof.status, 200);
  assert.equal(signedProof.headers.get("content-type"), "image/webp");
  const { POST: approve } = await import("../../src/app/api/admin/orders/[id]/approve/route.ts");
  const approval = "/api/admin/orders/" + order.id + "/approve";
  const details = { reference: "TEST-" + randomUUID() };
  await result(await post(approve, approval, details, undefined, { id: order.id }), 401);
  await result(await post(approve, approval, details, admin, { id: order.id }), 200);
  const approved = await result(await status(), 200);
  assert.equal(approved.status, "approved");
  assert.ok(approved.emailSentAt);
  assert.ok(!Object.hasOwn(approved, "code"));
  const [license] = await fixtureRows("licenses?order_id=eq." + order.id);

  await result(await post(approve, approval, details, admin, { id: order.id }), 409);
  const { POST: resend } = await import("../../src/app/api/orders/resend/route.ts");
  const { POST: adminResend } = await import("../../src/app/api/admin/licenses/[id]/resend/route.ts");
  const resendUrl = "/api/orders/resend";
  const adminResendUrl = "/api/admin/licenses/" + license.id + "/resend";
  const resendInput = { email, publicId };
  await result(await post(resend, resendUrl, { ...resendInput, email: "other@example.test" }), 404);
  await result(await post(adminResend, adminResendUrl, {}, undefined, { id: license.id }), 401);
  await result(await post(adminResend, adminResendUrl, {}, admin, { id: license.id }), 200);
  const resendResults = await Promise.all(
    Array.from({ length: 3 }, () => post(resend, resendUrl, resendInput)),
  );
  assert.deepEqual(resendResults.map((response) => response.status).sort(), [200, 200, 429]);
  for (const response of resendResults) assert.ok(!JSON.stringify(await response.json()).includes(license.code));
  const linked = await fixtureRows("licenses?order_id=eq." + order.id);
  assert.deepEqual(linked.map((row) => row.code), [license.code]);

  const { POST: manual } = await import("../../src/app/api/admin/licenses/manual/route.ts");
  const manualUrl = "/api/admin/licenses/manual";
  const manualDetails = { site: "umum", name: "Pembeli Tunai", email: "manual@example.test", note: "Tunai", sendEmail: true };
  await result(await post(manual, manualUrl, manualDetails), 401);
  const issued = await result(await post(manual, manualUrl, manualDetails, admin), 201);
  assert.equal(issued.emailSent, true);
  assert.match(issued.license.code, /^UM-/);
  const [manualRow] = await fixtureRows("licenses?code=eq." + issued.license.code);
  assert.equal(manualRow.max_devices, 2);
  assert.equal(license.max_devices, 2);
  assert.ok(manualRow.email_sent_at);
  assert.equal(manualRow.order_id, null);

  form.set("email", "rejected@example.test");
  form.set("idempotencyKey", randomUUID());
  const rejectedId = (await result(await submit(), 201)).publicId;
  const [toReject] = await fixtureRows("orders?public_id=eq." + rejectedId);
  const { POST: reject } = await import("../../src/app/api/admin/orders/[id]/reject/route.ts");
  const rejectUrl = "/api/admin/orders/" + toReject.id + "/reject";
  const rejectParams = { id: toReject.id };
  await result(await post(approve, rejectUrl, details, admin, rejectParams), 409);
  await result(await post(reject, rejectUrl, { reason: " " }, admin, rejectParams), 400);
  const reason = "Nominal tidak sesuai";
  assert.equal((await result(await post(reject, rejectUrl, { reason }, admin, rejectParams), 200)).emailSent, true);
  const rejected = await result(await post(lookup, "/api/orders/status", { email: "rejected@example.test", publicId: rejectedId }), 200);
  assert.equal(rejected.status, "rejected");
  assert.equal(rejected.rejectReason, reason);
  assert.deepEqual(await fixtureRows("licenses?order_id=eq." + toReject.id), []);
  const statistics = await dashboardTab("tab=stats");
  assert.deepEqual(statistics.stats, { pending: 0, approved: 1, rejected: 1, revenue: order.amount_idr, recentBuyers: 1 });
  const history = await dashboardTab("tab=history&q=" + publicId.toLowerCase());
  assert.deepEqual(history.orders.map((row) => row.id), [order.id]);
  const otherSite = await dashboardTab("tab=licenses&site=umum");
  assert.deepEqual(otherSite.licenses.map((row) => row.id), [manualRow.id]);

  const enter = (deviceId = randomUUID()) => post(redeem, "/api/redeem", { email, code: license.code, deviceId, next: premium });
  const candidates = [randomUUID(), randomUUID()];
  const responses = await Promise.all(candidates.map(enter));
  assert.deepEqual(responses.map((response) => response.status).sort(), [200, 200]);
  const [firstDevice, replacement] = candidates;
  const redeemed = responses[0];
  const secondAccess = cookieHeader(responses[1], ["akses", "did"]);
  assert.equal((await visit(premium, secondAccess)).headers.get("x-middleware-next"), "1");
  const access = cookieHeader(redeemed, ["akses", "did"]);
  assert.equal((await result(redeemed, 200)).next, premium);
  assert.equal((await visit(premium, access)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit("/api/search?query=integral", access)).headers.get("x-middleware-next"), "1");
  await result(await enter(firstDevice), 200);
  await result(await enter(replacement), 200);
  const third = await enter();
  assert.equal((await result(third, 409)).error.includes("dua perangkat"), true);

  const oldAccess = oldAccessCookie(access);
  const refreshed = await visit(premium, oldAccess);
  assert.equal(refreshed.headers.get("x-middleware-next"), "1", "an existing license refreshes");
  assert.match(refreshed.headers.get("set-cookie"), /^akses=/);
  const { POST: changeStatus } = await import("../../src/app/api/admin/licenses/[id]/status/route.ts");
  await result(await post(changeStatus, "/api/admin/licenses/" + license.id + "/status", { status: "revoked" }, admin, { id: license.id }), 200);
  const revoked = await visit(premium, access);
  assert.equal(revoked.status, 307);
  assert.equal(new URL(revoked.headers.get("location")).searchParams.get("alasan"), "dicabut");
  assert.match(revoked.headers.get("set-cookie"), /^akses=;.*Max-Age=0/i);
  await result(await enter(), 401);

  const { POST: updateLicense } = await import("../../src/app/api/admin/licenses/[id]/update/route.ts");
  const { POST: resetDevices } = await import("../../src/app/api/admin/licenses/[id]/reset-devices/route.ts");
  const licenseUrl = "/api/admin/licenses/" + license.id;
  const licenseParams = { id: license.id };
  const expiresAt = new Date(Date.now() + 86400_000).toISOString();
  const settings = { maxDevices: 2, expiresAt };
  await result(await post(updateLicense, licenseUrl + "/update", settings, undefined, licenseParams), 401);
  await result(await post(updateLicense, licenseUrl + "/update", { ...settings, maxDevices: 0 }, admin, licenseParams), 400);
  await result(await post(updateLicense, licenseUrl + "/update", { ...settings, maxDevices: 1 }, admin, licenseParams), 400);
  await result(await post(updateLicense, licenseUrl + "/update", { ...settings, maxDevices: 3 }, admin, licenseParams), 400);
  await result(await post(updateLicense, licenseUrl + "/update", settings, admin, licenseParams), 200);
  await result(await post(updateLicense, licenseUrl + "/update", { expiresAt }, admin, licenseParams), 200);
  await result(await post(resetDevices, licenseUrl + "/reset-devices", {}, admin, licenseParams), 200);
  await result(await post(changeStatus, licenseUrl + "/status", { status: "active" }, admin, licenseParams), 200);

  const licenseSearch = await dashboardTab("tab=licenses&q=" + license.code.replaceAll("-", "").toLowerCase());
  assert.equal(licenseSearch.licenses.length, 1);
  const [updatedLicense] = licenseSearch.licenses;
  assert.equal(updatedLicense.id, license.id);
  assert.equal(updatedLicense.max_devices, 2);
  assert.equal(updatedLicense.expires_at, expiresAt);
  assert.equal(updatedLicense.status, "active");
  assert.deepEqual(updatedLicense.devices, []);
  assert.equal((await visit(premium, access)).status, 307);
  const switched = await enter(replacement);
  const replacementAccess = cookieHeader(switched, ["akses", "did"]);
  await result(switched, 200);
  assert.equal((await visit(premium, replacementAccess)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit(premium, access)).status, 307);
  const rejoined = await enter(firstDevice);
  const rejoinedAccess = cookieHeader(rejoined, ["akses", "did"]);
  await result(rejoined, 200);
  assert.equal((await visit(premium, rejoinedAccess)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit(premium, replacementAccess)).headers.get("x-middleware-next"), "1");
  await result(await enter(), 409);

  await result(await post(resetDevices, licenseUrl + "/reset-devices", {}, admin, licenseParams), 200);
  const rebound = await enter(firstDevice);
  const reboundAccess = cookieHeader(rebound, ["akses", "did"]);
  await result(rebound, 200);
  assert.equal((await visit(premium, reboundAccess)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit(premium, access)).status, 307);
  assert.equal((await visit(premium, replacementAccess)).status, 307);
  assert.equal((await visit(premium, rejoinedAccess)).status, 307);
});
