> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Open Cloud: API Keys, Rate Limits, Request Patterns
Skills: [[skill_roblox_api]] (+ [[skill_studio_workflow]] [[skill_publishing_growth]])
Source: `creator-docs/content/en-us/cloud/auth/api-keys.md, cloud/reference/{rate-limits,patterns}.md, cloud/guides/{usage-place-publishing,data-stores/throttling}.md`
- Auth header `x-api-key`; key has its owner's permissions. Pick minimum scopes, restrict to specific games, set IP CIDR allow-list (not when used from Roblox servers).
- Keys unused/unupdated 60 days auto-expire; re-enable by toggling or editing a property.
- Group automation: make a dedicated alt account with a minimal group role, create the key there.
- Limits are per key owner across all keys and origins; read x-ratelimit-limit / -remaining / -reset; on 429 honor retry-after + exponential backoff.
- OAuth 2.0 limits are per access token (each user gets own quota).
- Pagination: maxPageSize + nextPageToken; keep every other query param identical or 400.
- Long-running ops return Operation {path, done, response}: poll path with backoff.
- Publish place: POST /universes/v1/{u}/places/{p}/versions?versionType=Published with .rbxl (octet-stream) or .rbxlx (xml). Does not update EditableImage/Mesh, PartOperation (unions), SurfaceAppearance, BaseWrap -> publish those from Studio.
- Data store v1 endpoints have fixed limits not scaling with players; share budget with in-game calls.
Related: [[lesson_open_cloud_upload]] · [[j_memory_stores_messaging_http]] · [[h_publishing_flow_reach]]
