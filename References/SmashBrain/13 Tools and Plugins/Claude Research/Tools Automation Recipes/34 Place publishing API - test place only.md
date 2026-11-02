---
title: "Place publishing API - test place only"
tags: [tools, open-cloud, publishing, safety, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Place publishing API: test place only

## Purpose
Know exactly what the place publishing endpoint does so it can be used **only** to put build candidates into a separate test place for automated tests. Production publishing stays an owner action in Studio: a standing vault rule says Claude never saves or publishes for the owner.

## Mechanism
- **Endpoint:** `POST https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions?versionType=Published`
  - header `x-api-key`;
  - body: the raw place file bytes;
  - `Content-Type: application/octet-stream` for `.rbxl`, or `application/xml` for `.rbxlx`.
- **Response:** `{"versionNumber": N}`.
- **Scope:** `universe-places:write` (BETA), 30 per minute per key owner.
- **HTTPS only.**
- **Documented limitation:** the API doesn't update `EditableImage`, `EditableMesh`, `PartOperation` (unions), `SurfaceAppearance` or `BaseWrap` instances. Places containing them need publishing from Studio after those are modified.
- **`rojo upload --api_key ... --universe_id ... --asset_id ...`** wraps the same idea for Rojo projects. The Roblox demo uses it for production deployment. **SMASH must not.**

## Why "test place only" for SMASH
1. SMASH isn't Rojo-managed. A file built by Rojo would lack almost the whole game. Publishing it to production would replace the live game.
2. SMASH uses unions, SurfaceAppearance and MeshParts that this API won't update correctly.
3. The owner reviews in Play and publishes manually. That is the release gate (track F definition of done).

## Recipe (test universe)
```powershell
# owner has created a separate test experience; key restricted to it (note 31)
$u = "<TEST_UNIVERSE_ID>"; $p = "<TEST_PLACE_ID>"
curl.exe --fail -X POST "https://apis.roblox.com/universes/v1/$u/places/$p/versions?versionType=Published" `
  -H "x-api-key: $env:ROBLOX_OC_KEY" -H "Content-Type: application/octet-stream" `
  --data-binary "@C:\work\candidate.rbxl"
```
**Guard:** refuse to run when the place id equals 123183928199368:
```python
SMASH_PROD_PLACE = 123183928199368
assert int(place_id) != SMASH_PROD_PLACE, "refusing to publish to production"
```

## Applying it to SMASH
- CI flow ([41](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md)): build a test-only place (fixtures plus the modules under test) with Rojo, publish it to the **test** place, run [Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) against the new version, and report.
- Never wire a "deploy on merge" job to the production place.

## Failure checklist
- A production id in an environment variable "for convenience".
- A key not restricted to the test experience.
- Expecting unions and SurfaceAppearance to update.
- Using `versionType=Published` on a place whose published version players can join. If the test place is public, testers see half-built candidates, so keep it private.
- Assuming the publish is reversible by API. Revert by publishing an older version from Studio's version history.

## Sources
- [Usage guide for place publishing](https://create.roblox.com/docs/cloud/guides/usage-place-publishing): raw markdown read in full 2026-10-25. Covers the endpoint, content types, response, limitations and getting the place and universe ids.
- OpenAPI: `universe-places:write`, BETA, 30 per minute.
- [Roblox/place-ci-cd-demo cicd.yml](https://github.com/Roblox/place-ci-cd-demo): the `rojo upload` deploy step (read).

## Evidence limits
Nothing was published. The guard snippet is trivial and untested.

## Next exercise
When a test universe exists, publish the scratch `lab.rbxl` to it and record the returned versionNumber in the receipt.

Related: [Track P index](INDEX.md) · [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) · [41 CI](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
