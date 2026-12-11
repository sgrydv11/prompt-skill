import { healthResponse } from './routes/health.js';

export function routeRequest(pathname) {
  if (pathname === '/health') return healthResponse();
  return { status: 404 };
}
