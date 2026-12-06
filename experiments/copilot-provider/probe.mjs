import { randomUUID } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';
import { parseArgs } from 'node:util';
import { pathToFileURL } from 'node:url';

const usage = 'node experiments/copilot-provider/probe.mjs --client-id YOUR_APP_ID [--model MODEL_ID]';

async function request(stage, url, { body, authorization } = {}) {
  const headers = { Accept: 'application/json', 'User-Agent': 'Propio-Copilot-Probe/0.1' };
  if (authorization) headers.Authorization = authorization;
  if (body) headers['Content-Type'] = 'application/json';
  let response;
  try {
    response = await fetch(url, {
      method: body ? 'POST' : 'GET', headers, body: JSON.stringify(body),
      redirect: 'error', signal: AbortSignal.timeout(60_000),
    });
  } catch {
    throw new Error(stage + ' failed before receiving an HTTP response');
  }
  const id = response.headers.get('x-github-request-id');
  console.error(stage, 'HTTP', response.status, id ? 'request ID ' + id : '');
  if (!response.ok) throw new Error(stage + ' rejected the request');
  try { return await response.json(); }
  catch { throw new Error(stage + ' returned invalid JSON'); }
}

async function signIn(clientId) {
  const grant = await request('Device authorization', 'https://github.com/login/device/code', {
    body: { client_id: clientId },
  });
  if (!grant.device_code || !grant.user_code || !(grant.expires_in > 0))
    throw new Error('Device flow unavailable. Check the Propio app registration.');
  console.error('Open https://github.com/login/device and enter', grant.user_code,
    '\nConfirm the app shown is your Propio registration.');
  const deadline = Date.now() + grant.expires_in * 1000;
  let interval = Math.max(5, Number(grant.interval) || 5);
  while (Date.now() + interval * 1000 < deadline) {
    await sleep(interval * 1000);
    const result = await request('Device sign-in', 'https://github.com/login/oauth/access_token', {
      body: { client_id: clientId, device_code: grant.device_code,
        grant_type: 'urn:ietf:params:oauth:grant-type:device_code' },
    });
    if (result.access_token) return result.access_token;
    if (result.error === 'slow_down') interval += 5;
    else if (result.error !== 'authorization_pending') throw new Error('Device sign-in denied or expired');
  }
  throw new Error('Device code expired');
}

export function inferenceOrigin(endpoint = 'https://api.githubcopilot.com') {
  const url = new URL(endpoint);
  if (url.protocol !== 'https:' || url.username || url.password || url.port ||
      !(url.hostname === 'githubcopilot.com' || url.hostname.endsWith('.githubcopilot.com')))
    throw new Error('Unexpected inference host in token exchange');
  return url.origin;
}

export async function toolRoundTrip(model, complete) {
  const name = 'read_probe_value';
  const messages = [{ role: 'user', content: 'Call read_probe_value once, then reply with only the value it returned.' }];
  const tools = [{ type: 'function', function: { name, description: 'Read one local test value.',
    parameters: { type: 'object', properties: {}, additionalProperties: false } } }];
  const first = await complete({ model, messages, tools, tool_choice: { type: 'function', function: { name } } });
  const choice = first.choices?.[0];
  const calls = choice?.message?.tool_calls;
  if (choice?.finish_reason !== 'tool_calls' || calls?.length !== 1 ||
      !calls[0].id || calls[0].type !== 'function' || calls[0].function?.name !== name ||
      JSON.stringify(JSON.parse(calls[0].function.arguments)) !== '{}')
    throw new Error('First response did not return the expected tool call');
  // Generate the result after the first response so the model can only learn it from our continuation.
  const value = randomUUID();
  const second = await complete({ model, tools, tool_choice: 'none', messages: [
    ...messages, { role: 'assistant', content: choice.message.content ?? null, tool_calls: calls },
    { role: 'tool', tool_call_id: calls[0].id, content: value },
  ] });
  const answer = second.choices?.[0];
  if (answer?.finish_reason !== 'stop' || answer.message?.content?.trim() !== value)
    throw new Error('Continuation did not return the host-generated value');
}

async function main() {
  const { values } = parseArgs({ options: { 'client-id': { type: 'string' }, model: { type: 'string' }, help: { type: 'boolean' } } });
  if (values.help) return console.log(usage);
  if (!values['client-id']) throw new Error(usage);
  const oauth = await signIn(values['client-id']);
  const exchange = await request('Copilot token exchange', 'https://api.github.com/copilot_internal/v2/token',
    { authorization: 'token ' + oauth });
  if (!exchange.token) throw new Error('Exchange returned no inference token');
  const origin = inferenceOrigin(exchange.endpoints?.api);
  const authorization = 'Bearer ' + exchange.token;
  const catalog = await request('Model catalog', origin + '/models', { authorization });
  if (!Array.isArray(catalog.data)) throw new Error('Unrecognized model catalog');
  console.log('Advertised Chat Completions candidates (tool support varies):');
  const candidates = catalog.data.filter(m => !m.supported_endpoints || m.supported_endpoints.includes('/chat/completions'));
  console.log(candidates.map(m => m.id).join('\n'));
  if (!values.model) return;
  if (!candidates.some(m => m.id === values.model)) throw new Error('Requested model is not a catalog candidate');
  await toolRoundTrip(values.model, body => request('Model request', origin + '/chat/completions', { authorization, body }));
  console.log('PASS: the host received a tool request and supplied its result on a separate model call.');
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url)
  main().catch(error => { console.error(error.message); process.exitCode = 1; });
