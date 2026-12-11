import { jsonResponse } from '../http/response.js';

export function healthResponse() {
  return jsonResponse({ status: 'ok' });
}
