import assert from 'node:assert/strict';
import { test } from 'node:test';
import { statusLabel } from './status.js';

test('renders the service status', () => {
  assert.equal(statusLabel({ status: 'ok' }), 'Operational');
  assert.equal(statusLabel({ status: 'down' }), 'Unavailable');
});
