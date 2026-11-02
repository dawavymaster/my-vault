---
title: "Battle Beast Ultimate 324 — 05 Build sheet"
tags: [battle-beast, ultimate, cutscene, build-sheet, phase-c, update-324]
date: 2026-10-24
status: phase-c-instructions
implementation: false
---

# 05 Build sheet — WORTHY ADVERSARY (324) "Clash in the Sun"

Related: [00 Master brief](00%20Master%20brief.md) · [04 Reconciliation](04%20Reconciliation.md) · [06 Build log](06%20Build%20log.md) · chapters [C1](chapters/C1%20Camera%20direction.md) · [C2](chapters/C2%20Battle%20Beast%20body%20animation.md) · [C3](chapters/C3%20Opponent%20and%20two-actor%20contact.md) · [C4](chapters/C4%20VFX%20and%20lighting.md) · [C5](chapters/C5%20Audio%20music%20and%20voice.md) · [C7](chapters/C7%20Technical%20implementation%20and%20data.md) · [C8](chapters/C8%20QA%20and%20acceptance.md)

The single ordered list Phase C follows. Where a chapter and this sheet differ, **this sheet wins** (04 gives the R-id). A step ends with its checkpoint; do not start the next step until it passes. Any deviation is logged in `06 Build log.md` (date, step, R-id or chapter section, before, after, reason).

## Part A — Rules for every step

1. Never save or publish. End with "Press Ctrl+S, then Publish."
2. **No uploads** of any kind. Ids: the `CinemaCues264` bank `B`, the existing `HeroVO_*` attributes, `VFXTextures181`, the `BattleBeast281Assets` meshes and textures.
3. Back up before editing an existing script: `ServerStorage.UltimateBackups/<Name>_pre324v` (never overwrite an existing backup); copy before/after sources to `RobloxGames/StudioBackups324v/`.
4. Studio safety: at most two agents; never start or stop Play; no calls while Studio is in Play (only `get_studio_state` about every 2 minutes); Edit harness sessions atomic (setup → commands → teardown in one call); no game-wide `GetDescendants`; no plugin-only property writes at runtime; Script Analysis off.
5. Never edit `SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`, `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323` or any Batman file; QA-CON-05 fingerprints them before and after.
6. Owner look rules: non-mesh effects only; warm, never white, never red; ≤ 3 lights, brightness ≤ 2, bloom threshold ≥ 1.25; letterbox 10 %; subtitles plain white only while a line plays; HUD hidden; no comic overlays; no gore.
7. Animation rules: 0 pops outside declared hit snaps; plants ≤ 0.05/frame and ≤ 0.10 total; tucked crouches; strikes 4–8 frames.

## Part B — Reference values

- **Clocks and events:** brief §8 (real t) and C7 §6.4 (the real ↔ τ table). τ(t) = t up to 6.40; 6.51 at 6.60; 6.70 at 8.50; 6.8375 at 8.75; 7.0875 at 9.00 (hold 3 frames); 7.3375 at 9.30 (hold 4 frames); t − 2.0292 after 9.3667; 15.9708 at 18.00.
- **Spaces:** O324 = (−90000, 1600, 90000); R = O324; A = O324 · Angles(0, rad(−33.69), 0). Key points brief §4.3 (F values as re-solved in step 6).
- **Set:** `ServerStorage.OnDemand310.BattleBeast281Assets` used in place (R-02).
- **Contract:** `Config.Heroes.BattleBeast`: Name "WORTHY ADVERSARY", AuthoredDuration = Duration = 18.0, ImpactAt = DamageAt = 9.30, Timing = nil, Staging = nil, clamp mappings, values per C7 §8.1; kill switch `BattleBeast324 = false`.
- **Thresholds:** brief §10 with C8 §3 (the matrix) and R-08, R-29.

## Part C — The build, step by step

### Offline (no Studio)

**1. Staging folder** `RobloxGames/Pending324/beast324/`: `src/` (modules), `data/` (spec and children), `cues/` (`Q.Beast324`, `Q.Beast324Thragg`), `edits/` (exact replacement texts for `UltimateConfig101`, `UltimateClient101`, `AssetStreaming310`, `CinemaCues264`), `tools/` (`gen_beast324.py`, the offline evaluators), `manifest.json` (bytes and FNV-1a 32 per file).

**2. Engine modules** (copies of the staged 323 sources, smallest diff; C7 §2–§5 and §9, C4 §8 items 1–15, C5 R-D1…R-D8, C8 §4.3–§4.4):
- `BeastChoreography324` (C7 §2: rate map with holds; arena/ruins static spaces; key clock per shot; actor key mapping; `scalePivot`; `spec.contacts`; the mace joint; validator);
- `BeastStage324` (C7 §3; reads `BattleBeast281Assets` in place; lighting per C4 §9.4 with `GlobalShadows` saved; `BeastSky324`, `BeastAir324`; props via `stage:Prop`);
- `BeastFX324` (C7 §4; C4 §8: `sky` row, `prop` tracks, `planeNormal`, `dir = "K-06"`, `ringFadeAbove`, TimeScale from `C.Rate`, light presets, `screen` flash rows, grade on real t, tier tables, witnesses, `BeastQA324FX`);
- `BeastDirector324` (C7 §5; lease `CameraLease324`; flashes from the list; end cover 17.50/17.80/18.00; Thragg table switch; equalizer R-D8; mace detach on the double; R-30 costume emitters off; R-31 Focus every frame; fallback; reason codes; kill-switch inert no-op);
- harness `BeastUltPreview324`, `QA324`, `ActorsShim324` (C8 §4).
Checkpoint: `stylua --check` and `selene` clean on every file (no new warnings beyond the 323 baseline); no mid-line `--` comments; no `rbxassetid` outside the allow-list.

**3. Data** `BeastData324` and children (`poses`, `beast`, `target`, `camera`, `fx`, `props`) from the chapter data blocks via **one parametric generator** `tools/gen_beast324.py` (inputs sB, sT-nominal, the G1 measurements; outputs the Lua). The joint solve of 04 §4: C3 geometry → C2 conformed (R-07, R-11, R-13, R-15, R-16) → C4 prop tracks and anchors → C1 lenses re-solved (R-10). Cue tables from C5 (R-24). Checkpoint: the offline evaluator (port of the composer maths) reports 0 frames over 30°/τ-frame outside declared snaps for both actors at sT 0.8/1.0/1.3/1.6/2.0, K-05/K-06 ≤ 0.2, plants inside tolerance, camera aim ≤ 6°/frame (S05 ≤ 9), position ≤ 2.5 studs/frame, QA-CAM-10 at 16:9, clearance ≥ 0.6 to the set model; StyLua parses every data file.

**4. Edits** (`edits/`): exact before/after strings for the four game edits (C7 §8.1–§8.4), with the expected bytes/FNV after each.

### Studio (only after main says "go")

**5. Start conditions and Step-0 re-check** (read-only, one call): Studio in Edit; fingerprints (bytes, FNV) of the protected modules and of `UltimateService101`, `UltimateConfig101`, `UltimateClient101`, `AssetStreaming310`, `CinemaCues264`, `CinemaAudio264`, `CinematicActors104`; does `Config.Heroes.BattleBeast` exist; `V132N.BattleBeast`; read `Cutscenes324`; the `BattleBeast281Assets` part list (36 folders, 168 MeshParts); `HeroVO_BattleBeast_Ability2` and `HeroVO_Thragg_Kill_2`/`Ability1` attributes; the `AssetStreaming310` BattleBeast rows. Mismatch → merge by hand, log.

**6. G1 measurements** (one atomic harness session on clones in Edit): Battle Beast's double scale sB and his mace joint (`MaceGrip135F`, part sizes); the target scale range; the sun search (C4 §9.9) → `ClockTime`/`GeographicLatitude` within 5° (accept ≤ 10°, log); sand heights at L1, L2, the sprint plants and the crater lip (raycasts on the set clones); NW column clearance at the measured sB (R-16); `Tool` cloning by `CinematicActors104` (R-12); the joint classes on both doubles (AvatarJointUpgrade); Disc/Outward emission orientation; whether `TimeScale` slows `Rate` emission. Write them into the generator's inputs and the build log; **regenerate the data** (step 3) and re-run its offline checkpoint.

**7. Install modules and data** (Edit): create the `src/` modules under `ReplicatedStorage.SpiderCombat`, `BeastData324` (+ children) under `ServerStorage.OnDemand310`, the harness under `ServerStorage`. Re-read each `Source`, compare bytes/FNV with the manifest.

**8. Harness gates in order** (C8; each a separate atomic session):
1. `validate` (strict) + the validator controls (known-bad mutations fail);
2. camera-only pass with coloured mannequins: QA-CAM-01…11 (geography and screen direction before any animation);
3. bodies B3–B6 effects off: `stepsTau`, `holds`, `stairs`, `plants`, `contacts` at sT 0.8/1.0/1.3/1.6/2.0 (+2.3/2.65 reported), `ballistic`, `overlap`, `setGeo`;
4. B1–B2, then B7–B9 likewise;
5. effects on: `hue`, `budget`, `timescale`, `fps` (30/60/144/irregular), `flash`, prop clearance;
6. lifecycle: interrupts (0.15, 1.0, 6.5, 8.0 late join, 8.99, 9.31, 13.0, 17.85), lease, fallback, missing assets, two runs identical, census empty.
A failure is fixed at its first failing stage (data → composer → stage/FX → director) and re-run. **Not run is not pass.**

**9. Game edits** (Edit, exact-string replacement, R-28 order): `AssetStreaming310` → `CinemaCues264` (`Q.Beast324`, `Q.Beast324Thragg`, `whomp` key) → `UltimateClient101` (`V132N.BattleBeast = {"BeastDirector324"}`) → `UltimateConfig101` (`-- 324v` block with the kill switch) → `Cutscenes324` (by analogy). After each: re-read, bytes/FNV vs `edits/`, `loadstring` compile check, QA-CON-01…05.

**10. Kill switch test** (QA-LIF-07): with `BattleBeast324 = false` the profile is absent and the director is inert; restore the attribute (absent = enabled).

**11. Full QA run** at the measured sB and every target scale; QA-ACC settings (ReducedFlashes, HitFlash false, CameraShake false, Subtitles false, Low quality, aspects, muted). Save JSON to `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/08 QA reports/`.

**12. Visual review** (QA-VIS) as far as Edit allows (no held-open captures; Edit captures do not render particles, so effect stills need the owner's Play session).

**13. Owner Play checklist** (C8 §8; the owner presses the keys; no agent starts Play). Before Play: set `BeastQA324 = true` (timecode and summary line). After each session: read the Output only once Play has stopped; clear the QA attributes before the owner saves.

**14. Close-out:** `06 Build log.md` complete; a `battle-beast-324-ult` section in `04 Characters and Pop Culture/SMASH Roster/Battle Beast.md` (the ultimate, its kill switch, and the voice-line correction R-05); one line in `99 Vault Administration/History/Timeline.md`; the owner report FIXED • IMPROVED • TESTED • FOUND • NEXT; "Press Ctrl+S, then Publish."
