---
title: "DataStores v2 read-first recipe"
tags: [tools, open-cloud, datastores, support, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# DataStores v2 read-first recipe

## Purpose
Look up a player's saved SMASH profile from outside the game (support questions, checking a skin grant, auditing an economy bug) using a **read-only** key. Writes are documented here so their risk is understood. They need explicit owner approval each time.

## Mechanism
- **Open Cloud v2 data-store paths:**
  - `GET /cloud/v2/universes/{u}/data-stores` lists stores (`control:list`);
  - `GET .../data-stores/{ds}/entries` lists entries (`objects:list`, paginated with `maxPageSize` and `pageToken`);
  - `GET .../entries/{key}` reads one (`objects:read`);
  - `GET .../entries/{key}:listRevisions` gives the revision history (`versions:list`);
  - `PATCH`, `POST`, `DELETE` and `:increment` write;
  - `POST /cloud/v2/universes/{u}/data-stores:snapshot` takes a snapshot.
  - Scoped variants insert `/scopes/{scope}/`.
- **Differences from the engine API:**
  - the universe id is always required;
  - create and update are separate permissions;
  - values are JSON you serialise yourself;
  - non-finite numbers written by the engine come back as tagged objects such as `{"t": "numeric", "v": "inf"}`.
- **Pagination:** keep every filter identical across pages, or the next page call returns 400.
- **Data-store throttling** follows its own guide on top of the per-owner limits.

## Recipe: read one profile and its revisions
```python
# uses call() from note 38
from oc import call
U, DS = "10766419677", "<ProfileStoreName>"  # data store name from the game's persistence module
key = "Player_123456"                        # key format as the game writes it
entry = call("GET", f"/cloud/v2/universes/{U}/data-stores/{DS}/entries/{key}")
revs = call("GET", f"/cloud/v2/universes/{U}/data-stores/{DS}/entries/{key}:listRevisions?maxPageSize=10")
print(entry.get("value", {}).keys(), len(revs.get("dataStoreEntries", [])))
```
Read the persistence module first ([24 syncback snapshot](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md)) to learn the store name, key format and schema. Never guess the store name by listing and opening stores at random.

## Applying it to SMASH
- **Session leasing matters.** SMASH has its own session-leased store (track C note 29). A profile written from outside while a server holds the session lease can be overwritten by that server, or can corrupt the lease. Any external write must follow the game's lease protocol, or happen while the player is offline and the lease has expired. That is why the default here is read-only.
- **Support flow:** read the profile, read the revisions, explain what happened. A fix ships as an in-game admin command or an owner-run tool with logging, not an ad-hoc PATCH.
- **Privacy:** profile data is personal data. Don't paste whole profiles into chat or the vault. Record only the fields needed.

## Failure checklist
- A PATCH while the player is in a server.
- Writing with an `objects:update` key that should have been read-only.
- Changing filters mid-pagination.
- Misreading tagged non-finite numbers.
- Dumping personal data into notes.
- Listing every store in production "to explore".

## Sources
- [Open Cloud data stores guide](https://create.roblox.com/docs/cloud/guides/data-stores): raw read 2026-10-25. Covers differences from the engine, non-finite numbers, scopes and the support-portal example.
- [Patterns](https://create.roblox.com/docs/cloud/reference/patterns): pagination rules and long-running operations.
- OpenAPI: data-store endpoints and scopes (table in [32](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md)).

## Evidence limits
SMASH's data store names and key formats weren't read in this session. The snippet assumes the [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md) client and is untested against the real service.

## Next exercise
From the snapshot, locate the persistence module and record the store name, key pattern and lease field in the data note. No API call is needed for that.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [C29 SMASH session store](../Tools%20Plugins%20Integrations/29%20ProfileStore%20and%20Replica%20versus%20SMASH%27s%20own%20session-leased%20store.md) · [31 keys](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md)
