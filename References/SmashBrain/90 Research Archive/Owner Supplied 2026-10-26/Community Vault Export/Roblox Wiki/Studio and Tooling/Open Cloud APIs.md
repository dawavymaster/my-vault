> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud APIs

Open Cloud is Roblox's official web API for working with your experiences from outside Roblox: publish places, read/write DataStores, send messages to live servers, manage assets, run Luau, and more.

- **Base URL**: `https://apis.roblox.com/`. Newer endpoints live under `/cloud/v2/...`; older ones under paths like `/datastores/v1/` and `/messaging-service/v1/`.
- **Auth**: an [[Open Cloud API Keys|API key]] in the `x-api-key` header, or OAuth 2.0 for apps acting on behalf of users.
- **Main uses**:
  - [[Open Cloud Place Publishing]] from CI.
  - [[Open Cloud DataStore and Messaging APIs]] for support tools, Discord bots, live announcements.
  - [[Open Cloud Luau Execution]] to run tests on real servers.
  - Assets API to upload images/models; user restrictions (bans) API; badges, game passes, notifications.
- **Rate limits**: each endpoint has per-key and per-universe limits; handle HTTP 429 with backoff.
- **Gotchas**:
  - Most endpoints use the universe ID, not the place ID. See [[Places vs Experiences (Universes)]].
  - Keys need the right scope and allowed IP list, or calls return 401/403.
  - ~~Roblox game servers can't call Open Cloud for your own experience in most cases; it's for external tools.~~ Game servers can call a subset of Open Cloud endpoints through HttpService (assets, bans, data/memory stores, game passes, dev products, groups, notifications, places, universes, users and more). Only `x-api-key` and `content-type` headers are allowed, and the key must be a Secret. Allow HTTP Requests must be on (checked 2026-10, source: https://create.roblox.com/docs/cloud-services/http-service).

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Open Cloud API Keys]] | [[Open Cloud Place Publishing]] | [[Open Cloud DataStore and Messaging APIs]] | [[Open Cloud Luau Execution]] | DataStoreService
