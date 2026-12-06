import assert from 'node:assert/strict';
import test from 'node:test';
import { inferenceOrigin, toolRoundTrip } from './probe.mjs';

test('a separate host-initiated call supplies the local result and original call ID', async () => {
  const queries = [];
  await toolRoundTrip('fixture', async request => {
    queries.push(request);
    if (queries.length === 1) return { choices: [{ finish_reason: 'tool_calls', message: {
      tool_calls: [{ id: 'call-42', type: 'function', function: { name: 'read_probe_value', arguments: '{}' } }],
    } }] };
    const result = request.messages.at(-1);
    assert.equal(result.tool_call_id, 'call-42');
    assert.equal(result.role, 'tool');
    assert.equal(request.messages.at(-2).tool_calls[0].id, 'call-42');
    assert.ok(!JSON.stringify(queries[0]).includes(result.content));
    return { choices: [{ finish_reason: 'stop', message: { content: result.content } }] };
  });
  assert.equal(queries.length, 2);
});

test('an unexpected tool stops the run before continuation', async () => {
  let count = 0;
  await assert.rejects(toolRoundTrip('fixture', async () => {
    count++;
    return { choices: [{ finish_reason: 'tool_calls', message: {
      tool_calls: [{ id: 'bad', type: 'function', function: { name: 'unexpected', arguments: '{}' } }],
    } }] };
  }), /expected tool call/);
  assert.equal(count, 1);
});

test('bearer destination must be an HTTPS Copilot origin', () => {
  assert.equal(inferenceOrigin('https://api.individual.githubcopilot.com'), 'https://api.individual.githubcopilot.com');
  for (const url of ['https://api.githubcopilot.com.example.com', 'http://api.githubcopilot.com',
    'https://api.githubcopilot.com@other.example']) assert.throws(() => inferenceOrigin(url));
});
