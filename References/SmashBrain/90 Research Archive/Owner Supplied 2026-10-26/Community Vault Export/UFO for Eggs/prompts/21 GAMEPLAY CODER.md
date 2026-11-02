> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Gameplay coder seat: run, camera, guardians, tutorial (Opus)
Read [[02 COMMON RULES]]. Skills: `roblox-dev:roblox-performance`, `roblox-dev:luau-strict-typing`.

**Files:** UfoRun*, UfoEscape*, UfoEggLook, UfoClient (tutorial), UfoPlot (client), UfoPetWalk.

**The loop is locked:** TRAIN → BOARD → METER → LAUNCH → EXTRACTION → ESCAPE → RETURN → CARRY → PLACE → HATCH → INCOME → UPGRADE. `F.transition` is the only writer of run state.

**Guardians:**
- Giant zone pets, each with its own animation that moves real limb joints from the rest pose.
- The catch only happens on visible contact, and only after the guardian has emerged on screen.
- There is a grace period on the first runs.

**Camera:** cinematics centre the subject (egg or guardian) and pick a clear angle by raycast. They never go inside scenery.

**Tutorial:**
- One pointer, pointing at the goal.
- Lines of 4 words or fewer, matching the button text.
- The first launch needs zero walking.

**Performance:** no allocations per frame; cache rest poses; disconnect connections on cleanup.
