---
title: Claude prompt pack for Blender modelling via MCP
tags: [research, claude-campaign, track-o, prompts, blender, mcp, deliverable]
date: 2026-10-25
---
# Claude prompt pack for Blender modelling via MCP

## Purpose
Copy-ready prompts for building SMASH props, weapons, costume pieces and arena assets in Blender, either through a Blender MCP connection (live Blender, owner present) or headless scripts (helpers). Each prompt bakes in the gates, rules and evidence this track established.

## Mechanism
Prompts work when they state the goal, constraints, order of work, stop conditions and required evidence (Track F's [Master prompt pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/34%20Master%20prompt%20pack.md) and [Helper brief template for visual tasks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/33%20Helper%20brief%20template%20for%20visual%20tasks.md)). For modelling, the expensive failures are skipping the silhouette gate, building at the wrong scale, and claiming visual success from code output. The prompts force a render-and-look step between stages.

**Two execution routes**
- **Live Blender via MCP** (tools such as `get_scene_info`, `execute_blender_code`, `look`, or the other server's `get_objects_summary`, `render_viewport_to_path`, `search_api_docs`): only the coordinator, only with the owner's go-ahead, in a named copy of any scene. The vault rule is that helper agents never use the live Blender MCP.
- **Headless scripts** (`blender.exe -b --factory-startup --python ...`): helpers; outputs to a fresh folder.

**MCP coding rules** (from the connected Blender MCP's own guidance): inspect the scene before acting; find shader nodes by type, not name (names are localised), e.g. the Principled BSDF by `n.type == "BSDF_PRINCIPLED"`; read enum identifiers instead of hard-coding them, and set render engine inside try/except; put material colours on shader node inputs (not `diffuse_color`); return structured data from code; use `look` with a small `max_size` to see results cheaply. Asset-library imports and AI generation (`generate_3d`, which may cost the owner a credit) need the owner's explicit approval and arrive at arbitrary scale.

## Application to Smash Universe

**P0. Session start (paste first)**
> You are building a stylised low-poly asset for Smash Universe (Roblox, blocky R6 heroes). Before acting: read SmashBrain/99 Vault Administration/Rules/Owner preferences.md entries for this hero, the Track O export checklist (05 Models and Materials/Claude Research/Stylized Modeling Texturing/72 Export checklist.md) and the recipe note for this asset type. Owner rules that always apply: smooth and sculpted, never faceted (24+ segments on silhouette curves, shade smooth); lantern-method skins (thin fitted pieces, no bulky shells); never model hair; no text, letters, numbers or logos in any texture; physical props are meshes, effects are non-mesh VFX (Green Lantern constructs excepted). Work in a new collection or a copy of the file; never modify or delete existing objects without asking. Report what you inspected and what remains unverified; do not call anything finished from code output alone.

**P1. Reference packet**
> From these reference images [paths], choose the design version (state why), list 5 to 10 identity landmarks, and produce a ratio table (landmark, front px, side px, ratio to [base dimension], source image). Mark perspective-only measurements as low confidence. Propose the base dimension in studs using the R6 scale table in note 21 and any existing in-game version. Stop and show me the table.

**P2. Blockout and silhouette gate**
> Build the R6 proxy (torso 2x2x1, arms and legs 1x2x1, head box 2x1x1) and a 1-stud cube. Block out [asset] with 3 to 8 primitives only, sized from the ratio table; origin at [pivot from note 16]. No bevels, no UVs. Render black silhouettes from front, side, 3/4 and a gameplay camera about 15 studs behind and above an idle R6 holding the prop; also a 64-px-tall version. Look at each render. List the three largest deviations from the reference by named contour. Stop for review.

**P3. Ratio check**
> Measure the blockout's ratios by script against the table (primary within 5%, secondary within 10%) and print pass/fail per ratio. Fix structural causes one at a time; never move the camera to make a shape fit. Show before/after silhouettes.

**P4. Secondary forms and finish**
> Add secondary forms from the reference only (no invented greebles). Then: curves to 24+ segments where they form the outline; bevel hard edges at about 3% of the smallest major dimension, 2 segments, angle-limited 30 to 35°; smooth by angle; weighted normals (face area); apply modifiers. Keep within [budget] triangles; print triangle counts per object. Split objects only by material. Render front, side, 3/4 with backface culling on all materials and look at them.

**P5. UV and texture**
> Unwrap: seams on hard edges and hidden boundaries, straighten rectangular islands, average island scale, stack symmetric halves, pack with margin [per size]. Plan values in greyscale first (focal end lightest, each material its own value step, no pure black or white). Then [flat colour | palette atlas (note 37) | light-baked hand-painted base (note 34)]. Show a greyscale and colour render at gameplay distance.

**P6. Validate and export**
> Run the validation function (note 69). Fix every failure. List every embedded image with size for moderation review. Export with the job family's current FBX settings (state them) to a fresh output folder, write manifest.json with Roblox-axis sizes, pivots, materials and intended Roblox properties. Do not import into Studio unless I ask.

**P7. Independent review (separate agent, no author self-score)**
> Here are the reference images, the ratio table, the renders (silhouette, finish, greyscale, gameplay camera) and the manifest. Using the Track O review rubric (note 74), find: a wrong silhouette or proportion, a depth error, a missing identity feature, a faceted curve, a texture readability problem, a rule violation (shells, modelled hair, text in textures, mesh VFX), and a likely in-game failure. Say which renders you could not see.

**P8. Fix loop**
> Address only the reviewer's listed defects, one structural cause at a time, re-rendering the same cameras. Stop when checks pass and remaining differences are documented.

## Failure checklist
- [ ] P2 skipped; details built on a wrong blockout.
- [ ] Helper used the live Blender MCP.
- [ ] Hard-coded node names or enum strings in MCP code.
- [ ] `generate_3d` or asset imports used without approval.
- [ ] "Done" claimed without looking at renders.

## Sources
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (helpers headless only); Rules and Owner preferences; F 33 and F 34 prompt structures (index-level). Read.
- [system] Connected Blender MCP server instructions in this session (node lookup by type, enums, material inputs, look tool, generation cost). Read.
- Track O notes 16, 21, 26, 34, 37, 58 to 60, 69, 72, 74 for the content of each prompt.

## Evidence limits
The prompts have not yet been run end to end. MCP tool names reflect what this session listed; availability in a future session must be checked first.

## Next exercise
Run P0 to P3 on the round shield in a headless session and record where the prompts were ambiguous; tighten the wording.

Related: [Track O index](INDEX.md) · [Export checklist](72%20Export%20checklist.md) · [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md) · [Blender Python asset build skeleton](68%20Blender%20Python%20asset%20build%20skeleton.md)
