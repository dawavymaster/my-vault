---
title: "Open Cloud API keys - scopes and hygiene"
tags: [tools, open-cloud, security, api-keys, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Open Cloud API keys: scopes and hygiene

## Purpose
Every Open Cloud recipe needs an API key. A key is a password with permissions, and creating one is an **owner action** on the Creator Dashboard. Claude never creates keys, never types them into forms, and never stores them in the vault or in code. This note sets out what the owner should create, how narrowly, and how Claude uses it without seeing more than it needs.

## Mechanism
- **Authentication:** Open Cloud calls send the key in the `x-api-key` header.
- **Reach:** a user-owned key can reach whatever its owner can, unless it is restricted.
- **Created at:** Dashboard > Credentials > API Keys. Each key gets:
  - a name;
  - one or more API systems, each with operations (scopes);
  - optional **Restrict by Experience**, so it covers only chosen universes;
  - optional **IP allow-list** in CIDR form;
  - an optional expiry.
- **The secret is shown once.**
- **Status:**
  - a key unused and un-updated for **60 days auto-expires**;
  - other states are Disabled, Expired, Revoked (group keys), Moderated and User Moderated.
- **Introspection:** `POST https://apis.roblox.com/api-keys/v1/introspect` with `{"apiKey": "..."}` returns the key's name, scopes, resource restrictions, enabled flag and expiry. It can check a key's reach without making a real call.
- **Rate limits** are counted **per key owner across all their keys**, not per key.
- **Groups:** for group-owned games, Roblox strongly recommends a dedicated alternate account with minimal group permissions, so a leaked key can't reach personal assets. SMASH is user-owned today (place 123183928199368).

## Key plan for SMASH (proposal for the owner)
| Key name | API system and operations | Restrict to | Purpose |
| --- | --- | --- | --- |
| `SMASH_TEST_LUAU` | universe-places: write; luau-execution-session: write and read | a **separate test universe only** | CI tests ([33](33%20Open%20Cloud%20Luau%20Execution%20recipe.md), [41](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md)) |
| `SMASH_ASSETS_UPLOAD` | assets: read, write | the owner's user | upload decals, images and models ([35](35%20Assets%20API%20upload%20recipe.md)) |
| `SMASH_DS_READONLY` | universe-datastores.objects: list and read; versions: list | the SMASH universe, ideally named data stores | support lookups ([36](36%20DataStores%20v2%20read-first%20recipe.md)) |
| `SMASH_LIVEOPS_MSG` | messaging-service: publish | the SMASH universe | announcements ([37](37%20MessagingService%20publish%20for%20live%20ops.md)) |

No single key should combine production place writes with anything else. A production place-publishing key isn't proposed at all ([34](34%20Place%20publishing%20API%20-%20test%20place%20only.md)).

## How Claude uses a key safely
1. The owner puts the key in an environment variable for the session (`$env:ROBLOX_OC_KEY = '...'` typed by the owner in their own terminal) or in a GitHub secret. **Never in chat, files or the vault.**
2. Scripts read `os.environ["ROBLOX_OC_KEY"]` and never print it ([38 client](38%20Rate%20limits%20and%20long-running%20operation%20polling.md)).
3. Before first use, run introspection and record **only** the scope names and restrictions in the receipt.
4. If a key appears in any output, log or file, the owner disables or regenerates it immediately.

## Failure checklist
- A key with "Restrict by Experience" off reaches every game the owner can edit.
- A key pasted into chat or committed to a repo.
- An IP restriction on a key used from Roblox servers. The docs say don't restrict IPs for in-game use.
- Silent CI failures after 60 days of non-use (auto-expire).
- Combining publish and data-store write scopes in one key.
- Keys created by Claude through browser automation. That is prohibited: account settings and credentials are owner-only.

## Sources
- [Manage API keys](https://create.roblox.com/docs/cloud/auth/api-keys): raw markdown read in full 2026-10-25. It covers creation steps, group guidance, best practices, CIDR, the status table, the 60-day auto-expiry and the introspect endpoint with a response example.
- [Rate limits](https://create.roblox.com/docs/cloud/reference/rate-limits): per-owner counting.

## Evidence limits
No key was created or used. The scope names in the table follow the dashboard's API-system names as the guides describe them. The exact dashboard labels may differ slightly.

## Next exercise
When the owner creates the first test key, run introspection through the [client](38%20Rate%20limits%20and%20long-running%20operation%20polling.md) and record the scope list in the receipt (never the key).

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [C05 Luau Execution CI](../Tools%20Plugins%20Integrations/05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md) · [C07 community OC MCPs](../Tools%20Plugins%20Integrations/07%20Community%20Open%20Cloud%20MCP%20servers%20-%20read-only%20at%20most.md)
