> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Emergency Lights: Pattern Driven Flashers
Skills: [[skill_scripting_luau]] (+ [[skill_vfx_particles]] · [[skill_lighting_atmosphere]])
Source: `Redon-Tech/Emergency-Vehicle-Creator (src/handler/EVHEvent/loader/modules/els/*, loader/init.server.luau)`
- Data-driven: a pattern = sections; each section has columns (one per light name) and rows (color per step) plus waitTime. Lights only read data, code is generic.
- Flasher step from time, not counters: `row = floor((patternTime / waitTime) % rowCount) + 1`; only re-apply when row changes (saves property writes).
- Rotators (beacon): move currentRotation toward goal by `velocity * 60 * dt`, clamp the step, advance to next angle when reached; "Infinite" type just spins `% 2pi`. Always scale by dt so fps does not change speed.
- Faders: lerp brightness/transparency between rows for smooth glow.
- Visuals run on clients (RenderStepped/Heartbeat); server only stores state as Attributes on the car (`car:SetAttribute("Lightbar", 2)`), clients react to attribute changes.
- Server remote guard: ignore until initialized, accept only from the current DriveSeat occupant, check `typeof(x) == "EnumItem"` for every arg before use.
- Keybind table maps KeyCode -> functionId with mode Toggle / Cycle / Hold.
- Header `--!strict --!optimize 2 --!native` on hot math modules.
- HSP idea: same engine for flickering ranger-station lamps or a police car siren event.
Related: [[f_neon_signs_laser_beams]] · [[m_vehicle_chassis_architecture]] · [[f_core_scripting_patterns]]
