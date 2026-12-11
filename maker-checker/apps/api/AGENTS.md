# API instructions

Routes MUST use `jsonResponse` from `apps/api/http/response.js` for JSON serialization. Keep API response tests in `apps/api/test`. Preserve the original status code and response headers unless the task asks to change them.
