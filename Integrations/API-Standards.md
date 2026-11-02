---
title: API Standards
created: 2026-11-02
type: system
status: active
tags:
  - system
  - integrations
  - api
  - security
---

# API Standards

## TL;DR
- External HTTP is server-only, HTTPS-only, one Service per integration, every call in `pcall`.
- Respect 500 req/min; retry only idempotent calls on 429/5xx, max 3 with backoff.
- Use `RequestAsync` and check `StatusCode`; never block saves on external APIs.

Protocol rules for every external HTTP call (`HttpService`). Applies alongside [[System/Security-Standards]] and [[System/Tech-Stack]].

## 1. General Rules
1. **Server only.** `HttpService` calls live in `src/server` Services. Clients never call external APIs; they go through a validated RemoteFunction/RemoteEvent ([[System/Security-Standards]]).
2. **HTTPS only.** Reject any `http://` URL. Base URLs are constants in the owning Service, never built from client input.
3. **One Service per integration** (e.g. `AnalyticsService`), following [[System/Luau-Architecture]]. Other modules call its typed methods, never `HttpService` directly.
4. **Wrap every request in `pcall`.** `RequestAsync` throws on network failure; a failed call must never break the caller.
5. **Respect limits.** Roblox allows 500 HTTP requests/min per server. Batch, cache, and queue; never call per-frame or per-player-input.
6. **Timeouts and retries.** Retry only idempotent requests (GET, PUT, DELETE) on 429/5xx, max 3 attempts with exponential backoff (`task.wait(2^n)` + jitter). Honour `Retry-After`.
7. **Never yield critical paths** (`PlayerRemoving`, `BindToClose` save) on external APIs.

## 2. REST
- Use `HttpService:RequestAsync` with an explicit `Method`; avoid `GetAsync`/`PostAsync` (no status code).
- Check `Success` and `StatusCode`: `2xx` ok · `4xx` don't retry (except 429) · `5xx` retry per §1.6.
- Bodies are JSON: `Content-Type: application/json`, encoded with `HttpService:JSONEncode`.
- Version endpoints explicitly (`/v1/...`); pin the version in a constant.

## 3. GraphQL
- Single `POST` to the endpoint with `{ query, variables }`. **Never interpolate values into the query string**; always pass `variables`.
- Queries are static constants; request only the fields used.
- A `200` can still fail: always check the `errors` array before reading `data`.
- Treat `data` as partial when `errors` is present; never assume a field exists.

## 4. Payload Validation
1. **Decode safely:** `pcall(HttpService.JSONDecode, HttpService, body)`; a decode failure is a failed request.
2. **Validate shape before use** with a typed validator per response: check `typeof` of every field, ranges, string lengths, and array sizes. Unknown fields are ignored.
3. Convert validated data into a typed Luau table (`export type`); never pass raw decoded tables around.
4. **Outgoing payloads:** send only needed fields; never include other players' data or anything not allowed by Roblox ToS/privacy rules.
5. External data never directly grants currency, items, or progression without server-side checks ([[System/Security-Standards]]).

## 5. Credential Handling
1. **Secrets go in Roblox Secrets Store** (Game Settings → Security → Secrets) and are read with `HttpService:GetSecret("Name")`. Never hardcode keys in scripts, attributes, `ReplicatedStorage`, or the vault.
2. Never commit secrets to git, place files, or notes. Use placeholders like `<API_KEY>` in docs.
3. Use the `Secret` object directly (`secret:AddPrefix("Bearer ")`); never `tostring` it, print it, or log it.
4. Restrict each secret's allowed domain in the Secrets Store to its API host.
5. Least privilege: separate keys per integration and per environment (dev/prod); rotate on any suspected leak and log it in [[State/Error-Resolution-Log]].
6. Never send Roblox cookies, user tokens, or other players' identifiers to third parties.

## 6. Logging & Errors
- Log method, path (no query secrets), status and latency; never headers or bodies containing credentials.
- Surface a generic failure to players; keep detail server-side.

## 7. Checklist (new integration)
- [ ] Integration approved and listed in [[System/Tech-Stack]]
- [ ] Owning server Service created from the boilerplate
- [ ] Secret in Secrets Store, domain-restricted
- [ ] `pcall` + status checks + retries/backoff
- [ ] Typed response validator
- [ ] Rate limit budget estimated
- [ ] ADR logged if it's a major shift ([[Decisions/ADR-Template]])

## Related
- [[System/Security-Standards]] · [[System/Tech-Stack]] · [[System/Luau-Architecture]]

## LihFolk References
- [[HttpService and External APIs]]
- [[References/LihFolk/04 Data and Persistence/Open Cloud APIs|Open Cloud APIs]]
