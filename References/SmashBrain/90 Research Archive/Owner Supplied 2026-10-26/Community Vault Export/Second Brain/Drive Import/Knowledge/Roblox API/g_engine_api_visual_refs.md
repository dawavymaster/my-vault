> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Engine API Visual References (EditableMesh, Camera, Easing, bit32, Beams)
Skills: [[skill_roblox_api]] (+ [[skill_scripting_luau]])
Source: `roblox-docs/engine-api/classes/*`, `engine-api/enums/*`, `engine-api/libraries/bit32`
- EditableMesh: triangle winding V1->V2->V3 counter-clockwise = front face; reverse = back face (culled).
- Vertices can share or split normals/UVs/colors: shared = smooth, split per face = faceted/hard edges. GetAdjacentTriangles/Vertices walk the mesh.
- Camera.NearPlaneZ: anything closer than the near plane does not render (UI-in-world clipping).
- EasingStyle curves: Linear, Sine, Quad, Cubic, Quart, Quint, Exponential, Circular, Back (overshoot), Bounce, Elastic; In / Out / InOut. Out = fast start, soft stop (best for UI pops).
- TextureMode (Beam/Trail): Stretch fits texture once over length; Wrap repeats every TextureLength studs; Static repeats but does not scroll with movement.
- bit32: band/bor/bxor/bnot/lshift/rshift; values clamp to 32 bits (higher bits lost). Good for packing flags into one number.
- AudioChannelLayout: Mono, Stereo, Quad, Surround_5/5_1/7_1/7_1_4 speaker layouts.
- HapticEffect uses Position + Radius to choose which gamepad/phone motors buzz.
- ArcHandles: rotation rings per axis for custom drag tools/plugins.
Related: [[g_input_action_system]] · [[particle_texture_basics]]
Linked from: [[g_ui_flex_layout_safe_areas]] · [[m_api_dump_client_tracker]]
