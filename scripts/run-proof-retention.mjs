import { setTimeout as delay } from 'node:timers/promises';

const retryDelays = [5_000, 30_000];

function log(event, details = {}, output = console.log) {
  output(JSON.stringify({ event, time: new Date().toISOString(), ...details }));
}

function retentionEndpoint(origin) {
  const url = new URL(origin);
  const local = ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname);
  if (
    (url.protocol !== 'https:' && !(local && url.protocol === 'http:')) ||
    url.username || url.password || url.pathname !== '/' || url.search || url.hash
  ) {
    throw new Error('Invalid origin');
  }
  return new URL('/api/internal/proof-retention', url);
}

async function run() {
  const secret = process.env.PROOF_RETENTION_SECRET;
  if (!secret || !/^[A-Za-z0-9_-]{32,}$/.test(secret)) {
    log('proof_retention_failed', { reason: 'invalid_secret' }, console.error);
    return 1;
  }

  let endpoint;
  try {
    endpoint = retentionEndpoint(process.env.PROOF_RETENTION_ORIGIN);
  } catch {
    log('proof_retention_failed', { reason: 'invalid_origin' }, console.error);
    return 1;
  }

  const maxAttempts = retryDelays.length + 1;
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    let details = { attempt, reason: 'request_failed' };
    let retryable = true;
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { Authorization: `Bearer ${secret}` },
        redirect: 'manual',
        signal: AbortSignal.timeout(120_000),
      });
      if (response.status === 200) {
        const { deleted, failed } = await response.json();
        if (Number.isSafeInteger(deleted) && deleted >= 0 && failed === 0) {
          log('proof_retention_succeeded', { attempt, deleted });
          return 0;
        }
        details = { attempt, reason: 'invalid_response' };
      } else {
        await response.body?.cancel();
        details = { attempt, reason: 'http_error', status: response.status };
        retryable = response.status >= 500 || [408, 429].includes(response.status);
      }
    } catch {
      // Network errors and timeouts can be retried safely.
    }

    if (!retryable || attempt === maxAttempts) {
      log('proof_retention_failed', details, console.error);
      return 1;
    }
    log('proof_retention_retry', details, console.warn);
    await delay(retryDelays[attempt - 1]);
  }

  return 1;
}

process.exitCode = await run();
