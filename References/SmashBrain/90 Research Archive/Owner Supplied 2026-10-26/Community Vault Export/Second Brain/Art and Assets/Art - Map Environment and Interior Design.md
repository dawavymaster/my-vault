> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - Map Environment and Interior Design

**Use this for:** planning a map from greybox to finished art, plus interior tips.

Back to [[Art and Assets Home]] · Related: Skill - Map Building · Skill - Interior Design · Skill - Procedural Generation and Terrain · Video - BONES Roblox Studio Building Basics · Extras - Map Building · Extras - Interior Design

## Workflow (Roblox environmental art curriculum)
1. **Greybox:** block out the layout with simple parts. In the sample, snapping is set to **5 studs / 90°**.
2. **Layout patterns:** spawn zones, primary lanes, cross lanes, combat pockets (the three-lane laser tag example).
3. **Placeholder materials,** then **playtest the layout** before making art.
4. **Asset library:** tileable textures as `MaterialVariant`s (in MaterialService), **trim sheets** as `SurfaceAppearance` packages, modular kit pieces plus props.
5. **Set physics and rendering properties** (Anchored, CanCollide, CanTouch, CanQuery, CastShadow, DoubleSided, CollisionFidelity, RenderFidelity). See [[Art - Asset Optimization]].
6. Turn assets into **packages** so you can reuse them across the map (SurfaceAppearances become nested packages).

## Size rules from the sample map
- Doorways and halls **at least 10 studs wide**, walls **at least 10 studs tall**. That's because two players should fit side by side, the default jump height is **5 studs**, and the camera needs room to move.

## Interior tips (general design tips, not from the docs)
- Pick a focal point per room, and give every prop a purpose.
- Repeat a small set of modular wall, floor and trim pieces. It looks consistent and lets copies share one draw call.
- Light interiors with a few warm local lights instead of raising global Brightness (see [[Art - Lighting and Post-Processing]]).
- Windows and doors need real openings and backing walls (see lesson_window_needs_hole · lesson_cut_wall_openings · lesson_wall_backing_and_live_edits).

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library
