---
title: Security Policy
created: 2026-11-02
type: system
status: active
tags:
  - system
  - security
---

# Security Policy

## TL;DR
- Secrets via the Secrets Store / CI secrets, never in the repo; `.env` local only.
- Input sanitization, OWASP Top 10 mapped to Roblox, dependency/asset vetting, pre-finalize security check.

Project-wide security rules. Remote-specific rules are in [[System/Security-Standards]]; network/firewall rules in [[System/Firewall-Security]]. Run §6 before finalizing any feature ([[System/Engineering-Rules#22. Security Sanity-Check]]).

## 1. Environment Variables & Config
1. **In-game:** Roblox has no env vars. Secrets use the Secrets Store (`HttpService:GetSecret`); non-secret config lives in a server-only `Config` module in `src/server`.
2. **Tooling / CI / backend:** secrets come from environment variables or the CI secret store (GitHub Actions secrets), never from files in the repo.
3. `.env` files are local only, listed in `.gitignore`; commit only `.env.example` with placeholder values.
4. Separate values per environment (`dev`, `staging`, `prod`); never reuse prod keys in dev.
5. Read env vars once at startup, fail fast if a required one is missing, and never print them.

## 2. No Hardcoded Secrets
- Never put API keys, Open Cloud keys, webhook URLs, tokens, or passwords in code, notes, commits, attributes, or `ReplicatedStorage`.
- Use placeholders in docs: `<OPEN_CLOUD_API_KEY>`.
- Before committing, scan the diff for secret patterns (`key`, `token`, `secret`, `webhook`, long base64/hex strings).
- A leaked secret is rotated immediately and logged in [[State/Error-Resolution-Log]].

## 3. Input Sanitization
Every value from a client, a TextBox, or an external API is untrusted.
1. **Type-check** every argument (`typeof`), reject extra or missing ones ([[System/Security-Standards]]).
2. **Range-check** numbers: finite (`x == x` and `math.abs(x) ~= math.huge`), integer when expected, within min/max.
3. **Length-limit** strings and tables; reject control characters where not needed.
4. **Allowlist** enums/ids against server-known tables; never index server tables with raw client strings without a check.
5. **Text shown to other players** must go through `TextService:FilterStringAsync` (Roblox ToS).
6. **Instances** from clients: verify `IsA`, ancestry, and ownership on the server.
7. Never use client input in `loadstring`, `require` paths, DataStore keys (beyond the player's own `UserId`), or HTTP URLs.

## 4. OWASP Top 10 → Roblox
| OWASP risk | Our rule |
|---|---|
| A01 Broken access control | Server checks ownership/permissions for every action; client is never authoritative |
| A02 Cryptographic failures | HTTPS only; secrets only in Secrets Store / CI secrets |
| A03 Injection | No `loadstring`; GraphQL variables, never string concat ([[Integrations/API-Standards]]) |
| A04 Insecure design | Threat-model new remotes; diagram complex flows first |
| A05 Security misconfiguration | `LoadStringEnabled` off; HTTP requests on only if needed; Studio API access off in prod |
| A06 Vulnerable components | Third-party libraries reviewed and listed in `References/Libraries/` + [[System/Tech-Stack]]; no free-model scripts |
| A07 Auth failures | Identity = `player.UserId` from the remote's first argument only, never a client-sent id |
| A08 Data integrity failures | Validate all external/DataStore data shapes on load; schema versioning ([[System/DataStore-Protocol]]) |
| A09 Logging failures | Security events logged per [[System/Error-Handling-Protocols]] (no secrets in logs) |
| A10 SSRF | Outbound URLs from server constants/allowlist only ([[System/Firewall-Security#4. Egress Filtering]]) |

Roblox-specific: assume exploiters can fire any remote with any arguments, read all client code, and modify client state.

## 5. Dependencies & Assets
- No inserted free models containing scripts; strip scripts from imported models.
- Third-party code is pinned to a version and reviewed before use.

## 6. Security Sanity-Check (before finalizing feature code)
- [ ] All client input type-, range- and length-checked; ownership verified
- [ ] Server authoritative for currency, items, progression
- [ ] Rate limits on new remotes ([[System/Firewall-Security]])
- [ ] No secrets in code, logs, or `src/shared`/`src/client`
- [ ] Player-visible text filtered
- [ ] External calls follow [[Integrations/API-Standards]]
- [ ] Failures fail safe ([[System/Error-Handling-Protocols]])

## Related
- [[System/Security-Standards]] · [[System/Firewall-Security]] · [[QA/Bug-Tracker]]

## LihFolk References
- [[Threat Modeling a Roblox Game]]
- [[HttpService and External APIs]]
- [[Creator Account Security and Takeover Recovery]]
