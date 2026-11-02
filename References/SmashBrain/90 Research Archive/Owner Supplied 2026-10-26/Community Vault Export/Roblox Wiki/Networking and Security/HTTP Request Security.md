> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HTTP Request Security

`HttpService` web requests only run on the server, and API keys used with them must never reach the client.

- Enable "Allow HTTP Requests" in Game Settings > Security; `RequestAsync`/`GetAsync`/`PostAsync` are server-only.
- Store keys in the Secrets Store (Creator Dashboard) and read with `HttpService:GetSecret("name")`, which returns a Secret object usable in headers and URLs without exposing the raw string to scripts. Otherwise keep them in [[Secrets in ServerStorage]].
- Never let a client choose the URL or headers of a request (that turns your server into an open proxy).
- Some sites (like Discord webhooks) block or rate-limit Roblox servers; use a proxy you control and rate limit on your side.
- Wrap calls in `pcall`; HTTP has a per-server request limit (about 500 per minute). Endpoint budgets, and the clash over whether Open Cloud also spends that 500, are [[Open Cloud Request Budgets]].

## Links
[[Networking and Security]] · [[HttpService]] · [[Secrets in ServerStorage]] · [[Backdoors in Free Models]] · [[Rate Limiting Remotes]] · [[Roblox Wiki]]
