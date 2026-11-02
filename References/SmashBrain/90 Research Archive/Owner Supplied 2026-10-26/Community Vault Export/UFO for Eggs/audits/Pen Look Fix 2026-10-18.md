> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Pen look fix (owner screenshot, 2026-10-18)

Owner note: "this is what it looks like for me, i also just fell through the map idk how. Compare to TAE and keep working".

| # | Item | Change (file) | Status |
|---|------|---------------|--------|
| 1 | Labels overlap (COLLECT sign vs pet / egg tags) | UfoPlot.luau: `P.obstacleBox` = screen box of the COLLECT banner; the tag declutter hides any pet or egg tag that would overlap it. Pet and egg tags were already declutter-hidden against each other. | ASSUMED (file side, check.ps1 petwalk/config pass; no Studio shot) |
| 2 | Animals stack / clip / leave the ground | UfoPetWalk.luau: `separateWalker` pushes each walker out of pen mates (radii + C.PET_WALK.SEP_GAP 1.0), only where the point stays inside the pen. Floor snap: one ray down per animal at add time, drop/rise <= 1.5 studs. | ASSUMED (no Studio run yet) |
| 3 | Animals too big for the pen | UfoConfig.luau: C.EGGS.PEN_SCALE.GLOBAL 0.72 (Common ~4 studs, Secret capped ~17, CAP_STUDS 24 -> 17); the cap no longer floors at 1. Pen-only; carried eggs unchanged. TAE comparison numbers not re-measured. | ASSUMED |
| 4a | Grass too bright / neon | UfoWorldBuilder.luau: COL.Lime and COL.FarmLime AAE927 -> 9DCB52 (V 0.91 -> 0.80, S 0.84 -> 0.60). Lighting and Sky untouched. | ASSUMED (needs builder + screenshot vs TAE) |
| 4b | Owl wing glow blinding | UfoModelBuilder.luau AuroraOwl: WingBand/WingBand2 Neon removed (flag "mn" -> "m"), Crest Neon removed. Needs UfoAssets rebuild in Studio. | ASSUMED |
| 5 | Fell through the map | No void catch existed. UfoPlotServer.luau: fall-through net every 0.5 s, root Y < C.WORLD.VOID_Y (-60) -> Humanoid.Health = 0 -> respawn at own pen. Root cause NOT found: no floor gap was located in code yet. | Net: ASSUMED. Cause: UNVERIFIED |
| 6 | Egg nest disc floating / flat | UfoWorldBuilder.luau: Nest and NestIn moved up so they sit on the pen base top (0.15). | ASSUMED |

Tests: local/run_tests.luau pen-scale expectations moved to GLOBAL 0.72 (config_g PASS). UfoPlotServer migrated-pet clamp 0.8 -> 0.5.

Open:
- sfx_lint FAIL (66 problems): sound keys used by UfoRun / UfoEscape / UfoPlot that are not in C.SFX. These are other seats' uncommitted edits, not from this change.
- UfoPetWalk.luau and UfoPlot.luau carry the other seat's uncommitted hardening. This seat's hunks are in them too. Not committed here.
- Studio: the lock was held by system-test-a-r2 when this seat tried to take it. No install, no PrintWindow shots, no selftest in this pass. Everything above is ASSUMED until a Studio run.
