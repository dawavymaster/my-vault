---
title: "Secrets Store and Engine Instance APIs - beta notes"
tags: [tools, open-cloud, secrets, instances, beta, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Secrets Store and Engine Instance APIs: beta notes

## Purpose
Two newer Open Cloud areas sound useful to SMASH but have sharp restrictions. Knowing them in advance stops a helper from building on them by mistake.

## Engine Instance API (BETA)
- **What it does:** read and update scripts in a place from the web.
  - `GET /cloud/v2/universes/{u}/places/{p}/instances/{id}:listChildren`, starting from `root`;
  - `GET` an instance;
  - `PATCH` an instance.
  - Scopes `universe.place.instance:read` and `:write`, 45 per minute.
  - Calls return a **long-running operation** to poll.
- **Restrictions (beta):**
  - only `Script`, `LocalScript` and `ModuleScript` can be read or updated;
  - scripts **open in Studio** can't be updated;
  - scripts inside packages can't be updated;
  - API keys only;
  - the game must have a **collaborative (Team Create) session enabled**;
  - request bodies are limited to 200 KB.
- **Verdict for SMASH:** **don't use it for writes.** It edits the cloud copy that Team Create sessions sync, behind the back of the live Studio session where other agents and the owner work, and outside the installer's DRY_RUN, backup and read-back protections. Several SMASH scripts are near or over 200 KB, so they couldn't be updated anyway. **Possible read-only use:** listing script names and ids from outside Studio for an audit, if the owner enables it.

## Secrets Store (BETA)
- **What it does:** store secrets (third-party API tokens) for a universe, so game servers read them through `HttpService:GetSecret` without the secret appearing in place files.
  - Open Cloud: `GET`, `POST`, `PATCH` and `DELETE /cloud/v2/universes/{u}/secrets`, plus `GET .../secrets/public-key`, which gives the key for encrypting a secret value before upload.
  - Scopes `universe.secret:read` and `:write`, 120 per minute.
- **Relevance:** SMASH doesn't call external web services from game servers today. The API-keys doc recommends the Secrets Store for any key used in places. That only matters if SMASH ever calls an external service, such as an analytics sink. **Never put an Open Cloud key in a script's source.**

## Failure checklist
- Using the Instance API to "quickly patch" a live script.
- Assuming the Instance API sees unsaved Studio edits.
- Storing secrets in attributes, scripts or ServerStorage values instead of the Secrets Store.
- Building production flows on BETA endpoints without a fallback.

## Sources
- [Engine instances guide](https://create.roblox.com/docs/cloud/guides/instance): raw read 2026-10-25. Covers the beta restrictions list, listChildren from root, operation polling and Python examples.
- [Secrets store guide](https://create.roblox.com/docs/cloud/guides/secrets-store): downloaded and skimmed.
- OpenAPI: scopes, stability and limits.
- [API keys best practices](https://create.roblox.com/docs/cloud/auth/api-keys): use the Secrets Store in places.

## Evidence limits
These are documentation notes only. The `HttpService:GetSecret` name is from general knowledge, not re-read today.

## Next exercise
None until there is a need. Re-check the beta restrictions when they change status.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) · [31 keys](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md)
