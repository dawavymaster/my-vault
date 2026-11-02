---
title: ExperienceAuthScope — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ExperienceAuthScope.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExperienceAuthScope.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ExperienceAuthScope

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExperienceAuthScope.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Enumerates the authorization scopes an experience can request when prompting a
creator for permission to access their assets.


Enumerates the authorization scopes passed to `ExperienceAuthService` when an
experience needs to request specific permissions from a creator. Each value
maps to an underlying OAuth-style token scope: `CreatorAssetsCreate` resolves
to `asset:*:read,write`, granting the experience read and write access to the
creator's assets for the duration of the session.


## Items

### DefaultScope

The base scope (value `0`) representing no additional permissions; used
internally when no specific asset authorization is required.


**Value:** 0

### CreatorAssetsCreate

Requests read and write access to the creator's assets; maps to the
`asset:*:read,write` authorization token scope.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
