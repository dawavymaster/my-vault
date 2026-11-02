---
title: "Studio MCP generation tools - when not to use them"
tags: [tools, studio, mcp, generation, policy, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Studio MCP generation tools: when not to use them

## Purpose
The official Studio MCP exposes generative tools:
- `generate_mesh`: a textured mesh from text;
- `generate_material`: a material variant;
- `generate_procedural_model`: primitive-part models, with reference images through `store_image`, plus `wait_job_finished`;
- the asset tools `search_asset` and `insert_asset`, and `upload_image`.

They are one call away, so a helper may reach for them. This note sets out when they fit SMASH's quality bar and rules, and when they don't.

## Mechanism (from the docs and schemas)
- **`generate_mesh`** uses AI to produce a textured mesh. Cost and quota weren't documented in what was read. Track C lists "Studio MCP generation costs" as unverified.
- **`generate_procedural_model`** builds a `ProceduralModel` from blocks, spheres, cylinders and wedges with configurable attributes. It can take reference images (`store_image` loads a local file into an image URI) and custom part schemas. It is asynchronous: wait with `wait_job_finished`.
- **`generate_material`** returns a base material and a MaterialVariant name to apply.
- **`search_asset`** searches the Creator Store and the creator's own inventory, with type, price and tag filters. **`insert_asset`** inserts by numeric id: models, meshes, images, audio, video, animations and packages.

## Policy for SMASH
| Tool | Allowed use | Not allowed |
| --- | --- | --- |
| `generate_mesh` | throwaway blockout placeholders in a scratch place, to discuss layout | anything shipped: hero props, skins, arena landmarks (owner taste and licence; track C notes 09 and 10) |
| `generate_procedural_model` | grey-box arena layout tests in a scratch place | replacing Blender-authored kits |
| `generate_material` | exploring a material idea, then rebuilding it deliberately | shipping without review against the art bible |
| `search_asset` | finding **catalog hair** (owner rule: hair always comes from a real catalog item) and the owner's own inventory items | Creator Store models with scripts (backdoor risk, [C26](../Tools%20Plugins%20Integrations/26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)) |
| `insert_asset` | inserting a known, vetted id (catalog hair, the owner's packages) into a **scratch** container, then reviewing it | inserting unknown free models into the live place |
| `upload_image` | uploading from an HTTP URL when the asset ledger isn't needed | bypassing the moderation review and ledger ([54](54%20Figma%20to%20Roblox%20export%20pipeline.md)) |

## Recipe: vetted insert of catalog hair
1. `search_asset` for the hair type, filtered to accessories. Shortlist the ids.
2. `insert_asset(id)` into `Workspace.ZZ_HairReview`.
3. Read-only probe: list descendants. The hair must contain **no scripts**. Check its classes are Accessory, Handle (MeshPart or Part) and Attachment.
4. Capture front and side on a pose stand ([10](10%20screen_capture%20verification%20loop.md)).
5. If the owner approves, put the id into the installer's HAIR table (the 327s pattern). Delete the ZZ container.

## Failure checklist
- A generated mesh drifting into production.
- Free models with scripts inserted live.
- Modelling or generating hair, which breaks the owner rule.
- Unknown generation costs incurred without approval.
- Uploading textures without the moderation review.

## Sources
- [Studio MCP docs](https://create.roblox.com/docs/studio/mcp): the tool table (asset and content generation; asset search and insert), read 2026-10-25.
- `mcp__Roblox_Studio__*` names in this session's deferred tool list.
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): the hair rule and taste rules.
- [Track C note 01](../Tools%20Plugins%20Integrations/01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md): costs unverified.

## Evidence limits
None of the generation tools was called. Their quality and costs are unknown.

## Next exercise
Run the vetted-insert recipe for one hair candidate for the next skin batch, with the owner present.

Related: [Track P index](INDEX.md) · [02 routes](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md) · [E catalog hair guide](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md) · [C09 Meshy](../Tools%20Plugins%20Integrations/09%20Meshy%20MCP%20for%20prop%20and%20blockout%20generation.md)
