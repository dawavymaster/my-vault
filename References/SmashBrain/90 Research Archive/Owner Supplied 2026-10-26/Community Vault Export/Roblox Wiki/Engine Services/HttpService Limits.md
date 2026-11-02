> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService Limits

> [!success] Checked 2026-10-22
> [HttpService](https://create.roblox.com/docs/reference/engine/classes/HttpService) and [In-game HTTP requests](https://create.roblox.com/docs/cloud-services/http-service).

Each game server has two request budgets.

| Traffic | Per minute |
|---|---|
| Any external HTTP request | 500 |
| Open Cloud requests | 2,500, and these do not spend the 500 |

Going over the Open Cloud budget can stall sends for about 30 seconds. `pcall` then fails with a message that the number of Open Cloud requests exceeded the limit. Each Open Cloud endpoint also has its own limit per API-key owner, shared by Studio, the website, and `HttpService`.

What a URL is allowed to be:

- HTTPS only.
- Ports below 1024 are blocked, except 80 and 443. Port 1194 is blocked. A blocked port comes back as `403` or `ERR_ACCESS_DENIED`.
- `..` is not allowed in a path.
- The only headers you may set are `x-api-key` and `content-type`. `x-api-key` has to be a `Secret` from `GetSecret`, not a string in the script.
- Header names go out in lowercase when the endpoint is HTTP/2. `HttpService` uses HTTP/2 when the server offers it.

Batch players into one body when the API allows it. On a retryable failure, wait 2 seconds, then 4, then 8. Do not retry immediately.

## Links
[[HttpService]] · [[HTTP Request Security]] · [[Open Cloud API Keys]] · [[Secrets in ServerStorage]] · [[Engine Services]]
