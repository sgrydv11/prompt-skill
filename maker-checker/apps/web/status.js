export function statusLabel(health) {
  return health.status === 'ok' ? 'Operational' : 'Unavailable';
}
