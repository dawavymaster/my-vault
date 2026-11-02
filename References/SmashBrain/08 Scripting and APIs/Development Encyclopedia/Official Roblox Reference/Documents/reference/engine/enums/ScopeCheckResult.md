---
title: ScopeCheckResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScopeCheckResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScopeCheckResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScopeCheckResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScopeCheckResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the outcome of an `ExperienceAuthService` scope-authorization
request.


Returned by an `ExperienceAuthService` scope-authorization callback to
indicate whether the player granted, denied, or failed to complete a
permission-consent flow. Callers such as [AssetService](../classes/AssetService.md) and
[AvatarCreationService](../classes/AvatarCreationService.md) inspect this value to decide whether to proceed
with the authorized action or surface an appropriate error to the developer.


## Items

### ConsentAccepted

The player accepted the authorization prompt and a valid token was issued
for the requested scopes.


**Value:** 0

### InvalidScopes

The requested scopes are not recognized or are not permitted for the
calling context.


**Value:** 1

### Timeout

The scope-check request exceeded the configured timeout period before the
player responded.


**Value:** 2

### NoUserInput

The authorization prompt was dismissed without any explicit player action,
such as when the player disconnects or the UI is closed without a
response.


**Value:** 3

### BackendError

The Roblox backend returned an error or unexpected HTTP status when
exchanging the consent grant for an authorization token.


**Value:** 4

### UnexpectedError

An unexpected error occurred that is not covered by a more specific result
code.


**Value:** 5

### InvalidArgument

One or more arguments passed to the scope-check call were invalid, such as
an empty scope list, a null player instance, or a player who is no longer
in the experience.


**Value:** 6

### ConsentDenied

The player explicitly declined the authorization prompt.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
