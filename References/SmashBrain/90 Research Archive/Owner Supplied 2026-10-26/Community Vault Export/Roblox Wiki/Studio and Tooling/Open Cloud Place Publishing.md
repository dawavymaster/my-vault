> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud Place Publishing

The Place Publishing API uploads an `.rbxl` or `.rbxlx` file as a new version of a place, either saved or published live. It's how CI deploys a [[Rojo]] project without opening Studio.

- **Endpoint**:

```
POST https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions?versionType=Published
x-api-key: <key>
Content-Type: application/octet-stream   (for .rbxl; application/xml for .rbxlx)
<body = file bytes>
```
- **versionType**: `Saved` (editors only) or `Published` (live). Response returns the new `versionNumber`.
- **Key scope**: "universe-places" with write on that experience, see [[Open Cloud API Keys]].
- **Typical CI step**: `rojo build -o game.rbxl` then the call above. Tools like `rbxcloud` or Mantle wrap it.
- **Gotchas**:
  - It replaces the whole place. If the map lives only in Studio, a Rojo-built file without the map will wipe it. Build from a place file that includes the map, or keep the map in the repo.
  - Running servers aren't restarted; new servers get the new version.
  - Each place in an experience is published separately.
- Every upload appears in [[Version History]] for rollback.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Open Cloud APIs]] | [[Open Cloud API Keys]] | [[Publishing and Saving Places]] | [[CI for Roblox Projects]] | [[Version History]]
