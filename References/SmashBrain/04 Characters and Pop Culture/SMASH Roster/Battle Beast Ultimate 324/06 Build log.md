---
title: "Battle Beast Ultimate 324 — 06 Build log"
tags: [battle-beast, ultimate, cutscene, build-log, phase-c, update-324]
date: 2026-10-24
status: installed-in-edit, edit-qa-passed, awaiting-owner-play
---

# 06 Build log — WORTHY ADVERSARY (324) "Clash in the Sun"

Related: [05 Build sheet](05%20Build%20sheet.md) · [04 Reconciliation](04%20Reconciliation.md) · [C7](chapters/C7%20Technical%20implementation%20and%20data.md) · [C8](chapters/C8%20QA%20and%20acceptance.md)

## Phase A–B (2026-10-24, offline, no Studio calls)

- **Brief, chapter plan, ledger plan** written by the lead.
- **Eight chapters** by eight professional subagents in parallel (camera, Battle Beast animation, opponent and contact, VFX and lighting, audio, film/comic references, technical, QA): ≈ 64,000 words of prose plus complete data blocks.
- **Ten ledgers** by ten subagents: **2,683 notes**, every batch path exactly once (script gap check: 0 missing, 0 duplicates, 0 extra). Verdicts: 631 APPLIED, 176 CONSTRAINT, 356 REFERENCE, 6 SUPERSEDED, 1,514 NOT-APPLICABLE. Matrix: `ledgers/00 Application matrix.md`; questions: `ledgers/01 Open questions.md`.
- **Reconciliation** (`04`): 31 R-decisions; three owner questions with defaults.

## Phase C offline (steps 1–4, 2026-10-24)

Staging folder: `RobloxGames/Pending324/beast324/` (46 files, `manifest.json` with bytes and FNV-1a 32 per file).

| Step | Result |
|---|---|
| 2 Engine | `BeastChoreography324` 102,256 B · `BeastStage324` 13,647 · `BeastFX324` 49,296 · `BeastDirector324` 33,522 · `BeastUltPreview324` 32,644 · `QA324` 43,460 · `ActorsShim324` 3,320. Copies of the staged 323 sources with the C7/C4/C5/C8 diffs (per-module diff summary in `README.md`; field list in `SCHEMA.md`). `stylua --check` clean; selene: 2 errors and 12 warnings, all inherited from the 323 baseline, none new. No mid-line comments, no remotes, no Animation instances; the only asset id is the existing vignette. |
| 3 Data | One parametric generator `tools/gen_beast324.py` (inputs `tools/g1_inputs.json`, sB 1.12) writes `data/BeastData324.lua` + `poses`, `beast`, `target`, `camera`, `fx`, `props`, and `cues/Q_Beast324.lua`. Joint solve per 04 §4. Offline checkpoint (`tools/check_beast324.py`, a Python port of the composer maths, **not Luau**): at target scales 0.8/1.0/1.3/1.6/2.0 (and 2.3/2.65 reported) **0 τ-frames over 30°** for both actors (worst 25.8° / 25.5°; slow window 17.9°; root ≤ 20°); **K-05/K-06 gap 0.000**, arms 176° apart, no drift in the holds; plants worst 0.003/frame; camera worst 2.34°/frame and 0.88 studs/frame; clearance to the set model ≥ 1.40 (0.78 at 2.0); cuts on frames 18, 156, 264, 396, 525, 573, 633, 705, 783, 876; QA-CAM-10 passes at 16:9 at all scales; the strict validator rules reproduced offline give 0 errors. Warnings (reported): crater 2.75 / 3.62 from X and R4 extra velocity 14.4 at 2.3 / 2.65. |
| 4 Edits | `edits/*.edit.json` (exact old → new pairs) and `edits/after/*.lua` on the staged 323 bases: `UltimateConfig101` 37,290 → 38,689 B (e6bbf448), `UltimateClient101` 65,972 → 66,080 (8422227a), `AssetStreaming310` 6,178 → 6,207 (d956617a), `CinemaCues264` 98,330 → 110,391 (34c6912e). `Cutscenes324`: format unknown offline; edited by analogy in Studio. |

### Deviations recorded offline (before → after, reason)

| Item | Before | After | Reason |
|---|---|---|---|
| sB | 1.5 (brief), 1.18 (C2) | 1.12 (to be measured) | R-01 |
| Set | copy into `Beast324Assets` | `BattleBeast281Assets` in place | R-02 |
| Sky | 281 two-moon sky | stock sky, FX-SUN | R-03 (never uploaded) |
| Launch / K-05 root | brief ≈ (0, 58, −18); C3 R7 for sB 1.5 | solved jointly; R7 scaled by sB/1.5 (0.048 off); launch on x 0 | R-07 |
| Haymaker | C3: 6-frame strike after 9-frame cock | 7-frame strike after 8-frame cock; own slerp layer | validator 150°/key rule and pops; still 4–8 frames |
| K-06 reaction | `Middle` on the arms | arms not driven by the clip | 44°/frame flip (R-14) |
| Sprint | x = 0 | bowed to x +1.0 past the NW column | R-16 |
| S04 | vFOV 44.12, roll 6.98 | vFOV 38.3, roll 8.2, `rollOk` | R-10 re-solve on final tracks |
| S07 | — | turned 20°; punch keyed at τ 8.6708 | clearance at sT 2.0; punch keys are τ |
| Spec rows | impulses 4 | + 1.4333 and 8.6708; `sprintPlants` added | validator rule 7 |

### Open before Studio

1. **Feet on the sand:** 8 long plants cannot keep a rigid R6 foot within −0.10/+0.06 of the offline sand estimate (worst −0.29/+0.25). Needs the G1 sand heights (`tools/g1_query_points.json`) and toe-off take-overs; regenerate.
2. G1 inputs that trigger regeneration: sB, sand heights (L1, L2, sprint plants, crater lip), NW-column clearance, sun direction.
3. Engine assumptions G1 must confirm: Disc/Outward emission plane, `TimeScale` vs `Rate` emission (`consts.rateByTimeScale`, default off), FX-SUN visibility at 300 studs (Beam fallback present), slab tilt sign, `Tool` cloning, joint classes.
4. The mace detach/anchor is engine-side and untested offline.

## Phase C in Studio (2026-10-24, Edit only; no Play started, nothing saved, published or uploaded)

**Step 5 (re-check).** Studio in Edit. Live `UltimateConfig101` 37,290 B and `CinemaCues264` 98,330 B equal the staged bases; `AssetStreaming310` (6,446) and `UltimateClient101` (63,865) had moved on, but every anchor was found. **`Cutscenes324` is now the single source of director chains** (`UltimateClient101` and the HEROES menu read `M.Chain`/`M.Has`), so the planned `UltimateClient101` edit was **dropped** and the `BattleBeast` row went into `Cutscenes324` instead (it also lights the owner's CUTSCENE badge). `BattleBeast281Assets` present (35 folders, 168 MeshParts). `HeroVO_BattleBeast_Ability2`, `HeroVO_Thragg_Kill_2` and `HeroVO_Thragg_Ability1` all exist. No Battle Beast profile existed.

**Step 6 (G1).**
- sB = **1.12** on the dressed live double (harness setup).
- Sun: grid search of `ClockTime`/`GeographicLatitude` against the planned direction → **ClockTime 15.88, latitude −7.4, 0.11° error** (written to `g1_inputs.json`, data regenerated).
- Sand heights: **not measurable** — the 281 merged meshes have Box collision hulls (raycasts hit bounding boxes), and switching clones to PreciseConvexDecomposition did not finish inside one Edit call (one attempt timed out with "Target is not reachable"; the temp folder was gone afterwards). The generator keeps its offline set model, which reproduces `ruins.py` from its own seed.
- NW column clearance: same limitation; the sprint keeps its R-16 bow to x +1.0.

**Install** (fetched from the staging folder over a local HTTP server, then re-read): the four `Beast*324` modules in `RS.SpiderCombat`, `SS.OnDemand310.BeastData324` (+6 children), `SS.BeastUltPreview324` (+`QA324`, `ActorsShim324`). Bytes and FNV equal the manifest.

**Fixes found by the Studio harness** (before → after, reason):

| # | Where | Before | After | Why |
|---|---|---|---|---|
| S1 | `BeastChoreography324` validator rule 7 | ignored the target's bind-time shift | adds `scaleShiftAt` on shifted segments | false "position jump 0.285 at 7.3375" sent the director to the minimal fallback |
| S2 | composer + data | mace frozen at the release (1.80) | `consts.maceAnchor = 1.50`: anchored when the head bites the sand, the fist keeps the grip to 1.80 | R-11; plant probe saw 0.126 of head drift |
| S3 | `QA324.geo` | acos of the trace | atan2(sin, cos) | float32 noise read identical poses as 0.056° turns inside the 9.00 hold |
| S4 | data snaps | — | `{beast, Left, 7.0708, 7.1042}` declared; jitter skips declared snaps | the K-05 jab meets the dive fist and rebounds (a hit reversal, counted as jitter) |
| S5 | haymaker (K-06) | an 11-frame continuous swing (the "load" was mid-swing) | the right arm stays cocked back through the clash (−77 → −75), then an **8-frame strike** via a mid key; strike window from 7.2042 | owner 4–8-frame rule; the first fix pushed the fist 0.43 into the chest in the follow-through, so the solve keeps C2's proxy for the end pose |
| S6 | `QA324.punch` | Euler-X heuristic | strike frames about the contact axis; held cock counts as anticipation | the old probe could not split cock from strike |
| S7 | `QA324.onset` | gated K-05 too | gates K-06 only | K-05 is a mutual strike (the opponent's own punch turns its torso) |

**Game edits** (backups `UltimateBackups/*_pre324v`; exact-string replacement; each re-required on a clone):
- `AssetStreaming310` 6,446 → 6,475 B (`BattleBeast={"BeastData324"}` in the data list; the folder row already had `BattleBeast281Assets`);
- `CinemaCues264` 98,330 → 110,391 B (`Q.Beast324`, `Q.Beast324Thragg`, `whomp`);
- `UltimateConfig101` 37,290 → 38,689 B (`-- 324v` block: `WORTHY ADVERSARY`, Duration 18, DamageAt = ImpactAt 9.30, kill switch `BattleBeast324 = false`);
- `Cutscenes324` 3,639 → 3,790 B (`BattleBeast={"BeastDirector324"}`).
After sources: `RobloxGames/StudioBackups324v/`.

**QA (05 steps 8, 10, 11)** — full results in `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/08 QA reports/2026-10-24 edit-harness suite.json`:
- **Motion, every target scale 0.8 / 1.0 / 1.3 / 1.6 / 2.0 / 2.3 / 2.65:**
  - **0 pops** (frames over 30° per τ-frame), both actors. Worst steps 25.1° (Battle Beast) and 25.5° (target).
  - 0 jitter, 0 stutter steps in the slow window, holds frozen.
  - **Plants 13/13.**
  - **K-05 and K-06 land** (lowest −0.01…−0.07 and −0.03…−0.12).
  - Ballistics physical; no overlap.
- **Camera:** all 10 cuts on their frames; 0 aim steps over 6°; 0 position steps over 2.5 studs. **The S04 splash frame passes QA-CAM-10 at 16:9, 4:3, 21:9 and 19.5:9**, with the sun 2.4° under the axis, between the fighters. Screen direction passes.
- **Effects:** the hue (no-red) probe passes; peak 328 particles; both flashes are warm, latched and never early on rewind; TimeScale follows the rate; 30/60/144/irregular frame patterns give 0 mismatches.
- **Lifecycle:**
  - Interrupts at 0.15 / 1.0 / 6.5 / 8.99 / 9.31 / 13.0 / 17.85 all restore everything (Lighting equal, census empty).
  - An injected camera fault, a foreign camera lease, missing data (minimal fallback) and missing assets (stand-ins) all pass.
  - Two runs are identical.
  - **Kill switch: the director is inert and the profile absent.**
  - The real config path plays the full cut.
- **Performance:** director 0.20 ms average, 0.35 p95, 1.35 max; composer 0.05 average; `new()` 35 ms.
- **Protected modules byte-identical before and after.**

**Reported, not gated:** the onset heuristic at scales 0.8 / 2.3 / 2.65 (the data starts the reaction on the contact frame at every scale; the probe's baseline velocity rises with the scale ramp). The S04 orbit eases below 10°/s from τ ≈ 7.6 into the splash hold (C1's design). The S04 lens (r 40, y 8.7) is outside the conservative 281 camera-safe volume, but the analytic columns are clear. Feet on mound #5 (offline model: 8 long plants within −0.29/+0.25 of the sand). Mesh-accurate set and crater probes did not run (Box collision on merged meshes).

**Not verified:** anything in Play (sound, particles on screen, the live T trigger, the mace on a real double in a match, Thragg's line); visual stills (Edit captures do not render particles; no held-open captures).

## The owner's Play checklist (you press the keys; read the Output only after Play stops)

Before Play: on `ReplicatedStorage.SpiderCombat` set attribute `BeastQA324 = true` (shows a timecode). Clear it before saving.

**Session A — the cut (about 10 min).** Pick Battle Beast, charge T, use it on a bot.
- **0–2.6 s:** he flies over the colosseum wall against the sky and lands on his feet and his mace head (sand bursts). He lets go of the mace, which stays standing in the sand, then snaps his head up.
- **2.6–4.4 s:** the foe hangs high beside the sun, then tips into a dive, fist forward.
- **4.4–6.6 s:** wide pull-back. He sprints under the stone lintel and launches; rocks tear out of the sand.
- **6.6–8.75 s:** slow motion. The camera arcs around them; rocks hang in the air. It lands on the comic splash: Battle Beast lower left with his right arm cocked, the foe upper right, the sun between them. No white blow-out.
- **9.00:** fists meet (a small warm flash, ring, freeze).
- **9.30:** his right haymaker hits the chest. Bigger flash and boom, the damage lands here.
- **9.5–10.5:** the dust dome rolls over the arena, a column cracks, the foe crashes into a crater.
- **10.7:** he lands three-point, walks to the rim, roars (sand pushed outward).
- **End:** the line "I was promised a true fight." over the final image, then a black fade back to gameplay at 18 s.
- Also check: no blood or red effects anywhere, feet don't slide, nothing twitches.

Then repeat with:
1. a Thragg target, if one can be chosen; Thragg's line "You were never a rival." should play at about 2.7 s;
2. a big target (a giant ability, or a Brute or Colossus in Survival);
3. a caped hero.

**Session B — settings (about 8 min).** REDUCED FLASHES on (warm vignette pulse instead of flashes), CAMERA SHAKE off (no shake; the S04 orbit stays), low graphics, subtitles off.

**Session C — interrupts (about 8 min).** Press Esc at about 6 s, reset mid-scene at about 12 s, then T again after respawn. Each time the camera, HUD and lighting must come back cleanly.

Kill switch if needed: attribute `BattleBeast324 = false` on `RS.SpiderCombat.UltimateConfig101` (new servers), which puts Battle Beast back to no T. Full revert: restore the four `_pre324v` backups.

**Press Ctrl+S, then Publish.** Nothing was saved or published by this build.
