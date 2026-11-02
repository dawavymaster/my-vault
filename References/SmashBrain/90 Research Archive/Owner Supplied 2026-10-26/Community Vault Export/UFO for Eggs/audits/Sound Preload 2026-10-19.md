> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: PERF/AUDIO (TAE R12 row 11)
updated: 2026-10-19
tags: [ufo-for-eggs, audit, sound, preload]
---
# Sound Preload 2026-10-19

Check: `ContentProvider:PreloadAsync` on every unique id in `C.SFX` and `C.SOUNDS` (UfoConfig), run in a Play session on the SERVER datamodel. Edit-mode PreloadAsync returned in 0.2 s and was not trusted, so only the Play result counts.

## Result (VERIFIED, Play, server)
- Unique asset ids checked: 135 (includes `EscapeMusic` 1847684988).
- Asset fetch status: 135 Success, 0 failed.
- Ids that fail or are not authorized in the game config: NONE. No config swap was needed, so UfoConfig was not changed in this seat (keys and volumes untouched).

## What the console shows (VERIFIED)
The "User is not authorized to access Asset" errors come from 38 Sound children under `ServerStorage.OwnerReference.Animals.*` (the Guard models of 10 animal families, one Sound per Detected, Hit, FootstepSound, SleepSound, AfterWakeSound). These ids are not in any `.luau` file of the game and are never played by game code. They are dead reference content in the place. Owner decision: remove the OwnerReference folder or leave it (not touched here).

## Limits (honest)
- Success means the asset loads and is allowed. It does not mean it sounds right. Nobody listened (ASSUMED OK, UNVERIFIED by ear).
- The R12 audit's "~40 not authorized" count is the OwnerReference Sounds, not the game's sounds.
