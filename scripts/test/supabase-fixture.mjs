import { randomUUID } from "node:crypto";
import { createServer } from "node:http";
import { pathToFileURL } from "node:url";

export const fixtureKey = "local-fixture-service-role";
const host = "127.0.0.1";
const bucket = "/storage/v1/object/payment-proofs";
const limit = 5 * 1024 * 1024;
const now = () => new Date().toISOString();
const normalize = (code) => code.toUpperCase().replace(/[ -]/g, "");
const tables = {
  products: [
    { id: randomUUID(), site: "statistika", slug: "paket-statistika", name: "Paket Statistika (Kalkulus I, Aljabar Linier, MSP)", code_prefix: "ST", price_idr: 2000, is_active: true },
    { id: randomUUID(), site: "umum", slug: "paket-umum", name: "Paket Mata Kuliah Umum", code_prefix: "UM", price_idr: 2000, is_active: true },
  ],
  orders: [],
  licenses: [],
  license_devices: [],
  rate_events: [],
};
const proofs = new Map();
const storageBuckets = new Map(); // bucket -> Map(path -> body string)
const signedProofs = new Map();

class FixtureError extends Error {
  constructor(status, code, message) {
    super(message);
    this.status = status;
    this.code = code;
  }
}

function fail(message) {
  throw new FixtureError(400, "P0001", message);
}

function duplicate(constraint) {
  throw new FixtureError(409, "23505", 'duplicate key value violates unique constraint "' + constraint + '"');
}

function validateDeviceLimit(values) {
  if (Object.hasOwn(values, "max_devices") && values.max_devices !== 2) {
    throw new FixtureError(400, "23514", 'new row violates check constraint "licenses_max_devices_check"');
  }
}

function insertLicense(values) {
  validateDeviceLimit(values);
  if (tables.licenses.some((row) => row.code === values.code)) duplicate("licenses_code_key");
  if (tables.licenses.some((row) => normalize(row.code) === normalize(values.code))) {
    duplicate("licenses_normalized_code_idx");
  }
  if (values.order_id && tables.licenses.some((row) => row.order_id === values.order_id)) {
    duplicate("licenses_order_id_key");
  }
  const row = {
    id: randomUUID(), order_id: null, full_name: null, status: "active", max_devices: 2,
    device_binding_id: randomUUID(),
    expires_at: null, note: null, email_sent_at: null, resend_count: 0, created_at: now(), ...values,
  };
  tables.licenses.push(row);
  return row;
}

const procedures = {
  admin_order_stats({ p_product_id }) {
    const rows = tables.orders.filter((row) => row.product_id === p_product_id);
    const approved = rows.filter((row) => row.status === "approved");
    const cutoff = Date.now() - 7 * 86400_000;
    return {
      pending: rows.filter((row) => row.status === "pending").length,
      approved: approved.length,
      rejected: rows.filter((row) => row.status === "rejected").length,
      revenue: approved.reduce((sum, row) => sum + row.amount_idr, 0),
      recentBuyers: new Set(approved.filter((row) => Date.parse(row.reviewed_at) >= cutoff).map((row) => row.email)).size,
    };
  },
  take_rate_event({ p_kind: kind, p_key: key, p_limit: quota, p_window_seconds: seconds }) {
    if (!["order", "redeem", "admin_login", "resend", "status", "leaderboard", "leaderboard_ip"].includes(kind) ||
      !key || !Number.isInteger(quota) || quota < 1 || !Number.isInteger(seconds) || seconds < 1) {
      fail("invalid_rate_limit");
    }
    const cutoff = Date.now() - seconds * 1000;
    const sameKey = (row) => row.kind === kind && row.key === key;
    tables.rate_events = tables.rate_events.filter((row) => !sameKey(row) || Date.parse(row.created_at) > cutoff);
    if (tables.rate_events.filter(sameKey).length >= quota) return false;
    tables.rate_events.push({ id: randomUUID(), kind, key, created_at: now() });
    return true;
  },

  create_order(args) {
    const product = tables.products.find((row) => row.site === args.p_site);
    const email = args.p_email.trim().toLowerCase();
    const prior = tables.orders.find((row) => row.idempotency_key === args.p_idempotency_key);
    if (prior) {
      if (prior.product_id === product?.id && prior.email === email) return prior;
      fail("idempotency_conflict");
    }
    if (!product?.is_active) fail("product_unavailable");
    if (tables.orders.some((row) => row.product_id === product.id && row.email === email &&
      row.status === "pending" && Date.now() - Date.parse(row.created_at) < 600_000)) {
      fail("recent_pending_order");
    }
    if (tables.orders.some((row) => row.public_id === args.p_public_id)) duplicate("orders_public_id_key");
    if (args.p_proof_path && tables.orders.some((row) => row.proof_path === args.p_proof_path)) {
      duplicate("orders_proof_path_key");
    }
    const order = {
      id: randomUUID(), public_id: args.p_public_id, product_id: product.id, email,
      full_name: args.p_full_name, whatsapp: args.p_whatsapp, amount_idr: product.price_idr,
      proof_path: args.p_proof_path, idempotency_key: args.p_idempotency_key,
      status: "pending", reject_reason: null, payment_method: "manual_qris", transaction_reference: null,
      ip: args.p_ip, user_agent: args.p_user_agent, created_at: now(), reviewed_at: null,
    };
    tables.orders.push(order);
    return order;
  },

  approve_order(args) {
    const reference = args.p_transaction_reference?.trim().toUpperCase();
    if (!reference) fail("transaction_reference_required");
    const order = tables.orders.find((row) => row.id === args.p_order_id && row.status === "pending");
    if (!order) fail("order_not_pending");
    if (tables.orders.some((row) => row.transaction_reference === reference)) {
      duplicate("orders_transaction_reference_key");
    }
    const license = insertLicense({
      order_id: order.id, product_id: order.product_id, email: order.email,
      full_name: order.full_name, code: args.p_code,
    });
    Object.assign(order, { status: "approved", reviewed_at: now(), transaction_reference: reference });
    return license;
  },

  redeem_license(args) {
    const product = tables.products.find((row) => row.site === args.p_site);
    const license = tables.licenses.find((row) => row.product_id === product?.id &&
      row.email.toLowerCase() === args.p_email.trim().toLowerCase() &&
      normalize(row.code) === normalize(args.p_code));
    if (!license || license.status !== "active" || (license.expires_at && Date.parse(license.expires_at) <= Date.now())) {
      fail("invalid_license");
    }
    const existing = tables.license_devices.find((row) =>
      row.license_id === license.id && row.device_id === args.p_device_id);
    const values = { last_seen: now(), user_agent: args.p_user_agent };
    if (existing) {
      Object.assign(existing, values);
    } else if (tables.license_devices.filter((row) => row.license_id === license.id).length >= license.max_devices) {
      fail("device_limit");
    } else {
      tables.license_devices.push({
        id: randomUUID(), license_id: license.id, device_id: args.p_device_id, first_seen: now(), ...values,
      });
    }
    return license;
  },

  reset_license_devices(args) {
    const product = tables.products.find((row) => row.site === args.p_site);
    const license = tables.licenses.find((row) => row.id === args.p_license_id && row.product_id === product?.id);
    if (!license) return false;
    license.device_binding_id = randomUUID();
    tables.license_devices = tables.license_devices.filter((row) => row.license_id !== args.p_license_id);
    return true;
  },
};

function unquote(value) {
  return value.startsWith('"') && value.endsWith('"') ? value.slice(1, -1).replace(/\\(.)/g, "$1") : value;
}

function matches(value, expression, logical = false) {
  const dot = expression.indexOf(".");
  const operator = expression.slice(0, dot);
  const raw = expression.slice(dot + 1);
  const argument = logical ? unquote(raw) : raw;
  const text = String(value);
  switch (operator) {
    case "eq": return value != null && text === argument;
    case "ilike": return value != null && text.toLowerCase().includes(argument.replace(/^[*%]|[*%]$/g, "").toLowerCase());
    case "neq": return value != null && text !== argument;
    case "gt": return value != null && text > argument;
    case "gte": return value != null && text >= argument;
    case "lt": return value != null && text < argument;
    case "lte": return value != null && text <= argument;
    case "is": return text === argument;
    case "not": return !matches(value, raw, logical);
    case "in": return value != null && raw.slice(1, -1).split(",").map(unquote).includes(text);
    default: throw new FixtureError(400, "PGRST100", "Unsupported fixture filter " + expression);
  }
}

function orderRows(rows, criteria) {
  if (!criteria) return rows;
  const columns = criteria.split(",").map((part) => part.split("."));
  return rows.sort((left, right) => {
    for (const [column, direction = "asc"] of columns) {
      if (left[column] === right[column]) continue;
      const comparison = left[column] == null || left[column] > right[column] ? 1 : -1;
      return direction === "desc" ? -comparison : comparison;
    }
    return 0;
  });
}

async function restful(request, table, params) {
  if (!Object.hasOwn(tables, table)) throw new FixtureError(404, "42P01", "Unknown fixture table");
  const filter = (row) => [...params].every(([column, expression]) => {
    if (["select", "order", "limit", "offset"].includes(column)) return true;
    if (column !== "or") return matches(row[column], expression);
    return expression.slice(1, -1).split(",").some((part) => {
      const dot = part.indexOf(".");
      return matches(row[part.slice(0, dot)], part.slice(dot + 1), true);
    });
  });
  const represent = (rows) => {
    const select = params.get("select");
    if (!select || select === "*") return rows;
    if (table === "license_devices" && select === "licenses!inner(status,expires_at,device_binding_id,products!inner(slug,is_active))") {
      return rows.flatMap(({ license_id }) => {
        const license = tables.licenses.find(({ id }) => id === license_id);
        const product = tables.products.find(({ id }) => id === license?.product_id);
        if (!license || !product) return [];
        return [{ licenses: {
          status: license.status, expires_at: license.expires_at, device_binding_id: license.device_binding_id,
          products: { slug: product.slug, is_active: product.is_active },
        } }];
      });
    }
    return rows.map((row) => Object.fromEntries(select.split(",").map((column) => [column, row[column]])));
  };
  const sendRows = (rows, status = 200) => request.headers.get("prefer")?.includes("return=representation")
    ? Response.json(represent(rows), { status }) : new Response(null, { status: 204 });

  switch (request.method) {
    case "GET": {
      const rows = orderRows(tables[table].filter(filter), params.get("order"));
      const offset = Number(params.get("offset") ?? 0);
      const size = Number(params.get("limit") ?? rows.length);
      const result = rows.slice(offset, offset + size);
      const range = result.length ? offset + "-" + (offset + result.length - 1) : "*";
      const headers = request.headers.get("prefer")?.includes("count=exact")
        ? { "content-range": range + "/" + rows.length } : undefined;
      return Response.json(represent(result), { headers });
    }
    case "POST":
      if (table === "licenses") return sendRows([insertLicense(await request.json())], 201);
      break;
    case "PATCH": {
      const values = await request.json();
      const rows = tables[table].filter(filter);
      if (table === "licenses" && rows.length) validateDeviceLimit(values);
      for (const row of rows) Object.assign(row, values);
      return sendRows(rows);
    }
    case "DELETE": {
      const rows = tables[table].filter(filter);
      tables[table] = tables[table].filter((row) => !rows.includes(row));
      return sendRows(rows);
    }
  }
  throw new FixtureError(405, "fixture_unsupported_method", "Unsupported fixture table method");
}

async function storage(request, pathname) {
  const path = decodeURIComponent(pathname.slice(bucket.length + 1));
  if (request.method === "POST" && path) {
    if (request.headers.get("content-type") !== "image/webp") {
      throw new FixtureError(400, "InvalidMimeType", "Expected image/webp");
    }
    const image = await request.arrayBuffer();
    if (image.byteLength > limit) throw new FixtureError(413, "PayloadTooLarge", "Maximum proof size is 5 MiB");
    if (proofs.has(path)) throw new FixtureError(409, "Duplicate", "Object already exists");
    proofs.set(path, image);
    return Response.json({ Key: "payment-proofs/" + path });
  }
  if (request.method === "GET" && path) {
    const image = proofs.get(path);
    if (!image) throw new FixtureError(404, "NoSuchKey", "Proof does not exist");
    return new Response(image, { headers: { "content-type": "image/webp", "content-length": String(image.byteLength) } });
  }
  if (request.method === "DELETE" && !path) {
    const { prefixes } = await request.json();
    return Response.json(prefixes.filter((path) => proofs.delete(path)).map((name) => ({ name })));
  }
  throw new FixtureError(405, "fixture_unsupported_method", "Unsupported fixture Storage method");
}

export async function fixtureFetch(input, init) {
  const request = new Request(input, init);
  const response = await fixtureResponse(request);
  Object.defineProperty(response, "url", { value: request.url });
  return response;
}

async function fixtureResponse(request) {
  try {
    const { pathname, searchParams } = new URL(request.url);
    const signPrefix = "/storage/v1/object/sign/payment-proofs/";
    if (request.method === "GET" && pathname.startsWith(signPrefix)) {
      const entry = signedProofs.get(searchParams.get("token"));
      const path = decodeURIComponent(pathname.slice(signPrefix.length));
      if (!entry || entry.path !== path || entry.expires <= Date.now()) throw new FixtureError(403, "InvalidToken", "Invalid fixture proof token");
      return await storage(request, bucket + "/" + encodeURIComponent(path));
    }
    if (request.headers.get("apikey") !== fixtureKey || request.headers.get("authorization") !== "Bearer " + fixtureKey) {
      throw new FixtureError(401, "42501", "The fixture requires its test-only service key");
    }
    if (request.method === "POST" && pathname.startsWith(signPrefix)) {
      const path = decodeURIComponent(pathname.slice(signPrefix.length));
      if (!proofs.has(path)) throw new FixtureError(404, "NoSuchKey", "Proof does not exist");
      const { expiresIn } = await request.json();
      const token = randomUUID();
      signedProofs.set(token, { path, expires: Date.now() + Number(expiresIn) * 1000 });
      return Response.json({ signedURL: pathname.slice("/storage/v1".length) + "?token=" + token });
    }
    if (pathname === bucket || pathname.startsWith(bucket + "/")) return await storage(request, pathname);
    const bucketMatch = /^\/storage\/v1\/bucket(?:\/([a-z0-9-]+))?$/.exec(pathname);
    if (bucketMatch) {
      if (request.method === "POST") {
        const body = await request.json();
        const name = body.id ?? body.name;
        if (!storageBuckets.has(name)) storageBuckets.set(name, new Map());
        return Response.json({ name });
      }
      const name = bucketMatch[1];
      if (!storageBuckets.has(name)) {
        return Response.json({ statusCode: "404", error: "Bucket not found", message: "Bucket not found", code: "NoSuchBucket" }, { status: 404 });
      }
      return Response.json({ id: name, name, public: false });
    }
    const listMatch = /^\/storage\/v1\/object\/list\/([a-z0-9-]+)$/.exec(pathname);
    if (listMatch && request.method === "POST") {
      const body = await request.json();
      const objects = storageBuckets.get(listMatch[1]) ?? new Map();
      const prefix = body.prefix ? body.prefix + "/" : "";
      const names = [...objects.keys()]
        .filter((key) => key.startsWith(prefix) && !key.slice(prefix.length).includes("/"))
        .map((key) => key.slice(prefix.length)).sort();
      const offset = body.offset ?? 0;
      return Response.json(names.slice(offset, offset + (body.limit ?? 100)).map((name) => ({ name })));
    }
    const objectMatch = /^\/storage\/v1\/object\/(?:authenticated\/)?([a-z0-9-]+)\/(.+)$/.exec(pathname);
    if (objectMatch) {
      const [, name, key] = objectMatch;
      if (!storageBuckets.has(name)) storageBuckets.set(name, new Map());
      const objects = storageBuckets.get(name);
      if (request.method === "GET") {
        if (!objects.has(key)) {
          return Response.json({ statusCode: "404", error: "Object not found", message: "Object not found", code: "NoSuchKey" }, { status: 404 });
        }
        return new Response(objects.get(key), { headers: { "content-type": "application/json" } });
      }
      if (request.method === "POST" || request.method === "PUT") {
        if (objects.has(key) && request.headers.get("x-upsert") !== "true") {
          return Response.json({ statusCode: "409", error: "Duplicate", message: "The resource already exists", code: "Duplicate" }, { status: 409 });
        }
        objects.set(key, await request.text());
        return Response.json({ Key: name + "/" + key });
      }
    }
    if (pathname.startsWith("/rest/v1/rpc/") && request.method === "POST") {
      const name = pathname.slice("/rest/v1/rpc/".length);
      if (!Object.hasOwn(procedures, name)) throw new FixtureError(404, "PGRST202", "Unsupported fixture RPC " + name);
      return Response.json(procedures[name](await request.json()));
    }
    if (pathname.startsWith("/rest/v1/")) {
      return await restful(request, pathname.slice("/rest/v1/".length), searchParams);
    }
    throw new FixtureError(404, "fixture_not_found", "Unknown fixture route");
  } catch (error) {
    if (error instanceof FixtureError) return Response.json({ code: error.code, message: error.message }, { status: error.status });
    console.error(error);
    return Response.json({ code: "fixture_error", message: "Fixture request failed" }, { status: 500 });
  }
}

export function createFixtureServer() {
  return createServer(async (request, outgoing) => {
    const chunks = [];
    let size = 0;
    for await (const chunk of request) {
      size += chunk.length;
      if (size > limit) {
        outgoing.writeHead(413).end();
        return;
      }
      chunks.push(chunk);
    }
    const response = await fixtureFetch(new URL(request.url, "http://" + host), {
      method: request.method,
      headers: request.headers,
      body: chunks.length ? Buffer.concat(chunks) : undefined,
    });
    outgoing.writeHead(response.status, Object.fromEntries(response.headers));
    outgoing.end(Buffer.from(await response.arrayBuffer()));
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const port = Number(process.env.PORT ?? 54329);
  const server = createFixtureServer();
  server.listen(port, host, () => console.log("Local Supabase fixture listening on http://" + host + ":" + server.address().port));
}
