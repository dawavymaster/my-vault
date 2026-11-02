---
title: "Battle Beast Ultimate 324 — 04 Reconciliation"
tags: [battle-beast, ultimate, cutscene, reconciliation, update-324]
date: 2026-10-24
status: phase-b-reconciled
implementation: false
---

# 04 Reconciliation

Related: [00 Master brief](00%20Master%20brief.md) · [01 Chapter plan](01%20Chapter%20plan.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [05 Build sheet](05%20Build%20sheet.md) · [Application matrix](ledgers/00%20Application%20matrix.md) · [Ledger open questions](ledgers/01%20Open%20questions.md) · chapters [C1](chapters/C1%20Camera%20direction.md) · [C2](chapters/C2%20Battle%20Beast%20body%20animation.md) · [C3](chapters/C3%20Opponent%20and%20two-actor%20contact.md) · [C4](chapters/C4%20VFX%20and%20lighting.md) · [C5](chapters/C5%20Audio%20music%20and%20voice.md) · [C6](chapters/C6%20Film%20and%20comic%20reference%20breakdowns.md) · [C7](chapters/C7%20Technical%20implementation%20and%20data.md) · [C8](chapters/C8%20QA%20and%20acceptance.md)

Phase B produced eight chapters (≈ 64,000 words of prose plus data) and ten ledgers covering **2,683 notes, every batch path exactly once** (gap check: 0 missing, 0 duplicates, 0 extra; 631 APPLIED, 176 CONSTRAINT, 356 REFERENCE, 6 SUPERSEDED, 1,514 NOT-APPLICABLE). This document decides every conflict, open question and proposal, in R-ids the build sheet cites. Where it changes the brief, the brief is read as amended.

## 1. Governing rules applied

- Owner rules first; then the brief's locked items; then this document; then the chapters; then the ledgers (brief §11).
- Locked items survived intact: K (0, 28, 0); the rate map and both holds; every L event (cuts, launch 6.20, clash 9.00, blow 9.30 = DamageAt, roar 13.30, cover/restore/end); Duration 18.00; the opponent decision; the screen-direction law (with R-08's clarification).
- The vault compliance checklist's TIMING-03 (hit-stop ≤ 2 frames), TIMING-04 (slow motion ≤ 1 s), CAMERA-02 (4°/30 fps) and the "~40 s" length line are **overridden for this cut by the owner's own request and the brief** (ledgers L01-0168 Appendix A, L08b; C8 table). They are reported, not failed. The final, decisive punch (K-06) runs at full speed, satisfying O-10.

## 2. Decisions (R-ids)

### 2.1 Facts that changed the plan

| R | Finding | Decision |
|---|---|---|
| **R-01** | Battle Beast's scale: C7 reads 1.12 (Catalog135F, applied on equip by ExpansionCombat089; ≈ 5.6 studs tall); C2 measured the template's Motor6Ds at 1.18; brief assumed ≈ 1.5. Thragg is 1.08. | **G1 measures the live double** (`Model:GetScale()` and Torso.Size.Y/2). The data generator is parametric in sB (and the target scale sT); the shipped data is generated at the measured sB. Default 1.12. C2's runtime height shift `dy = 3·(sB − sB_data)` stays as the guard for skins/abilities that change it in Play (Bloodlust ×1.12 is a V buff, not active during T: no change). |
| **R-02** | `BattleBeast281Assets` already lives at `ServerStorage.OnDemand310.BattleBeast281Assets` (36 folders, 168 MeshParts with Offset/Role attributes; textures present). | **Reuse it in place, read-only; no copy.** `Beast324Assets` is not created (no duplicate 137 parts, no extra streaming). The stage reads the ruins groups and clones the props from the 281 folder. The 281 mesh-VFX groups (RoarCone, ShockRing, ImpactStar, DustWall, SandBlast, HeatShimmer, RageEyes) and the 281 Mace are never placed. `AssetStreaming310`: `Folders.BattleBeast` must contain `BattleBeast281Assets` (add it if absent; Phase C reads the live line); the data list gains `BeastData324`. Supersedes brief §4.2/§9.1 "copy into Beast324Assets" (ponytail: reuse beats copy). |
| **R-03** | The 281 sky textures were never uploaded; there is no 281 Sky. 281's sunset Ambient/ColorShift/Decay are red hues (9–13°). | Stock sky with `CelestialBodiesShown = false`, `BeastAir324` atmosphere and lighting colours with hue ≥ 24° (C4 §2.5, §3.1), FX-SUN as the visible sun. **No moons.** Brief §3.5 and C1's backdrop audit read accordingly. |
| **R-04** | Battle Beast has no `Config.Heroes` entry today, so his T is refused ("charge saved"); no director is routed for him. | The `-- 324v` block **creates** `Config.Heroes.BattleBeast` (C7 §8.1). Kill switch `BattleBeast324 = false` returns him to "no T" (exactly the old behaviour). Range/aim/damage values per C7 §8.1 (the roster default used for new cinematic heroes). |
| **R-05** | Battle Beast has five live voice lines (batch 4, 2026-10-21); Thragg's batch 5 is newer than the offline save. All are owner-kept `ivc` takes (323 decision O-1). | Use `HeroVO_BattleBeast_Ability2` "I was promised a true fight." at 14.65 (vol .70, plain-white subtitle of its exact text). When the target is Thragg **and** the attribute exists, add Thragg's line at 2.70 (`Q.Beast324Thragg`, C5). `BEAST324_VO = true` gate kept. Nothing is uploaded. Brief §2 and `99 Vault Administration/History/Open issues.md` (2026-10-17) are corrected in the close-out. |
| **R-06** | The 323 camera clamps τ into the shot's real bounds, which would freeze every shot after 8.75 (τ runs 2.03 s behind). | C7 §2.6: each shot has a key clock (`clock = "tau"` keys within [Tau(t0), Tau(t1)], or `"real"`); actors are always sampled on τ. C1: every shot is `real` except S05 (`tau`, so the lens freezes with the punch in both holds). |

### 2.2 Choreography and contact

| R | Conflict | Decision |
|---|---|---|
| **R-07** | Launch velocity: brief ≈ (0, 58, −18); C2 solved (−0.028, 52.2, −16.1); C3 needs his root at x ≈ 2.14 at K-05 (R7 of C3 §4.3). | **C3 owns the contact geometry; C2 conforms.** The launch is re-solved jointly with lateral drift (vx ≈ +2.4) so C3 R1–R8 hold; C1 re-solves its lenses by its §4.3 rule from the final tracks. The brief's ≈ values are informative only. |
| **R-08** | QA-CAM-06 read literally fails after K-05 (the foe is driven back along −z). | The law applies to each body's **direction of travel up to 9.00**; from 9.00 the foe's expected sign flips (he travels with Battle Beast's force). C8's `direction` probe implements the flip. |
| **R-09** | S04b "fists 0.5 studs apart at 8.40–8.75" is geometrically impossible (≈ 20 studs apart then). | **S04b dropped.** S04's push-in 8.40–8.75 carries the anticipation; the fists meet at full speed in S05. |
| **R-10** | S04 lens: from the brief's nominal lens the sun falls below Battle Beast. | **C1's S04 is adopted**: arc on real t ending at A (44.13, 4.98, −0.46), aim (0.44, 29.26, −1.91), vFOV 44.12, authored roll +6.98°; sun ≈ 3° under the axis, between the torsos; Battle Beast's torso in the lower-left cell, the foe's in the upper-right cell at 16:9. C1 re-solves the exact numbers with the final tracks (same method). Brief §6 S04 text ("14° under", "near (30, 1.5, 2)", "column tops at the edges") is superseded; the arcade rim and the hanging rocks carry the ruins in the splash. Wider aspects: horizontal FOV held constant (C6 Q3). |
| **R-11** | Mace: brief says detach at the release; C2 detaches at the contact (1.50) so the head never drifts, the hand letting go at 1.80. | **C2's sequence**: feet 1.4333, mace head bites at 1.50 (anchored then), hand on the grip until 1.80, fist opens. The fallback (palm three-point, mace hidden on the double) is a data variant selected by the director if the mace joint is missing or fails QA. |
| **R-12** | Held weapons: brief §3.3 "kept" vs §9.2 "hide held weapons"; C3 wants hand tools hidden on the foe; C7 hides nothing. | **Nothing worn is hidden.** `Tool` instances are not part of the double (verify in G1; if `CinematicActors104` clones them, they are hidden on the double only). Welded costume weapons stay; a fist/weapon overlap at K-05 on a weapon-carrying target is **reported** (QA-ANI-12 FOUND), never hidden (323 rule "report prop overlaps, never hide props"). |
| **R-13** | Sprint clip: brief "Run2 legs" fails QA-ANI-01 (38.9°/frame). | `LocoPack322/Run` (4/3) on the upper body, keyed legs with 3–4-frame plants (C2). Cruise 21.6 studs/s. |
| **R-14** | Opponent physics and reaction. | g = 36 for the knock-down arc; the crash at K-07 is a declared impulse boundary outside a hold (whitelisted); K-06 reaction `HitPack323/Middle` at 0.65× (mask without Root) under the `TG_HIT` key layer; `DownedHit` guarded by QA-ANI-13 (fallback mask Neck only). C3's added poses are accepted. |
| **R-15** | Crater and the Rim stance: C3 moves/scales the crater with the body (cs = max(1, 0.9 s), centre z = −21.0 − 2.5 s); C4 kept scale 1.0; the Rim (0.6, 0, −18.5) sits inside the 1.18-high lip (C8). | **C3's moving/scaling crater.** Battle Beast's three rim steps and the K-12 stance are re-solved to land **on the lip's measured surface** (G1 raycast on the crater prop at its scaled pose), outside the hollow; sole heights come from the raycast. The sand mound under L1 (C1 Q6): plants on the measured sand height (G1 raycast). |
| **R-16** | Sprint clearance at the NW column (L07b-0140): his arm reaches the column surface at the larger scale. | Bow the sprint path to x ≈ +1.0 between z 52 and 40 unless G1 measures ≥ 0.3 clearance at the measured sB (QA-ANI-13). |
| **R-17** | Target scale for airborne contacts. | C3 §5 rule: 323's floor-pivot scaling disabled on airborne segments (`scalePivot` opt-in per segment, C7); a constant 3D shift puts the foe's fist on K, a linear ramp between the holds meets Battle Beast's natural fist; contacts exact at 0.8–2.65; warnings at 2.3–2.65 reported (`C3-SCALE-WARN`). S02 and S05 lenses scale with sT (C1 Q3). |

### 2.3 Effects, light and sound

| R | Decision |
|---|---|
| **R-18** | Grade on **real t** (cuts and the slow ramp are real-time events) (C4 c7). Particle `TimeScale = clamp(C.Rate(t), 0.05, 1)`, 0.05 inside holds; streams multiply `Rate` by TimeScale if G1 shows the engine does not slow emission. |
| **R-19** | The clash ring seen edge-on from the S05 lens (L03, L04 proposals): the bright ring of FX-CLASH is **camera-facing**, the crescents and sparks stay in the plane across the axis; check stills at 9.00, 9.0167 and 9.0667. |
| **R-20** | Debris2 (red-brown) excluded (C4); props are reported by QA-VFX-07, not gated. `ringGroundBig` fully faded (transparency ≥ 0.9) before radius 58 (L07b, L08b). One wind direction (sun side toward +x) for FX-WIND, the mane and any cape. |
| **R-21** | FX-SUN: particle flare at 300 studs along the sun direction, normal blending, pale tawny core ≤ (255, 232, 190); fallbacks 160 studs, then a camera-facing Beam. G1 sun search (C4 §9.9) in the harness, never at runtime; accept up to 10° from the planned direction and log it (the drawn sun uses the planned direction, so the splash framing holds). |
| **R-22** | The 9.00 flash is fainter and smaller than 9.30 (L02 Q3), both within QA-VFX-02; flashes become a list (`screen` rows) with their own latches. ReducedFlashes uses the warm vignette (72, 52, 30). |
| **R-23** | The launch pit (second crater copy at L, scale 0.6): yes. Landed rocks stay as rubble until the restore at 17.80. Every bright ring has a dark warm twin. |
| **R-24** | Audio: C5's `Q.Beast324` and `Q.Beast324Thragg` adopted; director requests R-D1…R-D7 adopted; **R-D8 (slow-motion equalizer) adopted** (inside the CinemaAudio264 folder, removed at 8.75). `whomp` added to `B` as a key of an existing Sound135 id. Music remains a named gap. |
| **R-25** | Engine additions requested by C4 §8 (items 1–15) adopted into `BeastFX324`/`BeastStage324`/director, each as the smallest diff on the 323 copy. `BeastQA324FX = false` (Studio only) gate. |

### 2.4 Technical

| R | Decision |
|---|---|
| **R-26** | Events stored in real t, `C.EventsTau` for bodies (C7 Q3). land1 = 1.4333 (frame 86). Contact τ values stay on the quarter-frame τ grid (7.0875 etc.); they fall on rendered real frames. Strike constraints use `hold = 0` (τ already freezes in the holds). |
| **R-27** | Caster key: data uses `beast`; the composer copy maps it to its internal `spider` key once at load (C7 §2.8). Contacts K-05/K-06 come from a `spec.contacts` block; 323's near-miss search and 0.8 dip are deleted. |
| **R-28** | Install order (C7 §11): streaming row, then `CinemaCues264`, then the client line, then the config block, then `Cutscenes324` (format read live; edit by analogy with an existing entry, or none if it derives its list from the client/config). Backups `UltimateBackups/<Name>_pre324v`. |
| **R-29** | Interrupt tests add 0.15 and 17.85 (L07b); late-join test at 8.0 inside the slow window (L02); a rock-to-body drift check during 6.60–8.50 (L02). Run identity is keyed per run so a late cleanup can never undo a newer run (L08a). |
| **R-30** | Doubles: Trails and ParticleEmitters inside the cloned costumes are disabled after placement (the 127,000-stud move would draw a world-long ribbon) and restored with the double's destruction (L07b-0128). QA-VFX-07 applies to the cut's own emitters only. |
| **R-31** | `Camera.Focus` written every frame (actor and FX lights stay prioritised) (L09-0135). `PreloadAsync` runs at module load, outside `new()`, without SurfaceAppearances (L09-0168). Particle presets set `VelocityInheritance = 0` and `WindAffectsDrag = false` explicitly (L09). Looped beds are destroyed with their folder; `PlayOnRemove` stays false. |

## 3. Ledger proposals

Adopted: every proposal above that carries an R-id (R-08, R-16, R-19, R-20, R-22, R-29, R-30, R-31), the greyscale stills of the splash and the hits (QA-VIS), the S04 staggered changes (hold FOV until 7.60, then ease FOV and roll together into 8.10; L01 Q4), per-random-family seeds in `fx` (L07a Q1), the missing-face check from below for slabs/debris/crater in G1 (L07a Q5), the coloured mannequin faces in the camera-only pass (L04 Q4), the final-hold and cut-continuity probes (L08b).

Rejected, with reasons: lowering the holds to 2/3 frames (locked; the owner liked "boom boom bam" with hit-stops); a phone-speaker listening pass as a gate (reported only: no device in the loop); removing the sand mound mesh (it is set dressing; we plant on its measured height instead); a hard 1.5 ms Edit-frame gate near contacts (Edit timing is host-noisy, 323 FOUND 2; flagged for Play).

All other ledger open questions are answered by the writer's default (listed in [01 Open questions](ledgers/01%20Open%20questions.md)).

## 4. Hand-off (⟂) replacements

Every `⟂` in the chapters resolves to the jointly solved data set built in step 6 of the build sheet (one generator, `tools/gen_beast324.py`, owning all tracks): C3 contact geometry first, C2 conformed to C3 §4.3 R1–R8, C4 prop tracks and FX anchors from those tracks, C1 lenses re-solved from those tracks by C1's §4.3 method, C5 events from the same event table. The generator prints the residuals; the build log records them.

## 5. Decisions that need the owner (defaults stand until he answers)

| # | Question | Default |
|---|---|---|
| O-1 | Battle Beast's closing line "I was promised a true fight." (the only line that fits the window). | Keep it; `BEAST324_VO = false` removes it. |
| O-2 | Drop `BattleBeast281Assets` mesh-VFX groups from the stream once 324 is accepted? | Keep the folder as is (nothing deleted). |
| O-3 | The comic's two moons are not available (the 281 sky was never uploaded). | Stock sky, no moons. |

## 6. Consistency check

- Times: every chapter uses the brief §8.3 real times and the §8.2 τ table (C7 §6.4 conversion table is the single source).
- Ids: shots S00–S09 (S08 split into S08a/S08b at 13.05; no S04b); contacts K-01…K-12; FX ids as C4.
- Budgets: peak ≈ 270 particles (Low ≈ 140), ≤ 3 lights, bloom threshold 1.4, flashes ≥ 0.78 transparency.
- Words: chapters C1 ≈ 9,000, C2 ≈ 8,950, C3 ≈ 9,300, C4 ≈ 10,300, C5 ≈ 8,100, C6 ≈ 6,800, C7 ≈ 8,100, C8 ≈ 7,600 (prose); ledgers 2,683 entries.
