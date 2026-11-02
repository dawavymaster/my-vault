---
title: Firewall Security
created: 2026-11-02
type: system
status: active
tags:
  - system
  - security
  - networking
---

# Firewall Security

## TL;DR
- Per-player token-bucket rate limit on every remote; backend rate limits, CORS, IP allow/blocklists.
- Egress/ingress filtering, database access rules, and an endpoint design checklist.

Network and application firewall rules for game remotes and any backend service or API we run. Cross-reference when designing network endpoints, database calls, or client-server communication ([[System/Engineering-Rules#23. Network Security Cross-Reference]]).

Scope: Roblox game servers have no configurable network firewall, so rules are applied in-game (application layer) and on any external backend (proxy, webhook receiver, analytics API).

## 1. Rate Limiting
### In-game remotes
1. **Every remote has a server-side rate limit** per player (token bucket), set in the handler's Service.
2. Defaults: action remotes 10/s (burst 20) · UI/query remotes 5/s · purchase/trade remotes 1/s · chat-like 2/s.
3. Over limit: drop the request, log `NET_102` at WARN ([[System/Error-Handling-Protocols]]). Repeated abuse (5× limit for 10 s): kick and flag.
4. Server-to-server: throttle `MessagingService` publishes (≤ 150 + 60 × players per min per server) and DataStore calls ([[System/Performance-Budgets#5. Database (DataStore / MemoryStore)]]).

### Backend services
- Per IP and per API key: 60 req/min default, 429 with `Retry-After` when exceeded.
- Stricter limits on auth and write endpoints (10 req/min).
- Global circuit breaker on upstream failures.

## 2. CORS Policy (backend services)
- Default **deny**. No `Access-Control-Allow-Origin: *` on any endpoint with auth or writes.
- Allowlist exact origins (our dashboards only); Roblox servers don't need CORS (server-to-server).
- Allowed methods/headers listed explicitly; `Access-Control-Allow-Credentials` only with an exact origin.
- Preflight cache ≤ 600 s.

## 3. IP Allowlisting / Blocklisting
- **Admin, deploy, and DB endpoints:** allowlist only (office/VPN/CI runner IPs); everything else denied.
- Roblox game server IPs are not stable: authenticate Roblox → backend calls with a **signed key/HMAC** from the Secrets Store, not IP allowlists.
- Blocklist: auto-block IPs exceeding limits 10× for 1 h; maintain a manual blocklist for known abusers. Entries reviewed monthly.
- In-game equivalent: ban list by `UserId` via the Ban API (`Players:BanAsync`), never by name.

## 4. Egress Filtering
- Game servers call **only allowlisted domains**, stored as server constants ([[Integrations/API-Standards]]); Secrets Store domain restrictions match the allowlist.
- No URLs built from player input (SSRF, [[System/Security-Policy]]).
- Backend: outbound traffic restricted to required hosts; no open outbound in production.

## 5. Ingress Filtering
- Backend: HTTPS only (TLS 1.2+), HSTS on; reject plain HTTP.
- Request size limit 1 MB (lower per endpoint); reject unknown content types.
- Validate auth before parsing bodies; validate payload schemas ([[Integrations/API-Standards#4. Payload Validation]]).
- Only ports 443 (and 22 from allowlisted IPs) open; databases never exposed publicly.
- In-game ingress = remotes: one `Remotes` folder, created by the server, no client-created remotes trusted ([[System/Security-Standards]]).

## 6. Database Access
- Databases reachable only from the backend's private network; no direct client or game-server DB access.
- Least-privilege DB users per service; parameterized queries only.
- DataStore keys built only from server-known values (`UserId`), never client strings.

## 7. Endpoint Design Checklist
- [ ] Rate limit defined (§1)
- [ ] Auth and ownership checked
- [ ] Payload validated, size-limited
- [ ] CORS / IP rules set (backend)
- [ ] Egress domain allowlisted
- [ ] Logged without secrets

## Related
- [[System/Security-Policy]] · [[System/Security-Standards]] · [[System/Performance-Budgets]]

## LihFolk References
- [[Rate Limiting and Abuse Prevention]]
- [[Remote Abuse Patterns and Rate Limiting in Practice]]
- [[Testing Your Own Remotes - Fuzzing and Abuse Tests]]
