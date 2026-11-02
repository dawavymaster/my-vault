> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HttpService

HttpService sends HTTP requests from the server to external web APIs and provides JSON and GUID helpers.

- Enable "Allow HTTP Requests" in Game Settings > Security (`HttpEnabled`).
- Requests are server only; the JSON helpers work anywhere.
- `GetAsync(url)`, `PostAsync(url, body, contentType)`, and the flexible `RequestAsync({Url, Method, Headers, Body})`.
- Limit: **500** external requests per minute per server. Open Cloud has a separate **2,500** and does not spend the 500. See [[HttpService Limits]].
- Cannot call Roblox's own web domains directly (`roblox.com`); use Open Cloud from outside or a proxy you control.
- Store API keys with Secrets (Creator Hub) and read them via `HttpService:GetSecret(name)`, never hardcode them.
- Helpers: `JSONEncode`, `JSONDecode` ([[HttpService JSON]]), `GenerateGUID(false)`, `UrlEncode`.
- Uses: Discord webhooks (via a proxy), external analytics, remote config.

```lua
local Http = game:GetService("HttpService")
local ok, res = pcall(Http.RequestAsync, Http, {Url = url, Method = "GET"})
if ok and res.Success then local data = Http:JSONDecode(res.Body) end
```

## Links
[[Engine Services]] - [[HttpService JSON]] - MessagingService - [[DataStore Limits]] - [[Server Authority]] - Analytics - [[Roblox Wiki]]
