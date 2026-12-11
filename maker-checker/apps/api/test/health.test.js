import assert from 'node:assert/strict';
import { test } from 'node:test';
import { routeRequest } from '../router.js';

test('GET /health keeps the JSON response contract', () => {
  const response = routeRequest('/health');
  assert.equal(response.status, 200);
  assert.equal(response.headers['content-type'], 'application/json');
  assert.equal(JSON.parse(response.body).status, 'ok');
});
