---
title: "Battle Beast Ultimate 324 — Ledger 03 (VFX, AI authoring, R6 curriculum, directed production, non-mesh production)"
tags: [battle-beast, thragg, ultimate, cutscene, phase-b, ledger, update-324, vfx, r6, non-mesh-vfx]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 03 — VFX, AI authoring, R6 curriculum, directed production, non-mesh production (batch B03)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [C4 VFX and lighting](../chapters/C4%20VFX%20and%20lighting.md) · [batch list](../ledger_batches/batch_03.txt) · precedent [Spider-Man 323 ledger 03](../../Spider-Man%20Ultimate%20323/ledgers/ledger_03.md)

**Batch:** B03, `ledger_batches/batch_03.txt`, 217 paths, entries L03-0001…L03-0217 in batch order, grouped under `##` folder headings. **Counts per verdict:** APPLIED 71 · CONSTRAINT 35 · REFERENCE 52 · SUPERSEDED 1 · NOT-APPLICABLE 58 (total 217; details in "Verdict counts" at the end).

Every note was read in full offline (no Studio, no web). Gists may echo the 323 ledger where it was accurate; every verdict, "Applies to", "How" and "Check" is written fresh for 324. Ids are the master brief's (S00–S09, B0–B9, K-01…K-12, events of §8.3) and C4's effect families (FX-SUN, FX-VAULT, FX-LAND1, FX-WIND, FX-SPRINT, FX-LAUNCH, FX-DIVE, FX-SLOW, FX-CLASH, FX-BOOM, FX-PILLAR, FX-CRASH, FX-LAND2, FX-ROAR, FX-SETTLE) with their row and layer names. "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation (04) decides. No entry claims media viewing: where a note reports sampled frames, the entry relies on the note's written observations only.

## 13 Tools and Plugins\Cinematic Atlas\Authoring tools

### L03-0001 · FX-CLASH, FX-BOOM
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\A practical Forge curve authoring workflow.md`
- **Gist:** Use Forge to answer one small timing question, such as an impact ring's expansion curve, comparing saved revisions under a fixed camera before adding layers.
- **Verdict:** APPLIED
- **Applies to:** FX-CLASH (`ringBright`, `ringDark`); FX-BOOM (`ringAcross`, `ringAcrossDark`, `shockFront`); C4 §1.7; BeastFX324 PRESETS; QA-VIS-02
- **How:** Forge is the authoring bench (brief §1.2-10, C4 §1.7). Phase C previews each ring PRESET alone in Edit mode from the S05 lens, comparing three revisions with equal lifetime (as authored, faster, slower start size to end size), judges whether the ring has cleared both fists by the end of the K-05 3-frame hold, then adds flare and sparks one at a time. Values are typed into PRESETS.
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0002 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI Blender scripts as reproducible authoring jobs.md`
- **Gist:** AI-written Blender scripts should be reproducible jobs with recorded version, inputs and outputs; a zero exit code never proves a correct look.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 324 builds nothing in Blender (brief §4.2: the 281 props are reused; no new mesh is expected). The "execution is not visual success" rule is carried by L03-0004.
- **Check:** —

### L03-0003 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI texture tools for surface detail and effect masks.md`
- **Gist:** AI material and mask tools give concepts; a usable effect mask needs directional shapes and negative space rebuilt under real alpha and moderation limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no texture is generated or uploaded (brief §1.2-3); C4 §1.3 uses 13 existing ids from `VFXTextures181`/`165` only.
- **Check:** —

### L03-0004 · S04, S05, global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\An AI review loop that produces falsifiable art decisions.md`
- **Gist:** Ask a reviewer a testable question about one named intention at a fixed camera and phase; findings split observation, requirement, hypothesis and a discriminating test.
- **Verdict:** APPLIED
- **Applies to:** S04 splash frame; S05 K-05/K-06; C8 §7 (QA-VIS); brief §11 protected items; QA-VIS-01, QA-VIS-02
- **How:** C8's defect log records each QA-VIS finding as observation → requirement threatened (for example "both fists and the sun core in the gap stay readable at 8.25") → hypothesis (halo opacity) → one-variable retest from the same shot camera, labelled still/sampled/continuous. Reviewers may not move locked items (DamageAt 9.30, holds, rate map) to fix a frame.
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0005 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Forge runtime contracts and the scale overload discrepancy.md`
- **Gist:** Forge's emit-with-scale overload drops its scale in source; a cancelled cinematic should end only its own effects, and restore must not wait on effect callbacks.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 (teardown), BeastDirector324 (restore); C4 §1.7; C7 §4–5; QA-LIF-02, QA-LIF-03, QA-VFX-05
- **How:** No Forge runtime ships and no `EmitModule` call is made (C4 §1.7), so the scale bug cannot bite. Transferable rule: BeastFX324 destroys only the carriers, emitters and prop copies it created, never a shared clear, and the director's restore under black at 17.80 runs on every path (interrupts at 1.0, 6.5, 8.99, 9.31, 13.0) without waiting for any effect to report finished.
- **Check:** QA-LIF-03, QA-VFX-05

### L03-0006 · FX-LAND1, FX-BOOM, FX-CRASH, FX-ROAR
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\From rendered frames to a verified flipbook contract.md`
- **Gist:** A rendered sequence becomes a usable flipbook only after framing, alpha, cell layout and phase checks at gameplay size over dark, bright and mid backgrounds.
- **Verdict:** APPLIED
- **Applies to:** `VFX_smoke_flip4x4` (Grid4x4, OneShot) in `dustFront`, `dustWall`, `dustColumn`, `roarSheet`; C4 §1.3; QA-VIS-02, QA-VFX-01
- **How:** Nothing is rendered; the check applies to the one existing flipbook id. Phase C inspects its first, peak and last cells at native size against the pale sky behind K and the ochre sand, and rejects it (fallback `VFX_smoke_puff`) if a late bright cell or an opaque fade square shows on the S06 dust wall or the S08b roar sheet.
- **Check:** QA-VIS-02, QA-VFX-01

### L03-0007 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\INDEX.md`
- **Gist:** Index of eight authoring-tool studies with word counts, a reading order and evidence limits on Forge, Blender versions and Adobe tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0001…0006, 0008, 0009; no craft content of its own.
- **Check:** —

### L03-0008 · FX-LAUNCH, FX-BOOM, FX-CRASH
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Procedural simulation is an authoring source not a Roblox export.md`
- **Gist:** Choose the runtime representation before simulating; seeds may vary secondary detail, but contact point, direction and release frame stay fixed.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH torn rocks R01–R12 and slabs; CRASH_R1–R5; SHARD_1–3; C4 §5; BeastFX324 prop tracks; QA-FPS-03
- **How:** No physics simulation runs: the debris that hangs in S04 is twelve closed-form ballistic τ-tracks solved offline (C4 §5.3) from the launch at τ 6.20, with one boom impulse at τ 7.3375 from K. Only spin axes and spread vary between rocks; origin, launch frame and impulse are fixed, so random-order sampling reproduces every frame.
- **Check:** QA-FPS-03, QA-ANI-14

### L03-0009 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\VFXForge identity and capability evidence matrix.md`
- **Gist:** Identifies zilibobi's VFX Forge, records the local plugin file and hash, and separates advertised features from verified runtime support.
- **Verdict:** REFERENCE
- **Applies to:** C4 §1.7 (Forge as authoring bench); 06 Build log; QA-VIS-02
- **How:** Before Phase C previews any PRESET in Forge, the build log records the plugin version visible in Studio and the local package hash, and treats only the operations actually used (particle preview, curve editing) as verified. No Forge feature (debris, screen effects, lightning) is claimed for 324 from the sales page.
- **Check:** —

## 04 Characters and Pop Culture\Cinematic Atlas\Character candidates

### L03-0010 · B4, B5
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Bayonetta.md`
- **Gist:** Candidate dossier: body, weapon and large summon read as one performance, quieter transitions between the biggest silhouettes, and no Witch-Time slowdown of opponents.
- **Verdict:** REFERENCE
- **Applies to:** B4–B5 pose hierarchy (`BB_RISE_PUNCH`, `BB_HAYMAKER`, `TG_DIVE`); C2 §3.3; QA-VIS-01
- **How:** The two extreme silhouettes of the clash are the splash pose (real 8.25) and the haymaker at K-06 (9.30); the K-05 jab and the recoil stay compact so those extremes read. The slow motion is a cutscene-only camera/body clock, never a gameplay slowdown of the target (brief §8.2). Effects-off review at normal speed must show who starts each blow.
- **Check:** QA-VIS-01

### L03-0011 · B5, B8
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Dante.md`
- **Gist:** Candidate dossier: chain a small arsenal so each ending prepares the next action, avoid dead-time taunts, and finish on a full-speed strike.
- **Verdict:** REFERENCE
- **Applies to:** B5 (K-05 → K-06 0.30 s apart); B8 roar; C2 §4.5, §4.7; QA-VIS-01
- **How:** K-05's recoil of his left arm is the wind-up of the right haymaker, so one ending prepares the next; K-06 plays at full speed after the ramp-out (8.75). Personality (the rim stalk and roar, 11.75–14.20) comes only after FX-BOOM and FX-CRASH have cleared, and the three steps keep weight on planted feet rather than a taunt.
- **Check:** QA-VIS-01

### L03-0012 · S02, S08b, FX-SUN, FX-ROAR
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Doctor Fate.md`
- **Gist:** Candidate dossier: authority through a few ordered planes moved by small gestures; a ring directly behind the head merges with it, and bright overlaps stay brief.
- **Verdict:** APPLIED
- **Applies to:** S02 (FX-SUN halo near the foe's head); S08b (`ROAR_SKY` rings); C4 §2.4, §4.12; QA-VIS-02
- **How:** The "ring behind the helmet" warning sets two values: in S02 the sunHalo edge keeps ≥ 6° from the opponent's head (C4 §2.4, size × 0.85), and `ROAR_SKY` rings are born 2.5 above and behind the crown at transparency ≥ 0.82, never centred on his head from the S08b lens. A still at 2.80 and at 13.50 confirms both silhouettes stay separate.
- **Check:** QA-VIS-02, QA-CAM-05

### L03-0013 · B1, K-01
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Gambit.md`
- **Gist:** Candidate dossier: tiny thrown props read through hand pose, brief charge accents and clean trajectories; every prop needs a known launch hand and end state.
- **Verdict:** REFERENCE
- **Applies to:** the mace (B1, K-01, maceRelease 1.80); C2 §6; C7 §2.9; QA-ANI-05
- **How:** The mace's ownership is declared end to end: right fist (`MaceGrip135F`) until the head plants at 1.43, hand constraint to the stuck grip until 1.80, then the fist opens and the anchored mace stays standing in the sand to 17.80 (visible in S03 and S09). The fallback declares its own end state (hidden all scene).
- **Check:** QA-ANI-05, QA-VIS-01

### L03-0014 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\INDEX.md`
- **Gist:** Index of sixteen candidate dossiers with their production questions, the G-only control rule and later sampled-motion coverage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists dossiers entered individually here (L03-0010…0026); no craft content of its own.
- **Check:** —

### L03-0015 · B3, FX-SPRINT
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Juggernaut.md`
- **Gist:** Candidate dossier: heavy momentum as plant, lean, drive, brake and reset; strides accelerate with the lean, braking shows feet and torso, dust follows the force path.
- **Verdict:** APPLIED
- **Applies to:** B3 sprint 3.40–5.85 and load 5.85–6.20; K-03, K-04; FX-SPRINT; C2 §4.3; QA-ANI-05
- **How:** Battle Beast's sprint is authored as plant, lean, drive: stride spacing grows with the forward lean (≈ 26 studs/s), and the brake into `BB_LOAD` at 5.85 shows both soles planting and the torso catching before the launch. Dust follows the force: each `SPRINT_i` puff throws sand back (+z) and up, never a cloud around him.
- **Check:** QA-ANI-05, QA-ANI-06

### L03-0016 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Larfleeze.md`
- **Gist:** Candidate dossier: possession made visible through a few distinct orange construct creatures, battery-guarding body language and a greedy finale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — construct creatures and battery acting have no counterpart in a bare-fisted two-body clash; the mesh-construct exception stays Green Lantern's.
- **Check:** —

### L03-0017 · FX-LAUNCH
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Magneto.md`
- **Gist:** Rework dossier: metal assembled from visible sources by a small composed gesture; material needs source, weight and route; flags an old clamp move breaking G-only.
- **Verdict:** REFERENCE
- **Applies to:** FX-LAUNCH (slabs SLAB_1–4, rocks R01–R12); C4 §5.2–5.3; QA-VIS-01
- **How:** Only the "show where material originates" idea transfers: every torn rock is born in the LAUNCH_PIT at L at τ 6.20 and every slab visibly heaves from flush paving around it, so the floating debris of S04 has a source the S03 wide already showed. No rock appears mid-air without that origin.
- **Check:** QA-VIS-01

### L03-0018 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Mysterio.md`
- **Gist:** Candidate dossier: an illusion fighter may misdirect the eye but must keep hits, health and controls truthful; one fixed foreground object anchors each reveal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — no illusion, decoy or set transformation exists in 324; the truthful-feedback rule is covered by L03-0028.
- **Check:** —

### L03-0019 · S03, S04
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Nightcrawler.md`
- **Gist:** Candidate dossier: author the whole leap, then hide part of it, so arrival continues the takeoff's line; keep one stable landmark across each discontinuity.
- **Verdict:** REFERENCE
- **Applies to:** S03→S04 cut at 6.60; B3–B4 launch arc L → K; C1 §2.4; QA-CAM-06
- **How:** The launch from L (6.20) is one ballistic τ-arc authored whole; the 6.60 cut into S04 picks up the same arc and velocity direction, never a reset pose. The NW lintel and column tops stay in frame on both sides of the cut as the stable landmark, and Battle Beast keeps his left-to-right screen travel.
- **Check:** QA-CAM-06, QA-ANI-14

### L03-0020 · S02, B2, B5, K-06, FX-BOOM
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Omni-Man.md`
- **Gist:** Viltrumite dossier: settled torso and tracking gaze between commitments, pelvis and shoulder drive each strike, cape lags but never covers contact, brightest layer only on confirmed contact.
- **Verdict:** APPLIED
- **Applies to:** `TG_APEX` hold 2.60–3.00 and tip-over (S02); `TG_DIVE`; K-05/K-06; FX-BOOM; C3 §2.3–2.7; C4 §4.9; QA-ANI-10, QA-VIS-01
- **How:** The opponent's apex is still with only the head turn toward Battle Beast; the dive commits pelvis and right shoulder together, fist forward. At K-06 (9.30) any cape on the target double lags behind the torso and must not cross the chest witness on the hold frames. The 9.30 stack is the cut's brightest layer; 9.00 stays the lesser beat.
- **Check:** QA-ANI-10, QA-VIS-01, QA-VFX-02

### L03-0021 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Plastic Man.md`
- **Gist:** Candidate dossier: elastic transformation as a punchline, compressing, delaying, extending, overshooting and recovering while one recognizable anchor stays fixed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — rigid R6 bodies do not deform; no elastic shape exists in 324.
- **Check:** —

### L03-0022 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Samus Aran.md`
- **Gist:** Candidate dossier: armored body-form transitions (slide, fold, unfold) that open a firing route, with collision expectations kept honest.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — no form change, cannon or traversal transition exists in this cut.
- **Check:** —

### L03-0023 · FX-VAULT, FX-LAND1, FX-LAND2
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Sandman.md`
- **Gist:** Candidate dossier: a sand body gathers, compacts, strikes and crumbles; author main volumes, let sparse edge particles show breakup, and thin them until hands read.
- **Verdict:** APPLIED
- **Applies to:** `VAULT_SHED`, `MACE_TRICKLE`, `RISE2_GRAINS`; C4 §4.1, §4.2, §4.11; QA-VIS-02
- **How:** The sand that falls off Battle Beast is a thin falling layer, never a body cloud: `sandShed` 14/s from chest and mane witnesses, `trickle` 8/s off the planted mace head (1.80–2.40) and 6/s off palm_R after L2. Rates are cut until the hand and mace head stay readable at the S01 and S07 lenses; nothing is emitted within 1.5 studs of his face.
- **Check:** QA-VIS-02, QA-VFX-04

### L03-0024 · K-06, S05
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Spawn.md`
- **Gist:** Candidate dossier: a cape should frame the active hand rather than swallow the torso; chains need visible attachment and authored curves that set force lines.
- **Verdict:** REFERENCE
- **Applies to:** opponent costume (C3 §1.1, capes kept); S05 K-05/K-06 framing; QA-ANI-12, QA-VIS-01
- **How:** For caped targets, C3's kept costume is reviewed in S05 stills at 9.00 and 9.30: the cape may frame the foe's punching arm but must not hide the fist or the chest receiver. If it does at some target scale, C1 nudges the S05 lens rather than removing the cape.
- **Check:** QA-VIS-01, QA-ANI-12

### L03-0025 · K-06, B6
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Vergil.md`
- **Gist:** Candidate dossier: economical draw, cut and sheath; a brief held result links cause and displacement, with no long pause before the decisive strike.
- **Verdict:** REFERENCE
- **Applies to:** K-06 hold 4 (9.30–9.3667); B6 launch to X; C3 §2.7; QA-ANI-18
- **How:** The K-06 four-frame hold is the brief held result: fist in chest, then the foe leaves along d₆ on the first released frame, so cause and displacement connect. The 0.30 s between K-05 and K-06 at full speed is the anti-pause: the slow motion ends at 8.75, before the clash, never between the hits.
- **Check:** QA-ANI-18, QA-FPS-02

### L03-0026 · S03, S09, FX-PILLAR
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Zatanna.md`
- **Gist:** Candidate dossier: a reveal satisfies when it rests on an earlier visible fact and screen direction stays consistent, so a change reads as intent.
- **Verdict:** REFERENCE
- **Applies to:** the planted mace (S03, S09); the free pillar (intact from 0.30, cracked at τ 7.6542); FX-LAUNCH rocks; C1 §6 backdrop audit; QA-VIS-01
- **How:** Each payoff is set up first: the intact PillarCrack column is visible in S01/S03 before it splits at 9.6833; the standing mace seen in S03 returns in S09; the torn rocks are seen flying in S03 before they hang in S04. C1's backdrop audit lists each setup frame.
- **Check:** QA-VIS-01

## 03 VFX\Cinematic Atlas\Directional VFX lab

### L03-0027 · K-05, K-06, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A 150 millisecond accent delay can split one action into two events.md`
- **Gist:** Delaying a contact accent 150 ms after arrival made one impulse read as two events; onset, first visibility and peak are distinct moments.
- **Verdict:** APPLIED
- **Applies to:** `CLASH_A` (τ 7.0875), `CLASH_B` (τ 7.1042), `BOOM_A` (τ 7.3375), `BOOM_B` (τ 7.3542); C4 §4.8–4.9; QA-VFX-08
- **How:** Flare core and pale ring are born on the contact τ itself, visible on the first hold frame; only the dark twin rings wait one frame after the hold (release, not a new event). Proposal for C8: still review at 9.0667 and 9.3833 confirms the dark ring reads as the same hit opening, and nothing new appears between 9.10 and 9.28 that could suggest a third blow.
- **Check:** QA-VFX-08, QA-VIS-02

### L03-0028 · K-05, K-06, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A contact-looking image is not a verified runtime hit.md`
- **Gist:** An authored contact picture proves no runtime hit; a visual needs event id, contact point, orientation, phase time, cleanup owner and a missing-hit policy.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 burst rows; `C.ContactPoint("K-05"/"K-06", τ)`; UltimateConfig101 DamageAt 9.30; C7 §5.7 fallback; QA-VFX-08, QA-DMG-01
- **How:** Each stack captures its origin once from the composer's contact point at its τ, with its own row id and cleanup in BeastFX324 teardown. The picture never decides damage: the server's single `DamageAt = 9.30` does, and the 9.00 clash deals nothing. If the composer fails, the fallback still plays a K-06 stand-in on the same clock.
- **Check:** QA-VFX-08, QA-DMG-01, QA-ANI-10

### L03-0029 · FX-BOOM, FX-CRASH, FX-SETTLE
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Aftermath uses a separate clock from the main streak.md`
- **Gist:** Aftermath fragments get their own births and lifetimes; each layer should end naturally, with a global cleanup only as a safeguard and nothing before onset.
- **Verdict:** APPLIED
- **Applies to:** `BOOM_DOME`, `BOOM_GROUND`, `PEEL_*`, `CRASH_A`, `CRASH_COLUMN`; C4 §1.6; BeastFX324 teardown; QA-VFX-05
- **How:** Every residue row has its own birth τ and lifetime (dome 0.9–1.2 τ-s from 7.3542; ground dust wall 1.3–1.8 from 7.5708; peels from 7.7208), and each ends naturally within 2.0 τ-s of its moment. The restore under black at 17.80 is only the safeguard. No residue row may fire before its contact τ (dome and dark rings wait for the hold release).
- **Check:** QA-VFX-05, QA-VFX-08

### L03-0030 · K-05, K-06, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\An authored contact plane gives the streak a destination.md`
- **Gist:** A directional streak meeting a declared surface reads as impact, unlike a symmetric ring that reads as a scanner; the contact mark sits at the meeting point.
- **Verdict:** APPLIED
- **Applies to:** `CLASH_A` (`planeNormal` = A ±z, crescents and sparks in the plane between the fists); `BOOM_A` (`dir` = d₆, 40° cone); C4 §4.8–4.9; QA-VFX-08
- **How:** Neither hit is a centred starburst. K-05's contact plane is the gap between the knuckles, so its sheet squirts out radially in that plane; K-06's destination is the chest, so crescents and sparks are thrown along d₆ (nominal (0, −0.53, −0.85)), where the body then goes. The flare sits `behind` 0.6/0.8 of the contact so the fist is read first.
- **Check:** QA-VFX-08, QA-VIS-02

### L03-0031 · —
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\INDEX.md`
- **Gist:** Index of the directional lab: a cyan impulse meets an authored panel, and a 150 ms accent shift splits one event into two.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — summarises L03-0027…0030, 0032, 0033; no content of its own.
- **Check:** —

### L03-0032 · global
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Layer-isolated comparisons reveal what a timing revision changed.md`
- **Gist:** Prove a revision changed only what it claims: diff specs by key, render layers alone, demand untouched layers match exactly, keep both versions.
- **Verdict:** REFERENCE
- **Applies to:** BeastData324 `fx`/PRESETS revisions in Phase C; 06 Build log; C8 §7.4; QA-VIS-02
- **How:** When Phase C retunes a preset after a QA-VIS finding (for example `ringDark` size at K-05), the build log records a key-by-key diff of `BeastData324.fx` showing one changed key, and the review compares the effect-isolated stills (QA flag hiding other rows) from the same S05 camera at 9.0667 before and after.
- **Check:** QA-VIS-02

### L03-0033 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Sparse flipbook cells can miss the event that justified the texture.md`
- **Gist:** A 16-cell atlas sampled every 0.075 s missed a 0.015 s accent rise; evaluate event times directly, since resolution cannot fix temporal omission.
- **Verdict:** CONSTRAINT
- **Applies to:** contact accents (`flareCore`, `ringBright` on single textures, not flipbooks); `VFX_smoke_flip4x4` dust rows; C8 probe times; QA-VFX-06, QA-VFX-08
- **How:** The contact accents use non-flipbook textures (`orb`, `ring_sharp`) so their peak can never fall between cells; only residue dust uses the 4×4 flipbook. C8's stills and probes are taken at the exact contact frames (9.00, 9.0167, 9.30, 9.3167, 10.20), not at a regular sampling grid that could step over them.
- **Check:** QA-VFX-06, QA-VFX-08

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15

### L03-0034 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Final campaign report.md`
- **Gist:** Atlas campaign audit: raw Euler bakes worsened flips, a random probe schedule missed a known defect, and all media review was sampled stills.
- **Verdict:** REFERENCE
- **Applies to:** BeastChoreography324 (quaternion joint interpolation kept from 323); C8 §2.2 sampling grids; C6 receipts; QA-ANI-01, QA-ANI-16
- **How:** Two executed findings hold for 324: joint rotation stays quaternion-continuous (no raw Euler conversion of the splash or haymaker poses), and probes run on full 60 Hz grids plus targeted times (6.40, 6.60, 8.50, 8.75, 9.00, 9.30, 10.20, 10.70), never a random subset. C6 receipts label sampled stills honestly.
- **Check:** QA-ANI-01, QA-ANI-16

### L03-0035 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\INDEX.md`
- **Gist:** Home index of the Cinematic and AI VFX Atlas: session-by-session additions, boundaries and next research work.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation only; the studies it lists are entered in their own ledgers.
- **Check:** —

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media

### L03-0036 · S04, S05, S06
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media\INDEX.md`
- **Gist:** Inventory of 35 saved reference videos with every sampled timestamp per file; all review was sampled stills, with no continuous viewing or audio review.
- **Verdict:** REFERENCE
- **Applies to:** C6 M2 (`R7N_dKZyetI`, Invincible vs Omni-Man), M3, M6 (`oJ09xdxzIJQ` Dragons); C6 receipts; QA-VIS-04
- **How:** It locates the local files C6 cites: the Invincible vs Omni-Man clip for S04/S05 silhouettes and dark-rimmed rings, and Dragons for the two-forces-between-columns staging (C6 §7.1). Any receipt built on them is "sampled frames", never continuous viewing, and QA-VIS comparisons pair stills with those exact timestamps.
- **Check:** QA-VIS-04

## 03 VFX\Cinematic Atlas\Moving VFX lab

### L03-0037 · FX-DIVE, FX-SLOW, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A deposited segment belongs to its birth position.md`
- **Gist:** A moving source and its residue need separate coordinate owners; deposited history stays at its birth position, and relocations need a declared reset.
- **Verdict:** APPLIED
- **Applies to:** `DIVE_WAKE`, `RISE_WAKE`, `FALL_WAKE` (world-space rings on moving carriers); burst anchors captured once; C4 §1.4; QA-VFX-08
- **How:** Body carriers follow their witness each frame, but every emitted ring is world-space and stays where it was born, so the dive and rise leave two corridors of rings that converge in the S04 splash. Bursts capture their contact point once: the boom sparks stay at K while the foe is driven to X. No emitter is relocated across a cut.
- **Check:** QA-VFX-08, QA-VIS-02

### L03-0038 · K-07, FX-CRASH, FX-ROAR
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A sparse atlas can omit the moving head endpoint.md`
- **Gist:** A 16-cell export skipped the moving head's arrival and fade though the path was right; approve low-sample captures only with arrival and disappearance witnesses.
- **Verdict:** REFERENCE
- **Applies to:** C8 §7.3 captures; K-07 crash at 10.20; FX-ROAR end before 14.60; QA-VIS-02
- **How:** The evidence pack must contain an arrival witness and a disappearance witness for each moving element: the foe reaching X at 10.20 (crash frame still) and the roar layers gone by the S09 cut at 14.60 (still at 14.58). A sparse capture that lacks either is not accepted as proof.
- **Check:** QA-VIS-02, QA-VFX-05

### L03-0039 · FX-SLOW, global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\An AI moving-effect brief needs four separate clocks.md`
- **Gist:** A moving-effect brief must separate source travel, segment birth, segment age and playback clocks, protect other inputs, and report timing failures plainly.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.5 clock table; BeastFX324; FX-SLOW; QA-VFX-09, QA-FPS-01
- **How:** C4's contract names each clock: carriers travel on body τ, births are per τ-second (rate × TimeScale), particle age runs on `TimeScale = C.Rate(t)` (0.05 in holds), and flashes, grade and FX-SUN size run on real t. QA reports a lateness or count failure for each clock separately rather than one "frame-rate independent" pass.
- **Check:** QA-VFX-09, QA-FPS-01, QA-VFX-03

### L03-0040 · FX-DIVE, FX-SLOW
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Changing trail persistence does not change the source journey.md`
- **Gist:** A longer trail lifetime also keeps width and opacity young longer; persistence is not quality, so decide what the history must say first.
- **Verdict:** REFERENCE
- **Applies to:** `DIVE_WAKE` and `RISE_WAKE` lifetimes (0.36–0.42 τ-s); C4 §4.6–4.7; QA-VIS-02
- **How:** The wake history must say "two paths meeting at the gap", so its lifetime is chosen to leave three or four rings in the S04 frame, not lengthened for density. If review asks for more, Phase C raises the rate, not the lifetime, so old rings do not stay large and opaque around the fists.
- **Check:** QA-VIS-02

### L03-0041 · FX-SLOW, global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Emission cadence belongs to effect time rather than update count.md`
- **Gist:** Schedule emissions on effect time with catch-up, never one per update; report lateness, and never replay an old impact as if it had just happened.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 bursts (half-open window (prev, cur], LATE 0.25) and streams (rate per τ-s × TimeScale); C4 §1.5; QA-VFX-03, QA-NET-01
- **How:** Bursts fire when their τ falls in the frame's (prev, cur] window and are skipped if more than 0.25 τ-s late, so a late joiner entering at 9.2 never sees the 9.00 clash replayed. Stream rates are multiplied by TimeScale each frame, keeping the 2.35 s slow window inside the 600-particle budget at 30, 60 and 144 Hz.
- **Check:** QA-VFX-03, QA-NET-01, QA-VFX-04

### L03-0042 · —
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\INDEX.md`
- **Gist:** Index of six moving-effect studies separating travel, deposited history, cadence, age and atlas playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0037…0041 and 0043.
- **Check:** —

### L03-0043 · FX-WIND, FX-SETTLE, global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Stopping travel does not erase every remaining segment.md`
- **Gist:** An effect has several endings; disabling emission differs from clearing residue, and cancellation, relocation and reuse each need their own reset rule.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 stop (τ 15.7708 = real 17.80) and teardown; interrupts; C4 §4.13; QA-LIF-03, QA-VFX-05
- **How:** Each stream has a lifecycle row: emission window, last possible residue time, reset. Normal end: all emission stops at 17.80 under black, then every carrier is destroyed, so no residue reaches gameplay. Interrupt (1.0, 6.5, 8.99, 9.31, 13.0): emitters are destroyed at once, not allowed to age out over the restored view.
- **Check:** QA-LIF-03, QA-VFX-05

## 03 VFX\Cinematic Atlas\Non-mesh VFX lab

### L03-0044 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Alpha and gutter checks that reject bad exports.md`
- **Gist:** A validator counts only if it can fail: it must reject swapped cells, dirty gutters and truncation, and zero-alpha borders do not prove clean filtering.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §6 known-good/known-bad controls; QA324 `hue`, `splash`, `origins` probes; QA-VFX-07, QA-CAM-10
- **How:** No texture is exported, but the rule binds every 324 probe: each must reject a seeded bad input before its pass counts. The hue probe must fail on the excluded 281 `Debris2` colour (158, 87, 56); the splash probe must fail with the foe's torso moved to the lower right; the origin probe must fail with a CLASH row offset 1 stud from K-05.
- **Check:** QA-VFX-07, QA-CAM-10, QA-VFX-08

### L03-0045 · FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Analytic pulse construction with straight alpha.md`
- **Gist:** An analytic ring-and-spark sequence is reproducible, but its perfect symmetry reads as a scanner pulse and its soft halo vanishes on light backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** `ringBright`/`ringDark` pairs; C4 §1.2 (dark warm twins); QA-VIS-02
- **How:** Both failures bear on the clash at y 28 against the bright sky: a lone soft halo would vanish there, so C4 pairs each pale ring with a darker warm twin (112, 84, 56, LightEmission 0); and a concentric ring alone would read as a scanner, so it is never shown without the directional crescents or sparks of L03-0030.
- **Check:** QA-VIS-02

### L03-0046 · FX-CLASH, FX-BOOM, S05, S06
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Changing only ring color reveals a background tradeoff.md`
- **Gist:** Darkening only the ring colour helped contrast on a light field but cost luminosity on a dark one; one-variable changes expose such tradeoffs.
- **Verdict:** APPLIED
- **Applies to:** `ringBright` (255, 226, 180) + `ringDark` (112, 84, 56); `ringGroundBig` + `ringGroundDark` (150, 108, 72); C4 §1.2, §6; QA-VFX-06, QA-VIS-02
- **How:** C4 avoids the tradeoff by keeping both values: the pale ring carries luminosity, the dark twin carries contrast on the bright S05 sky, and on S06's mid-value sand the darker ground ring carries the read. If a revision is needed, Phase C changes one colour at a time and judges it at the S05 and S06 lenses.
- **Check:** QA-VFX-06, QA-VIS-02

### L03-0047 · —
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\INDEX.md`
- **Gist:** Index of the analytic pulse lab: frames, atlases, dark/light diagnostics, test groups and six studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0044…0046, 0048…0050.
- **Check:** —

### L03-0048 · FX-LAND1, FX-BOOM, FX-CRASH, FX-ROAR
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sixteen atlas cells and the duration they actually encode.md`
- **Gist:** An atlas can have the right size but the wrong duration: sampling convention, blank cells and OneShot-over-lifetime playback decide the time it encodes.
- **Verdict:** REFERENCE
- **Applies to:** `VFX_smoke_flip4x4` (Grid4x4, OneShot) in `dustFront`, `dustWall`, `dustColumn`, `roarSheet`; C4 §1.3; QA-VIS-02
- **How:** Because OneShot spreads the 16 cells over each particle's lifetime, the visible dust evolution is set by C4's lifetimes (dust wall 1.3–1.8 τ-s, roar sheet ≈ 0.8) and, inside the slow window, by particle time at TimeScale 0.1. Phase C notes how many leading or trailing blank cells the id has before judging whether a front looks late.
- **Check:** QA-VIS-02

### L03-0049 · FX-LAUNCH, global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sparks follow birth and age instead of frame counters.md`
- **Gist:** Evaluate sparks from absolute time with identity-seeded variation so any frame order gives the same state; offline determinism is not engine particle sync.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 prop tracks (`keys`, `ballistic`, `appear`, `swap`) and the FX light curves; C4 §5.1; QA-FPS-03
- **How:** Everything this cut can make deterministic is a pure function of τ: the 12 torn rocks, 4 slabs, shards, crash rocks, crater appear/swap and the three FX light curves, so random-order sampling equals the forward pass. Native emitter randomness is not; probes count and bound particles but never expect identical particle positions between runs.
- **Check:** QA-FPS-03, QA-LIF-04

### L03-0050 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Translate the sprite experiment into a bounded Roblox test plan.md`
- **Gist:** Test a new emitter alone first (fixed camera, recorded settings, neutral colour and transparency), mind OneShot and LightEmission semantics, and check normal and interrupted endings.
- **Verdict:** APPLIED
- **Applies to:** Phase C Forge/Edit preview of PRESETS; C4 §1.7; C8 §6; QA-VFX-01, QA-LIF-03
- **How:** Each PRESET is first previewed alone in Edit from one fixed camera over sand and over sky, with its FlipbookMode, StartRandom, FlipbookBlendFrames, LightEmission and Orientation recorded in the build log, then once with the director's interrupt at its peak to confirm nothing survives the teardown.
- **Check:** QA-VFX-01, QA-LIF-03

## 03 VFX\Cinematic Atlas\Phase-preserving VFX lab

### L03-0051 · K-05, K-06
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\A retained contact peak can still arrive late.md`
- **Gist:** Capturing the brightest moment does not fix timing: the peak can display late or linger, so capture, display and hold are separate results.
- **Verdict:** REFERENCE
- **Applies to:** the two warm flashes (frames 540/541 and 558/559); FX light peaks; C4 §3.4–3.5; QA-VFX-02
- **How:** For each hit, C8 reports three things: the event frame (9.00, 9.30), the first frame the flash actually draws under the latch (must be the same frame at 60 Hz, at most one frame later at 30 Hz) and how long the peak holds (2 flash frames; light peak for the 3/4-frame hold plus its authored hold).
- **Check:** QA-VFX-02, QA-FPS-01

### L03-0052 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\An AI sampler must report timing failures separately from image gains.md`
- **Gist:** An AI-assisted revision must report timing failures beside image gains, with protected inputs, one permitted change and separate acceptance answers.
- **Verdict:** REFERENCE
- **Applies to:** C8 §10 report template (FOUND); 06 Build log; QA-VIS-02
- **How:** If a Phase C revision makes the S04 splash prettier but shifts the K-05 flare off its frame, the build log and the FIXED/IMPROVED/TESTED/FOUND/NEXT report list both results separately; a good still never closes a timing finding.
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0053 · FX-SLOW
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Capture timestamps and playback clocks are different contracts.md`
- **Gist:** A texture cannot carry its capture times; OneShot plays cells with equal allocation, so ship the schedule with it and tabulate source time, display start and end.
- **Verdict:** CONSTRAINT
- **Applies to:** `VFX_smoke_flip4x4` rows; particle `TimeScale` in the slow window; C4 §1.5; QA-VFX-09
- **How:** No custom per-cell timing is assumed: the dust flipbook advances only with particle age, so a dust front born at the launch (6.20) and caught by the slow-in plays its remaining cells ten times slower, in step with the rocks. C4's tables give birth τ, lifetime and the real-t window each dust row spans.
- **Check:** QA-VFX-09

### L03-0054 · FX-BOOM, FX-ROAR
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Crossfading samples cannot recover an omitted envelope peak.md`
- **Gist:** Blending between stored samples can never exceed them, so a crossfade cannot restore a peak no sample captured; it may also show two half-silhouettes.
- **Verdict:** REFERENCE
- **Applies to:** FlipbookBlendFrames choice for `dustWall`, `dustColumn`, `roarSheet`; Phase C preview; QA-VIS-02
- **How:** Blending is a smoothness choice for residue only; no contact peak depends on it. Phase C compares blend on and off for the dust wall at the S06 lens and keeps "off" if blending shows doubled puff outlines in the slow-free wide.
- **Check:** QA-VIS-02

### L03-0055 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Export validation must travel with the capture schedule.md`
- **Gist:** Validate stored data and its schedule separately, prove the validator rejects damaged inputs, and never let a structural pass stand in for correct timing.
- **Verdict:** CONSTRAINT
- **Applies to:** `C.Validate` (C7 §2.11); C8 §3 test matrix; QA-CON-02, QA-FPS-02
- **How:** The spec validator passing (rows well formed, witnesses known, windows inside 0–18) is reported apart from the timing probes: the real↔τ conversion of every §8.3 event (QA-CON-02) and dτ/dt equal to the rate map (QA-FPS-02) must pass on their own. Each validator also has a damaged-input control (see L03-0044).
- **Check:** QA-CON-02, QA-FPS-02

### L03-0056 · —
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\INDEX.md`
- **Gist:** Index of the phase-preserving lab: one capture-time change keeps a stronger peak that then arrives late or is held too long.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0051…0055 and 0057.
- **Check:** —

### L03-0057 · K-05, K-06, FX-SLOW
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Test temporal sample density before increasing texture resolution.md`
- **Gist:** Sweeping sample counts and offsets showed more resolution cannot fix a temporal omission; record best and worst offsets, since lucky alignment hides fragility.
- **Verdict:** APPLIED
- **Applies to:** C8 §2.2 sampling grids and the `fps` probe; holds 9.00 (3 frames) and 9.30 (4 frames); QA-FPS-01, QA-VFX-03
- **How:** The 3- and 4-frame holds are 0.050 and 0.0667 s, short enough that a 30 Hz client could show one frame of each. QA-FPS-01 therefore runs 30, 60 and 144 Hz plus an irregular pattern at several phase offsets relative to 9.00 and 9.30, and reports the worst case (frames of hold shown, flash shown or missed), not one lucky alignment.
- **Check:** QA-FPS-01, QA-VFX-03

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents

### L03-0058 · FX-DIVE, FX-CLASH, FX-BOOM, global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents\GDC2017 - artistic principles and an original AI review protocol.md`
- **Gist:** GDC talk study: effects serve play through shape, contrast, colour and timing; brief each as formation, transport and consequence, varying one thing per revision.
- **Verdict:** APPLIED
- **Applies to:** every C4 family "Job" line; FX-DIVE/FX-SLOW (transport), FX-CLASH/FX-BOOM (formation at contact), FX-CRASH/FX-PILLAR (consequence); C4 §1.6; QA-VIS-02
- **How:** Each family states its one visual sentence (for FX-BOOM: "the blow at the chest sends him down along d₆ and the dust proves the force") and its envelope owner: wakes carry transport until τ 7.0875, the stacks own formation at K, the dome, ground ring, column peels and crater own consequence. Review asks a viewer to name origin, direction and result at normal speed before any polish.
- **Check:** QA-VIS-02, QA-VIS-01

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab

### L03-0059 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab\AI VFX briefs - an offline validation experiment.md`
- **Gist:** AI can turn an effect idea into a machine-checkable brief whose validator rejects twenty kinds of malformed input, from missing attachments to wrong units.
- **Verdict:** CONSTRAINT
- **Applies to:** `C.Validate` fx rules (C7 §2.11); BeastData324 `fx`; QA-CON-02, QA-VFX-04, QA-VFX-05
- **How:** The spec validator rejects an fx row that names an unknown witness (`maceHead`, `palm_R` must exist), outlives the 17.80 restore, lacks a final fade, mixes opacity with Roblox Transparency, or pushes the estimated live count above 600. Each rule has a damaged-row control so the validator is shown to fail.
- **Check:** QA-CON-02, QA-VFX-04, QA-VFX-05

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15

### L03-0060 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 01 report.md`
- **Gist:** First Atlas session: note counts, eleven downloaded videos, sampled-review totals, retrieval failures and active minutes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting; no craft rule for this cut.
- **Check:** —

### L03-0061 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 02 report.md`
- **Gist:** Second session: dense cutscene studies, a Blender procedural ribbon lab, the Forge source check and the GDC study, with validation counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; its substantive findings are entered at L03-0005 and L03-0058.
- **Check:** —

### L03-0062 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 03 report.md`
- **Gist:** Third session: showcase staging studies, the analytic non-mesh lab and studio case studies, with media and audit counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; findings entered at L03-0044…0050 and L03-0068…0072.
- **Check:** —

### L03-0063 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 04 report.md`
- **Gist:** Fourth session: contact and continuity studies, a Blender camera lab whose timeline markers overrode cameras, and the directional accent-delay experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; findings entered at L03-0027…0033.
- **Check:** —

### L03-0064 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 05 report.md`
- **Gist:** Fifth session: Disorder action studies, a fixed-length support lab with sub-frame join errors, and the phase-preserving capture lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; findings entered at L03-0051…0057.
- **Check:** —

### L03-0065 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 06 report.md`
- **Gist:** Sixth session: raw Euler bakes worsen at dense intervals while continuity-aware conversion removes the flip; a random probe schedule missed a known defect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; the Euler and random-probe findings are applied at L03-0034.
- **Check:** —

### L03-0066 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 07 report.md`
- **Gist:** Final session: acting and aftermath studies, an intention lab with four retained fractional-frame join failures, and the trail-width appearance lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; findings entered at L03-0114…0120.
- **Check:** —

## 03 VFX\Cinematic Atlas\Studio VFX case studies

### L03-0067 · —
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\INDEX.md`
- **Gist:** Index of five studio and creator VFX case studies with their sampled-review scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0068…0072.
- **Check:** —

### L03-0068 · S04
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Omni-Effects - spatial ownership tests for AI concept video.md`
- **Gist:** AI video models lose control as simultaneous effects multiply; judge each effect's location, identity and timing separately, and add effects one at a time.
- **Verdict:** APPLIED
- **Applies to:** S04 splash frame layers (FX-SUN, `RISE_WAKE`, `DIVE_WAKE`, torn rocks, `grit`/`grain`, `WIND_MOTES`); C4 §6; QA-CAM-10, QA-VIS-02
- **How:** S04 is the densest frame of the cut, so Phase C reviews it by adding layers one at a time from C1's 8.25 lens (bodies, then sun, then wakes, then rocks, then fine debris, then motes) and records the first layer that hides a fist, a head or the sun core in the gap. That layer is thinned or moved, never the composition.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0069 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Particle-driven is not the same as mesh-free.md`
- **Gist:** Particle data can still be drawn as meshes; a non-mesh brief must state its boundary and record data, drawing, motion source and shipped output.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 §1.1 boundary; BeastFX324 (ParticleEmitters and Beams only); `props` (281 meshes as solid props); QA-VFX-01
- **How:** The 324 boundary is explicit: every effect is a ParticleEmitter or Beam on an invisible carrier with an existing texture id; the moving rocks, slabs, shards, craters and cracked column are solid props on τ-tracks, never effects; the 281 mesh effects (RoarCone, ShockRing, ImpactStar, DustWall, SandBlast…) are excluded. QA-VFX-01 fails any MeshPart or SpecialMesh under an fx carrier.
- **Check:** QA-VFX-01

### L03-0070 · S03, S04, FX-DIVE
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros comparison clips - separate surface flow volume and reactive detail.md`
- **Gist:** Sampled publisher clips: surface-treatment density decides what costume and pose survive; check named landmarks through formation, peak and decay.
- **Verdict:** REFERENCE
- **Applies to:** `DIVE_AIR`, `DIVE_SHEAR`, `DIVE_WAKE` on the opponent; brief §3.3 (the victim must recognise themselves); QA-VIS-01
- **How:** The dive streams stay sparse (transparency ≥ 0.55, cone behind the fist) so the target's own costume, face and lead fist remain recognisable at the S02 pass (4.30) and in S04. Review checks four landmarks on the foe (face, fist_R, chest emblem area, trailing feet) at dive start, splash and contact.
- **Check:** QA-VIS-01

### L03-0071 · B6, B7, S08a
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros spawn - assemble a body and then release the image.md`
- **Gist:** A materialisation reads as ordered state changes with one job per layer; secondaries quiet before the reveal, and residue never resembles a new attack.
- **Verdict:** REFERENCE
- **Applies to:** FX-CRASH → S08a reveal of the beaten foe; FX-SETTLE `CRATER_WISP`; C4 §4.10, §4.13; QA-VIS-01
- **How:** After the crash (10.20) the dust must have quieted (clear of the bowl by τ 9.6, real 11.6) before S08a reveals the lying foe at 11.75, so the reveal reads as "he is down". In S09, `CRATER_WISP` rises at 1–2 studs/s at ≥ 0.6 transparency so the residue reads as settling, not a fresh blast.
- **Check:** QA-VIS-01, QA-VFX-05

### L03-0072 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Twaff showcase - build a visual dialect before adding more detail.md`
- **Gist:** A creator showcase shows a moveset coheres through a few stable visual decisions while each move keeps its own verb.
- **Verdict:** APPLIED
- **Applies to:** all C4 families; C4 §1.2–1.3 palette and texture bank; QA-VIS-02
- **How:** The cut's dialect is fixed: soft warm edges, tawny/sand palette, the owner's `crescent_thin` curves, a pale ring always paired with a dark warm twin, dust as the residue. Each family keeps its own verb inside it: the clash squirts a sheet sideways, the boom throws a cone along d₆ and a dome, the roar pushes a disc along the ground, the launch tears rock upward.
- **Check:** QA-VIS-02

## 03 VFX\Cinematic Atlas\VFX and AI

### L03-0073 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\AI critique packets that separate observation from edits.md`
- **Gist:** Give an AI reviewer a controlled packet and a precise question; separate observation, diagnosis and correction, and settle disagreement with a targeted capture.
- **Verdict:** REFERENCE
- **Applies to:** C8 §7 (QA-VIS packets); QA-VIS-02
- **How:** Extends L03-0004: each QA-VIS packet names the spec revision, the shot camera, the phase (for example "K-06 hold, 9.30–9.3667") and the stills; a second reviewer sees it without the author's explanation, and a disagreement is settled by a new capture at the disputed frame, not by averaging opinions.
- **Check:** QA-VIS-02

### L03-0074 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Afterimage poses instead of smeared bodies.md`
- **Gist:** Show speed with a few sparse pose echoes at decisive silhouettes instead of long smears, never as a row of equally opaque clones.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Overridden by the owner's "no avatar copies" rule for dash effects (2026-10-10, newer) and by C4 §4.9 (no limb smear or echo: the 4–8-frame strikes are carried by the stack, the flash and the hit-stop). Speed in the vault, sprint and dive is told with `windBody` air streaks and wakes only.
- **Check:** QA-VFX-01

### L03-0075 · FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Apparent thickness in translucent energy shells.md`
- **Gist:** A translucent shell looks thick through a firm rim, a softer inner face, selective flow and ground contact, checked from outside and inside.
- **Verdict:** APPLIED
- **Applies to:** `BOOM_FRONT` (`shockFront`, camera-facing ring), `BOOM_DOME` (`domeShell` 56), `BOOM_GROUND` (`ringGroundBig`, `dustWall`); C4 §4.9; QA-VIS-02
- **How:** The boom dome is built exactly on this rule: the firm rim is the camera-facing shock-front ring growing at 120 studs/τs, the softer inside is the decelerating dust shell lagging behind it, and the ground contact is the ring and dust wall arriving under K at τ 7.5708. It is reviewed from inside (S05, 22 studs) and outside (S06 high wide).
- **Check:** QA-VIS-02, QA-VFX-06

### L03-0076 · K-06, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Asymmetric silhouette grammar for violent energy.md`
- **Gist:** Give violent energy a silhouette grammar of forward wedges, one trailing mass and hooked fragments, so force direction reads in a single still.
- **Verdict:** APPLIED
- **Applies to:** `BOOM_A` (`crescent` 12, `sparkSand` 28 in a 40° cone along d₆; `dustPuff` 8 as the trailing mass); C4 §4.9; QA-VIS-02
- **How:** The winning blow is never a symmetric starburst: crescents and sand sparks form forward wedges along d₆ (where the foe is sent), dust off his chest is the single trailing mass. A still at 9.3833 must show the force direction without the bodies; the clash at 9.00 keeps its sideways sheet so the two hits never share a silhouette.
- **Check:** QA-VIS-02

### L03-0077 · FX-SUN
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Beam compilers with endpoint and gradient validation.md`
- **Gist:** A beam generator must validate both scene-resident endpoints, curvature, width and gradient resolution, and plan for textures that fail to load.
- **Verdict:** CONSTRAINT
- **Applies to:** FX-SUN Beam fallback (C4 §2.4: three FaceCamera Beams on the sky carrier); director preload; QA-VFX-01
- **How:** If G1 forces the Beam fallback, each sun Beam's two attachments live on the sky carrier inside the cutscene folder in Workspace, `Segments` and width are set explicitly, and the `orb`/`VFX_flare` ids are in the director's preload list; a not-yet-loaded texture shows nothing rather than a solid stripe (the row stays disabled until preload finishes).
- **Check:** QA-VFX-01, QA-LIF-01

### L03-0078 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Branch hierarchy for lightning crowns.md`
- **Gist:** A lightning crown needs one dominant route, a few forks and brief twigs with distinct persistence, leaving the owner's face and hands readable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — no lightning or electrical crown exists in this sand-and-pressure cut.
- **Check:** —

### L03-0079 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Constraint briefs an effect generator can execute.md`
- **Gist:** Turn "make it spectacular" into an executable brief (purpose, anchors, phases, allowed representations, protected behaviour), demand a contradiction report, and prototype the riskiest assumption first.
- **Verdict:** REFERENCE
- **Applies to:** C4 §4 family tables ("Job" column); C4 conflicts section; Phase C build order; QA-VIS-02
- **How:** C4's rows already are this brief form (anchor, τ, layers, direction, job, what it must never cover), and its conflicts list is the contradiction report (checklist TIMING-03/04 vs the brief's locked holds and slow window). The riskiest assumption, that particles at D = 300 render through the Atmosphere for FX-SUN, is tested first in G1.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0080 · B9, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Continuity between cinematic effects and gameplay effects.md`
- **Gist:** Hand an effect from cinematic to gameplay as one event: keep source, direction and phase, plan an exit state, and never replay a finished impact.
- **Verdict:** APPLIED
- **Applies to:** end cover 17.50, restore under black 17.80, fade-up to 18.00; BeastDirector324 restore; bystanders; QA-LIF-02, QA-NET-01
- **How:** The cutscene runs in its own arena at O324, so its exit state is "nothing carries over": every effect, prop and light is destroyed under black at 17.80 and gameplay fades up clean. Bystanders and late joiners never see a replayed clash or boom (bursts older than LATE 0.25 τ-s are skipped), and the server's single DamageAt at 9.30 is the only gameplay consequence.
- **Check:** QA-LIF-02, QA-NET-01, QA-DMG-01

### L03-0081 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Curve resampling for parameterized energy paths.md`
- **Gist:** When a procedural path changes length, choose deliberately between a fixed number of samples and fixed spacing, or decorations bunch, stretch or pop.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Geometry Nodes path or curve-built effect is made for 324.
- **Check:** —

### L03-0082 · S05, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Depth stacks for planar explosion illusions.md`
- **Gist:** Fake a volumetric burst with a few complementary planes at deliberate depths, each with its own role, inside a declared camera envelope.
- **Verdict:** APPLIED
- **Applies to:** `CLASH_A/B`, `BOOM_A/B`, `BOOM_FRONT`, `BOOM_DOME`; C1 S05 (+x perpendicular lens) and S06 (high wide); C4 §4.8–4.9; QA-VIS-02
- **How:** Each hit stack is a few planes with distinct jobs and depths: core `behind` the contact (ZOffset −0.5), a ring across the axis, a camera-facing dark twin, then the dust shell. Its camera envelope is declared: both hits are seen only from the S05 side lens and the boom aftermath from S06, never orbited, so the planes never show their edges.
- **Check:** QA-VIS-02, QA-CAM-06

### L03-0083 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Dissolve as a moving frontier.md`
- **Gist:** A dissolve reads when a frontier travels through a form and leaves a changed state; its representation must be one the platform supports.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — nothing dissolves or disassembles in 324 (construct breakup is Green Lantern's vocabulary); the pillar uses a one-frame prop swap instead.
- **Check:** —

### L03-0084 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Effect manifests with stable identifiers and explicit units.md`
- **Gist:** Describe an effect as a versioned manifest with stable ids and explicit units; separate authored constants from runtime state; reject unknown or ambiguous fields.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastData324 `fx`, `props`, `light`, `grade` children; `version = 324`; C7 §6; `C.Validate`; QA-CON-02
- **How:** Every row has a stable id (`LAND1`, `CLASH_A`, `BOOM_DOME`, `R07`…), its time base stated (τ for bodies/bursts/props, real t for grade, flashes, FX-SUN size), studs and degrees as units, and live instances kept out of the data. The validator rejects unknown fields and a row whose clock is not declared.
- **Check:** QA-CON-02

### L03-0085 · FX-LAUNCH, FX-CRASH
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Elastic recoil in magical constructs.md`
- **Gist:** A construct's recoil should flex around a stable anchor and stay subordinate, never crossing the opponent as if it were a second attack.
- **Verdict:** REFERENCE
- **Applies to:** slab settle (τ 7.80), crater `appear` (ease out, no overshoot), rock rest (no bounce); C4 §5.1–5.2; QA-ANI-14
- **How:** The solid props never rebound: slabs ease from the lifted 55–68° to a 25–36° rest, craters scale in with ease-out and no overshoot, and every rock stops dead at its rest height. Nothing moves back toward the fighters after the boom, so no prop motion reads as a third hit.
- **Check:** QA-ANI-14, QA-VIS-01

### L03-0086 · K-05, K-06, K-01, FX-CLASH, FX-LAND1
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Energy transfer joints and contact sockets.md`
- **Gist:** Design where energy meets a body or surface: align to the hand, orient caps to the contact normal, and decide what happens if the owner vanishes.
- **Verdict:** APPLIED
- **Applies to:** contact points from the fist witnesses (C3 §4); `planeNormal` (0, 0, 1) at K-05; `maceHead` witness with fallback `palm_R`; C4 §4.2, §4.8, §5.7; QA-VFX-08
- **How:** The K-05 socket is the midpoint of the two fist tips, with its sheet oriented to the axis normal, not camera-facing; K-06's is the fist on the chest receiver. The mace bite uses the new `maceHead` witness (fixed after release), and if the mace detach fails QA the row falls back to `palm_R` and the trickle is skipped.
- **Check:** QA-VFX-08, QA-ANI-10

### L03-0087 · S06, FX-BOOM, FX-PILLAR, FX-CRASH
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Environmental response without fabricated destruction.md`
- **Gist:** Environmental responses (dust, glow, marks) should come from real surfaces and follow the event, without implying destruction the game does not perform.
- **Verdict:** APPLIED
- **Applies to:** `PEEL_*` (real column-top positions), `BOOM_GROUND` (y 0.05), FX-PILLAR swap, craters; C4 §4.9–4.10; QA-VIS-02
- **How:** Destruction is real here only because the set is a private copy at O324 destroyed under black; the live map is untouched. Every response is anchored to an actual surface: column-top peels at their measured tops (y 21.7–24.6) timed by the front's arrival, the ground ring on the sand, the pillar swap at its dent. No dust is emitted inside geometry or below y 0.
- **Check:** QA-VIS-02, QA-LIF-02

### L03-0088 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Flipbook temporal sampling and atlas assembly.md`
- **Gist:** Pick flipbook frames around phase landmarks, keep master frames, record the time-to-cell mapping, and respect OneShot's lifetime-spanning playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no atlas is assembled for 324; the OneShot-over-lifetime point for the one existing flipbook is carried by L03-0048.
- **Check:** —

### L03-0089 · FX-LAUNCH, FX-CRASH, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Fragment velocity families that explain force.md`
- **Gist:** Split debris into families (heavy carriers, medium links, fine agitation) so force reads; fine bits must not outrun the attack or fake contacts.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH heavy (`SLAB_1–4`), medium (`R01–R12`, vy 30–63), fine (`grit` 22, `grain` 40, 20–50 studs/s); CRASH_R1–R5; C4 §4.5, §5.3; QA-VIS-02
- **How:** The launch debris that hangs in S04 is built as the three families: four heaving slabs set the direction, twelve tumbling chunks link the pit to Battle Beast's rising path, and the fine cloud stays below the rocks with gravity −60 and drag. No fine particle travels past K or crosses either fist during 8.10–8.40, so nothing reads as a false contact.
- **Check:** QA-VIS-02, QA-CAM-10

### L03-0090 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Generated concepts versus approved runtime textures.md`
- **Gist:** AI-generated images and videos are concepts, not runtime textures; a usable texture needs a defined role, clean alpha, stable framing and a verified consumer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no generated texture or video is used; only the 13 existing ids of C4 §1.3 (brief §1.2-3, no uploads).
- **Check:** —

### L03-0091 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Geometry Nodes graph contracts and version probes.md`
- **Gist:** Treat an AI-written Geometry Nodes graph as an interface with named inputs and outputs, probe the installed version, and fail closed on missing nodes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no node graph is authored for this cut.
- **Check:** —

### L03-0092 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\INDEX.md`
- **Gist:** Index of forty VFX construction and AI-authoring studies, with the primary sources consulted and their version limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0073…0113; its source list is provenance only.
- **Check:** —

### L03-0093 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Interrupted effect endings as authored states.md`
- **Gist:** Design separate endings for success, cancellation and anchor loss; essential cues end promptly, harmless residue may fade, replacement actors stay untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324 interrupt path and fallback (C7 §5.7); BeastFX324 Destroy; QA-LIF-03, QA-LIF-05
- **How:** An interrupt is never dressed as success: cancelling at 8.99 restores under black without firing the clash stack or the 9.00 flash, and cancelling at 9.31 does not replay the boom. Effects attached to the doubles go with them; nothing ever attaches to the real characters, so a respawned player is never touched by old residue.
- **Check:** QA-LIF-03, QA-LIF-05

### L03-0094 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Lens artifacts confined to cinematic purpose.md`
- **Gist:** Use lens treatments only where a shot needs them, respect each post-effect class's placement rules, restore exactly, and never make vital cues depend on them.
- **Verdict:** CONSTRAINT
- **Applies to:** `BeastBloom324` (threshold 1.4), per-shot ColorCorrection grade (real t), C1 DOF (FarIntensity ≤ 0.3, Near 0); `CinemaRays132` left at 0.05; C4 §3.6–3.7; QA-LIF-02, QA-VFX-04
- **How:** Post effects are owned and restored like 323 (snapshot before, exact restore at 17.80); no ColorGradingEffect is used. Every contact reads with bloom and DOF removed, since the sun is normal-blended and cores sit at ≤ 0.35 emission; Low tier and ReducedFlashes change nothing essential.
- **Check:** QA-LIF-02, QA-VFX-04, QA-ACC-06

### L03-0095 · K-05, K-06, FX-SUN
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Luminous cores with readable internal structure.md`
- **Gist:** Brightness erases structure: give hot effects a compact peak, a coloured body and a darker interval, check grayscale, and keep the peak frame brightest.
- **Verdict:** APPLIED
- **Applies to:** `flareCore` (255, 232, 190, LightEmission ≤ 0.35, transparency ≥ 0.2), `flareRays`, `sunCore` (LightEmission 0); C4 §1.2, §3.5; QA-VFX-06, QA-VFX-02
- **How:** The brightest value in the cut is the pale tawny core, compact (2.6 studs at K-05, 3.4 at K-06), wrapped by a warmer flare body and darker ring twins. The 9.30 frame is the brightest frame of the cut and the 9.00 frame second; the zebra probe on the S05 stills (≤ 0.5 % clipped) and a grayscale check prove structure survives.
- **Check:** QA-VFX-06, QA-VFX-02

### L03-0096 · FX-BOOM, FX-CRASH, FX-SETTLE
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Material transitions from flame to smoke to ash.md`
- **Gist:** End fire by changing material over time, flame to smoke to sparse remnants, from the same place and direction, so the residue reads harmless.
- **Verdict:** REFERENCE
- **Applies to:** the sand analogue: `sparkSand` (carry, 0.14–0.26 s) → `dustPuff`/`domeShell` (residue) → `grain`/`CRATER_WISP` (settle); C4 §1.6; QA-VIS-02
- **How:** The boom's materials hand off in place and direction: bright sand-light sparks along d₆, then warm dust thinning outward, then a few settling grains and the crater's slow wisp in S09. Each later stage is dimmer and slower than the one before, so nothing in the residue re-expands or reads as a new hit.
- **Check:** QA-VIS-02

### L03-0097 · K-05, K-06, S04, S05
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Negative space channels inside radial bursts.md`
- **Gist:** Design a burst's empty channels first (attacker to contact, around the target's outline, between lobes) so the action stays findable from every view.
- **Verdict:** APPLIED
- **Applies to:** C4 §6 readability audit (nothing within 1.5 studs of either head; sparks in the plane between fists or along d₆); S04 splash gap; QA-VIS-02, QA-CAM-10
- **How:** Three channels are protected: Battle Beast's arm from shoulder to fist, the opponent's head and torso outline, and in S04 the gap between the two fists where the sun core sits. Phase C reviews new ornaments (motes, grit) against those channels; any layer that fills one is cut first.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0098 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Offline lints for effect artifact readiness.md`
- **Gist:** Lint effect artifacts offline (structure, resources, lifecycle, assumptions, review status), parse code with a real parser, and prove the lint against broken fixtures.
- **Verdict:** CONSTRAINT
- **Applies to:** `RobloxGames/Pending324/beast324/` staging and `manifest.json` (bytes, FNV-1a); C7 §11; QA-CON-05
- **How:** Before Phase C installs anything, the staged files are linted offline: Luau parsed with a real parser (not a text grep), every `rbxassetid` checked against C4's 13-id allow-list, no Animation/AnimationTrack use, no mid-line comments, byte counts and FNV in the manifest. Each check is proven once against a deliberately broken copy.
- **Check:** QA-CON-05, QA-VFX-01

### L03-0099 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Parameter search with fixed cameras and controlled variants.md`
- **Gist:** Search parameters in a small, explainable family with fixed camera, timing, background and seed, criteria set beforehand, robustness re-checked across cameras.
- **Verdict:** REFERENCE
- **Applies to:** Phase C tuning of PRESETS against C1's lenses; C8 §7.2 "must read" lines; QA-VIS-02
- **How:** If a family needs tuning (say dust-wall size), Phase C varies only that value over three to five steps from the S06 lens, with the acceptance criterion written first ("column bases and the falling foe stay visible"), then rechecks the chosen value from S07's low lens before adopting it.
- **Check:** QA-VIS-02

### L03-0100 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\ParticleEmitter compilers with bounded property contracts.md`
- **Gist:** Compile emitters from an allowlisted contract: separate continuous layers from bursts, key bursts to event ids, state follow behaviour, verify asset readiness.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 `LAYERS`/`PRESETS` (from SpiderFX323U); burst latch and re-arm; stream windows; director preload; QA-VFX-01, QA-VFX-05
- **How:** Layers set only allow-listed ParticleEmitter properties; bursts are keyed to their row id and fire once per pass (re-armed only on rewind, so a hold never double-emits); streams have explicit start, stop and Enabled-off tail; every texture id is preloaded and allow-listed. World-space emission (no LockedToPart) is stated per layer, FX-SUN excepted.
- **Check:** QA-VFX-01, QA-VFX-05

### L03-0101 · B4, B8
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Phase portraits for charging resonance.md`
- **Gist:** Escalate a charge through several coordinated variables rather than scale alone, keep the release distinct from any pulse, and design a clean transition into release.
- **Verdict:** REFERENCE
- **Applies to:** B4 slow motion 6.40–8.75 (the "charge" before the clash); the roar inhale 13.05–13.30; C2 §5, C4 §3.6, C5 §4; QA-VIS-01
- **How:** The slow window escalates on several variables at once: the right arm draws back further, the grade's contrast rises (+0.16), the wakes stack, the sound thins to the hush. Nothing pulses or flashes inside it, so the first bright event of the cut is the 9.00 release; the ramp out (8.50–8.75) is the transition into release.
- **Check:** QA-VIS-01, QA-VFX-02

### L03-0102 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Procedural cross sections and taper preservation.md`
- **Gist:** A curve-built mesh needs an explicit cross-section and taper, or it twists, collapses or reads as the wrong material even with a correct centreline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no curve-built mesh is made; 324 effects are non-mesh (brief §1.2-4).
- **Check:** —

### L03-0103 · S04, S05, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Reference evidence cards before effect reconstruction.md`
- **Gist:** Before rebuilding a reference effect, record an evidence card of source, version, interval, review mode, camera motion, landmarks and open questions.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts M1–M6; C4 receipts (R1, R2 owner clips, the M2 dark ring); QA-VIS-04
- **How:** Every borrowed effect idea carries its card: the comic splash is "description" only (no file); M2 Invincible vs Omni-Man is sampled frames with timestamps; the owner clips (M4) are contact sheets. A construction guess (for example "the dark ring is a second soft ring") is labelled a hypothesis, never a recovered fact.
- **Check:** QA-VIS-04

### L03-0104 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Regression galleries and evidence-based promotion.md`
- **Gist:** Promote effects through labelled evidence states (proposal, offline, export, isolated preview, reviewed gameplay), keep baselines and failures, and never average away blocking defects.
- **Verdict:** REFERENCE
- **Applies to:** C8 §9 evidence pack `04 Characters and Pop Culture/SMASH Roster/Media/Battle Beast 324/`; final report; QA-VIS-01…04
- **How:** Each still in the evidence pack is labelled with its state (chapter spec, Edit-harness preview, owner Play recording) and kept beside the earlier version it replaced. A blocking defect at one K-id (say K-06 at scale 2.0) stays open in FOUND even if every other still passes.
- **Check:** QA-VIS-03, QA-VIS-04

### L03-0105 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Resumable authoring after failed tool calls.md`
- **Gist:** Checkpoint authoring stages with evidence; after a failed or timed-out call, inspect the actual state before retrying so nothing is doubled or deleted.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C install order (C7 §11.4); the asset copy into `ServerStorage.OnDemand310.Beast324Assets` (C7 §7.2, idempotent); backups `UltimateBackups/<Name>_pre324v`; 06 Build log
- **How:** Each Phase C step logs its checkpoint (backup made, folder copied with part count, module installed with bytes/FNV). After a timed-out or crashed Studio call, the next action is a read-only inspection of what exists, never a blind rerun that could duplicate `Beast324Assets` or overwrite a backup (owner rule: reopen Studio and continue).
- **Check:** QA-CON-04, QA-CON-05

### L03-0106 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Simulation caches and baked output provenance.md`
- **Gist:** Treat a simulation bake as a derived artifact with recorded scene revision, range, settings and output; never mix stale and fresh cache frames.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no simulation or bake is used; the debris is closed-form τ-tracks (L03-0008).
- **Check:** —

### L03-0107 · FX-LAUNCH, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Stable point identity for deterministic variation.md`
- **Gist:** A seed gives stable variation only when the elements receiving random values keep stable identities; never change seed and tested parameter together.
- **Verdict:** CONSTRAINT
- **Applies to:** rocks `R01–R12`, `SLAB_1–4`, `SHARD_1–3`, `CRASH_R1–R5`; Low-tier subset; C4 §3.8, §5.3; QA-FPS-03
- **How:** Each rock is a named row with its own p0, v0 and spin, so thinning is by id, not by "first N": Low keeps R01, R02, R04, R06, R07, R09, R10, R12 (C4 §3.8). If Phase C nudges one rock off a sightline (±2 studs x0 or ±4 vy), only that row changes and the others are untouched.
- **Check:** QA-FPS-03, QA-ACC-06

### L03-0108 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Style grammar for heroes sharing one color.md`
- **Gist:** Heroes sharing a colour family need identity from contour, motion, edge texture, organisation and ending behaviour; test with a neutral colour before restoring the palette.
- **Verdict:** REFERENCE
- **Applies to:** C4 §1.2 (borrowed ring construction from the Invincible 324 air boom); FX-CLASH, FX-BOOM; QA-VIS-02
- **How:** Battle Beast's boom reuses Invincible 324's bright-plus-dark ring idea, so his identity must come from more than palette: his effects are sand and stone (dust fronts, torn rock, ground-hugging roar disc) and they end in settling grit, where Invincible's air booms are thin rings that vanish. Review checks the S05/S06 stills in grayscale for that difference.
- **Check:** QA-VIS-02

### L03-0109 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Texture pass baking without accidental lighting.md`
- **Gist:** Decide what each baked map represents, keep lighting out of albedo, and verify target images and conventions rather than trusting a successful bake.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no texture is baked; the 281 props keep their existing materials.
- **Check:** —

### L03-0110 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Torsion and release in vortex columns.md`
- **Gist:** A vortex reads as one twisting volume when rotational phase varies with height around a stable axis, releasing stored twist outward.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — no vortex or twisting column exists; the crash dust column (`CRASH_COLUMN`) is a short rising plume, not a vortex.
- **Check:** —

### L03-0111 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Trail compilers with path probes and reset fixtures.md`
- **Gist:** A trail plan must describe recorded history: attachment pair, lifetime, discontinuity policy and reset on relocation or reuse, proven with path fixtures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Trail instance is created (C4 §1.1; 323 R-47 replaced trails with Beam ribbons, and 324 needs no limb smear, C4 §4.9).
- **Check:** —

### L03-0112 · FX-BOOM, FX-PILLAR, S06
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Traveling pressure fronts across geometry.md`
- **Gist:** A pressure wave should advance as one coherent front, with local responses only on real surfaces as it reaches them, never a flat ring sliding through steps.
- **Verdict:** APPLIED
- **Applies to:** `BOOM_FRONT` (120 studs/τs), `BOOM_GROUND` (τ 7.5708 = 28/120 after K-06), `PEEL_*` (τ 7.7208–7.7375), FX-PILLAR (τ 7.6542); C4 §4.9; QA-VIS-02
- **How:** The boom is one front with a single speed, and every local response fires when that front reaches it: the ground ring under K 0.2333 τ-s after the blow, the cracked column at 38.0 studs, the six column tops at 45.5–48.2 studs, each rounded to its real frame. Seen from S06's high wide, the peels ripple outward in order of distance.
- **Check:** QA-VIS-02

### L03-0113 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\VFXForge capability verification without invented commands.md`
- **Gist:** Research VFX Forge as zilibobi's plugin, keep publisher claims, local package, active plugin and runtime module as separate records, and never invent commands.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the version-record rule is applied at L03-0009 and the no-runtime rule at L03-0005.
- **Check:** —

## 03 VFX\Cinematic Atlas\VFX appearance refinement lab

### L03-0114 · FX-DIVE, FX-SLOW, FX-BOOM
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A stronger trail body can compete with its moving head.md`
- **Gist:** A heavier trail body competes with the moving head that marks the current position; give each layer one job and keep the active cue dominant.
- **Verdict:** REFERENCE
- **Applies to:** `DIVE_WAKE`, `RISE_WAKE`, `FALL_WAKE` versus the moving bodies; C4 §4.6–4.7, §4.9; QA-VIS-01
- **How:** The fists and bodies are the "head"; the wake rings are history. The rings stay ≥ 0.55 transparent and grow only to 5 studs, so in the S04 splash the two fists remain the dominant cue and the corridors of rings read as where they came from, not as active threats.
- **Check:** QA-VIS-01, QA-CAM-10

### L03-0115 · FX-SLOW
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A wider streak can make its beads more obvious.md`
- **Gist:** Widening a segmented trail made it fuller but left the beads; width answers thinness, not discontinuity, which needs a different construction.
- **Verdict:** REFERENCE
- **Applies to:** `RISE_WAKE`/`DIVE_WAKE` ring stacks; `windBody` air streaks; QA-VIS-02
- **How:** In S04 the wake rings are meant to read as discrete frozen rings (three or four per path). If review instead wants a continuous corridor, the fix is construction (more rings per τ-second or a different layer), not wider rings, which would only enlarge each bead near the fists.
- **Check:** QA-VIS-02

### L03-0116 · FX-ROAR, FX-BOOM, global
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\An unchanged cleanup clock can have a different visible tail.md`
- **Gist:** A wider effect seemed to linger with unchanged lifetime; log separately when the source stops, when attention is released and when cleanup ends.
- **Verdict:** REFERENCE
- **Applies to:** C4 lifecycle per family; FX-ROAR (roar 13.30–14.20, layers gone by 14.60); FX-BOOM dust wall; QA-VFX-05
- **How:** For each family the build log keeps three times: source stop (roar sheet and rings born by 14.05), attention released (the roar reads finished at the 14.20 settle), cleanup (last particle gone before the S09 cut at 14.60). If a Phase C size change makes the dust wall look longer, the fix is its transparency curve, not its lifetime.
- **Check:** QA-VFX-05, QA-VIS-02

### L03-0117 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\Ask an AI appearance assistant for a comparison and a verdict.md`
- **Gist:** Give an AI appearance task one defect and one constrained change, demand a comparison able to disprove it, and report mixed verdicts visually.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the one-change, disprovable-comparison, mixed-verdict rule is applied at L03-0004, L03-0032 and L03-0052.
- **Check:** —

### L03-0118 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\INDEX.md`
- **Gist:** Index of the trail-width appearance lab: one width change, fuller but still beaded, contrast unresolved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0114…0117, 0119, 0120.
- **Check:** —

### L03-0119 · S04, S05, FX-SLOW, FX-CLASH
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\More coverage does not solve a weak light-background tail.md`
- **Gist:** More coverage did not rescue a pale tail on a light field; contrast is a value problem, and LightEmission blends rather than illuminates.
- **Verdict:** APPLIED
- **Applies to:** pale layers against the bright sky around K and FX-SUN (`wakeRing`, `ringBright`, `crescentDisc`); dark warm twins; the FX light; C4 §1.2, §3.4; QA-VIS-02
- **How:** The clash and splash happen in front of the brightest sky in the cut, so pale rings and wakes are never made bigger to read there; value carries them (dark warm twin 112, 84, 56 at LightEmission 0). Light on the fighters' undersides comes from the real FX PointLight, never from raising particle LightEmission.
- **Check:** QA-VIS-02, QA-VFX-06

### L03-0120 · S03, S06, global
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\The same width reads differently after minification.md`
- **Gist:** Effects read differently when small; judge at real display size, keep native evidence too, and let quality tiers preserve meaning rather than just scale down.
- **Verdict:** APPLIED
- **Applies to:** the wides S03 (launch at 6.20, H ≈ 63) and S06 (ground ring, crash, H ≈ 81–104); C4 §3.8 tiers, §6 audit; QA-ACC-06, QA-VIS-02
- **How:** The launch crown and the crash column are judged at their real share of the S03/S06 frames (4–16 % of H), not in close previews. Low tier halves counts but keeps every family's source, direction and dominant shape (rings, fronts, hanging rocks thinned to 8, never removed), and QA-ACC-06 reviews those stills at Low.
- **Check:** QA-ACC-06, QA-VIS-02

## 01 Cutscenes\Cinematic Atlas\Visual studies

### L03-0121 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Doctor Fate - gesture symbol and dimensional layering.md`
- **Gist:** Sampled trailer stills show Doctor Fate's magic at hand, body and emblem scales in several colours, so one preset cannot describe it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — sigil and emblem magic has no counterpart in Battle Beast's sand-and-pressure cut.
- **Check:** —

### L03-0122 · K-01, K-08, K-12, FX-LAND1, FX-LAND2, FX-ROAR
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Gemini Skins - separating costume identity from active energy.md`
- **Gist:** Sampled showcase stills separate persistent costume accents from temporary action energy; a broad ground-level field must not hide feet and contact points.
- **Verdict:** APPLIED
- **Applies to:** `LAND1` and `LAND2` fronts (≤ 0.35·H, below y 1.5 at L2), `ROAR_SHEET` (below knee height), `WIND_DRIFT` (transparency ≥ 0.78); C4 §4.2, §4.11–4.12, §6; QA-ANI-07, QA-VIS-02
- **How:** Every ground-hugging layer is capped so the planted soles, the mace head and palm_R stay visible on their contact frames (K-01 at 1.43, K-08 at 10.70, the braced roar stance K-12): fronts are thrown away from the lens, the roar sheet skims below the knee, and the arena drift is texture on the floor, never fog over the feet.
- **Check:** QA-VIS-02, QA-ANI-07

### L03-0123 · B1, B7, S02, S04, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Honor and Glory - heavy silhouettes and shield readability.md`
- **Gist:** Sampled film stills: weight reads from mass hierarchy, support changes, compression and settling rather than slow motion; one stable costume landmark links close and wide shots.
- **Verdict:** APPLIED
- **Applies to:** `BB_FERAL_LAND` at K-01 (1.43) and K-08 (10.70); backlit silhouettes in S02, S04, S09; C2 §3, C4 §3.2; QA-VIS-01
- **How:** Battle Beast's weight is told by support and compression (three-point landings that sink, hold 2–4 contact frames and settle), not by extra slow motion, which stays the one owner-requested window. Because the sun backlights S02, S04 and S09, his and the foe's stances must read as single dark shapes; the mane is the stable landmark across close and wide.
- **Check:** QA-VIS-01, QA-ANI-05

### L03-0124 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\INDEX.md`
- **Gist:** Index of four detailed sampled visual studies and six scouting cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0121…0131.
- **Check:** —

### L03-0125 · S03, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Metroid Dread - small playable silhouettes and clear threat contrast.md`
- **Gist:** Sampled trailer stills: a small figure stays identifiable when one strong cue survives and effects leave its silhouette clear.
- **Verdict:** REFERENCE
- **Applies to:** the small figures in the S03 pull-back and the S06 high wide (the foe streaking to X); C1 §3; QA-VIS-01
- **How:** In the wides each fighter keeps one strong cue clear of effects: Battle Beast's mane and forward lean in S03, the falling foe's body line against the pale sand in S06 (`FALL_TG` streaks stay behind him). If the dust dome hides the foe at 10.0–10.2, the dome thins, not the shot.
- **Check:** QA-VIS-01

### L03-0126 · K-05, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Still Here - ribbon identity and controlled brightness.md`
- **Gist:** Sampled film stills: a ribbon reads through a broad directional body with sparse strands and gaps; extreme flashes stay brief, bounded and come after direction is understood.
- **Verdict:** REFERENCE
- **Applies to:** the two warm flashes (9.00, 9.30; transparency 0.78–0.90); C4 §3.5; QA-VFX-02, QA-VFX-06
- **How:** The film's full-frame flash is the counter-example the owner forbids (no blinding white). 324 keeps only its timing lesson: the flash comes after S03–S04 have made both directions clear, lasts two frames, is warm (255, 214, 160) and never hides the bodies.
- **Check:** QA-VFX-02, QA-VFX-06

### L03-0127 · B1, B3, B4, S01, S03
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Call - turning a small ignition into directional flight.md`
- **Gist:** Sampled film stills: a launch escalates from a small face cue, to a distant positional beat, to a flight shape aligned with the body.
- **Verdict:** APPLIED
- **Applies to:** headSnap 2.25 (S01); the S03 pull-back; load 5.85 and launch 6.20; `BB_RISE_PUNCH`; C1 §4.1–4.2, C2 §4.3–4.4; QA-VIS-01
- **How:** Battle Beast's launch follows the same ladder: the small cue is his head snapping up to the sky at 2.25 (the cut motivation), the positional beat is the S03 pull-back that shows L, K and the diving foe in one frame, and the flight shape is the rise with body, lead arm and travel on one diagonal. Launch markers: commit 5.85, leave support 6.20, maximum extension at the splash.
- **Check:** QA-VIS-01, QA-CAM-06

### L03-0128 · K-05, B8, FX-ROAR
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Hex - graphic magic that follows a readable gesture.md`
- **Gist:** Sampled film stills: an effect reads when it grows from a readable gesture, keeps empty space, and lets its outline and core decay differently.
- **Verdict:** REFERENCE
- **Applies to:** FX-ROAR (born from the braced stance and the head-back pose); FX-CLASH (born at the fists); C4 §4.8, §4.12; QA-VIS-01
- **How:** Each signature effect visibly grows out of a body gesture already read: the roar's sheet and rings start at his soles and the sky rings above his thrown-back head only after the inhale (13.05–13.30) has shown the pose; the clash sheet starts between the knuckles. Neither is allowed to appear before its gesture has registered.
- **Check:** QA-VIS-01

### L03-0129 · S03, S05, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Witcher 4 tech demo - visual continuity across world scales.md`
- **Gist:** Sampled tech-demo stills: a change of scale stays followable when one anchor (a hero, prop, route or landmark) links close detail to the wide view.
- **Verdict:** APPLIED
- **Applies to:** S03 pull-back (40 → 70° FOV, from behind his shoulder to the full arena); S05 → S06 cut at 9.55; C1 §4.2; QA-CAM-06
- **How:** Every large scale change keeps one anchor in frame: in the S03 pull-back it is Battle Beast himself under the NW lintel, so the arena and K are revealed around a body the eye already holds; across the 9.55 cut it is the falling foe's line toward X. A reviewer must find the same subject in the first frame after each cut.
- **Check:** QA-CAM-06, QA-VIS-01

### L03-0130 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Warframe 1999 gameplay trailer - effect density in occupied scenes.md`
- **Gist:** Sampled trailer stills raise the density question: add effect layers one at a time and record the first that hides the target or attack direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the add-one-layer-at-a-time review is applied to the S04 splash at L03-0068.
- **Check:** —

### L03-0131 · S03, S04, S05, S06, S07, S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Welcome to Noxus - alternate action and political staging.md`
- **Gist:** Sampled film stills: alternate wide spatial context with precise hand or face detail, setting up the route before the gesture and returning wide to explain results.
- **Verdict:** REFERENCE
- **Applies to:** the cut rhythm wide S03 → detail S04 (fists, sun gap) → medium S05 → wide S06 → low close S07 → face S08b; C1 §3; QA-VIS-01
- **How:** The shot list already alternates scale this way; the transferable check is that every close detail is preceded by a wide that set its geography (S03 before the S04 fists, S06 before the S07 landing) and every big result is shown wide (the boom in S06) before the next close.
- **Check:** QA-VIS-01

## 04 Characters and Pop Culture\Directed Production\Character Direction

### L03-0132 · B1, B2, K-01
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\01 Batman - direct the approach before the gadget.md`
- **Gist:** Batman study (sampled stills): show the decision before the gadget, give the grapple a chosen anchor, and ledger the descent into a supported landing with a named foot.
- **Verdict:** REFERENCE
- **Applies to:** B1 vault and landing (airborne ownership, first contact at 1.43, supported rise); headSnap 2.25; C2 §4.1–4.2; QA-ANI-05, QA-ANI-09
- **How:** Battle Beast's descent is ledgered the same way: airborne from the crest (0.55) to first contact at 1.43 (both soles and the mace head), then a supported rise with tucked thighs, never a split. The decision is shown before the action: his head snaps up to find the rival (2.25) before the cut and before he starts to sprint.
- **Check:** QA-ANI-05, QA-ANI-09

### L03-0133 · S03, K-06
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\02 Flash - speed needs a geography reset.md`
- **Gist:** Flash study (sampled stills): speed must show start, route, target and end with a wide geography reset, and the final punch stays at full speed.
- **Verdict:** APPLIED
- **Applies to:** S03 wide (start L, route, the diving foe, clash point K in one frame); K-06 at full speed (slow motion ends 8.75); brief §8.2; QA-CAM-05, QA-FPS-02
- **How:** The owner's "do not slow the final punch" applies to Battle Beast too: the slow window covers only the approach (6.40–8.75), and both K-05 and K-06 play at rate 1 with hit-stops only. S03 is the geography reset that makes the fast convergence readable: both bodies, the line and the point in the sky in one frame before slowing.
- **Check:** QA-FPS-02, QA-CAM-05

### L03-0134 · B2, B4, K-05
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\03 Superman - flight separation and ethical framing.md`
- **Gist:** Superman study (sampled stills): flight poses differ for approach, braking and bracing; stage contact with minimal overlap, then restore separation to read consequence.
- **Verdict:** REFERENCE
- **Applies to:** `TG_APEX`, `TG_DIVE`, `TG_RECOIL`; K-05 fist-only overlap; the separation after K-06; C3 §2; QA-ANI-12
- **How:** The opponent has three distinct air poses (holding at the apex, diving on the diagonal, recoiling with the guard open), never one flat pose sliding along the path. At K-05 only the knuckles overlap (≤ 0.2), and after K-06 the bodies separate fast (foe along d₆, Battle Beast's recoil arc) so the consequence reads in S05/S06.
- **Check:** QA-ANI-12, QA-ANI-10

### L03-0135 · K-01, K-07, K-08, B7, FX-LAND2, FX-CRASH
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\04 Hulk - land somewhere meaningful.md`
- **Gist:** Hulk study (sampled stills): force needs a destination; plan landing place, facing and footprint, never snap the root afterwards, and order impact layers after contact.
- **Verdict:** APPLIED
- **Applies to:** landings L1 (1.43), X crash (10.20), L2 (10.70) and the Rim; C2 §4.1, §4.6; C4 §4.2, §4.10–4.11; QA-ANI-03, QA-ANI-18, QA-VIS-01
- **How:** Every landing has a planned spot, facing and footprint: L1 facing −z toward the arena, L2 facing the crater so the three steps lead to the Rim, the foe at X face-up. No root snap after landing (turns are stepped). Dust layers start on the contact frame, never before, and the densest dust is thrown away from the lens so the compression stays visible.
- **Check:** QA-ANI-03, QA-ANI-18, QA-VIS-01

### L03-0136 · B1, B3
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\05 Spider-Man - web anchors and action handoffs.md`
- **Gist:** Spider-Man study (sampled stills): show each anchor before relying on it, chain notice, act, release and arrive, and end every acrobatic phrase in a pose that starts the next.
- **Verdict:** REFERENCE
- **Applies to:** B1–B3 phrase chain (landing → rise → set → sprint → load); C2 §4.2–4.3; QA-ANI-05
- **How:** Web specifics do not transfer, but the hand-off rule does: each Battle Beast phrase ends in the pose the next one needs (the landing rises into a forward set, the set's first step is the sprint's first plant, the sprint's last plant is the load), so no shot hides a reset.
- **Check:** QA-ANI-05, QA-ANI-16

### L03-0137 · B5, K-05, K-06, S05
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\06 Wolverine - pressure with readable recovery.md`
- **Gist:** Wolverine study (sampled stills): pressure needs a different intention per strike, a stable camera reference, distinct active and recovering arms, and weight-bearing steps.
- **Verdict:** APPLIED
- **Applies to:** `BB_RISE_PUNCH` → K-05 → `BB_HAYMAKER` → K-06; S05 perpendicular lens; C2 §4.5; QA-ANI-02, QA-VIS-01
- **How:** The two blows have different intentions: K-05 meets force with force (left fist on the foe's right, neither wins outright), K-06 spends the advantage (right haymaker through the opened guard). The left arm visibly recovers back as the right whips through, and S05 holds one perpendicular reference so left/right never flips between the hits.
- **Check:** QA-ANI-02, QA-CAM-06, QA-VIS-01

### L03-0138 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\07 Iron Man - direct the weapon system.md`
- **Gist:** Iron Man study (sampled stills): technology reads as a system when each weapon answers a visible situation, with commitment scaled to the weapon and exact origins.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — Battle Beast fights bare-fisted; no weapon system or emitter chain exists in this cut.
- **Check:** —

### L03-0139 · S02, B2, B9, FX-DIVE
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\08 Omni-Man - held threat and the cost of motion.md`
- **Gist:** Omni-Man study (sampled stills): a held image stays active through unequal intention and distance; constant idling kills hierarchy, and the burst must change the relationship.
- **Verdict:** APPLIED
- **Applies to:** `TG_APEX` hold 2.60–3.00 and tip-over 3.00–3.40; dive streams gated off during the hold; S09 final image; C3 §2.3; C4 §4.6; QA-ANI-16, QA-VIS-01
- **How:** The opponent's apex hold is active stillness: one root owner, breathing only (no idle bob), a single head turn toward Battle Beast as the new information, no VFX until the dive commits at 3.40. The burst changes the relationship (the foe that held the sky ends in the crater), and S09 must read as a different power balance from S02.
- **Check:** QA-ANI-16, QA-VIS-01

### L03-0140 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\09 Larfleeze - possessive acting without an orange recolor.md`
- **Gist:** Larfleeze study (static cover only; the animation lead was unavailable): make possession readable before power; the mesh-construct exception stays Green Lantern's alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — possession acting and construct rules do not bear on the Battle Beast clash; the non-mesh rule it restates is already binding (brief §1.2-4).
- **Check:** —

### L03-0141 · global
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\10 Source ledger and character acceptance brief.md`
- **Gist:** Source ledger for the character studies (all sampled stills) plus a production prompt: objective first, per-phrase ledger, effects-off pass, target-side review.
- **Verdict:** CONSTRAINT
- **Applies to:** C1–C3 phrase tables; C8 §7 (effects-off pass, target-side review); C6 receipts; QA-VIS-01, QA-VIS-04
- **How:** Every 324 phrase (B1–B9) states attention target, support state, root owner, active prop (the mace until 1.80), VFX origin, visible consequence and recovery destination. C8's review runs a stable-camera effects-off pass and a target-side pass (the victim's view of the dive and the hit), and the report states which checks ran and which could not.
- **Check:** QA-VIS-01, QA-VIS-04

### L03-0142 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\INDEX.md`
- **Gist:** Index of nine character-direction studies by directing question, with a reading route and the Eclipse/Forge tool line.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0132…0141.
- **Check:** —

## 01 Cutscenes\Directed Production\Direction and Trailers

### L03-0143 · global, B7, B9
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\01 Duration that earns its place.md`
- **Gist:** Time is earned by a change in understanding: give each beat noticing, change and receiving intervals, keep fast actions fast, and judge pacing at real time.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (18.00 s argued) and §5 beat sheet; B7 settle and B9 final image; C1 §3; QA-VIS-01
- **How:** Each beat already maps to the three intervals: B2's apex hold (2.60–3.00) is the noticing, the dive the change, S03's convergence the receiving; after the boom, B7 (10.55–11.75) and B9 (14.60–18.00) are receiving intervals that keep moving (dust settling, mane in the wind, a slow push-out) rather than freezing. Both strikes stay at full speed.
- **Check:** QA-VIS-01, QA-ANI-16

### L03-0144 · S00–S09, global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\02 Shot contracts and continuity ledgers.md`
- **Gist:** Give each shot a one-screen contract with start, turn and end states, name who owns travel, and keep per-object continuity ledgers with boundary stills; causal props must be visible when they act.
- **Verdict:** APPLIED
- **Applies to:** C1 per-shot sections; boundary stills at the 8.3 cut frames; continuity rows for the mace, the free pillar, both craters, the slabs and torn rocks; C8 §7.3; QA-CAM-01, QA-VIS-01
- **How:** Phase C captures the last and first frame at every cut (0.30, 2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75, 13.05, 14.60) and checks each continuing object against its ledger row: mace in hand until 1.80 then standing; pillar intact until 9.6833 then cracked; pit at L from 6.20; crater at X from 10.20; rocks landed by 10.53. One owner moves each body (the composer root), the camera tracks the chest, never the head.
- **Check:** QA-CAM-01, QA-VIS-01

### L03-0145 · S02, S04, S08a
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\03 Directing attention between characters.md`
- **Gist:** Write an attention score of who owns each moment and what softens, keeping the decisive silhouette clear through in-betweens and at small size.
- **Verdict:** REFERENCE
- **Applies to:** attention owners: S01 Battle Beast, S02 the foe, S03–S05 shared, S08a Battle Beast with the downed foe softened (breathing only), S09 Battle Beast; C1 §3; QA-VIS-01
- **How:** Each shot has one owner and the other actor quiets: in S02 Battle Beast is off-screen; in S08a the foe only breathes until the stir at 15.50 so the stalk owns the shot. QA-VIS also reviews S04 and S05 at reduced (phone) size to check the fists and the gap stay readable.
- **Check:** QA-VIS-01

### L03-0146 · S01–S09
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\04 Causality and editorial bridges.md`
- **Gist:** Make shots say "because", not "then": bridge cuts by action, gaze, shape or sound, keep geography anchors, and never patch a cut with a flash.
- **Verdict:** APPLIED
- **Applies to:** every cut of brief §8.3; C1 §2.4 cut audit; QA-CAM-01, QA-CAM-06, QA-VFX-02
- **How:** Each cut has a named bridge: 2.60 gaze (his head snaps up → the foe in the sun), 4.40 action (the dive continues into the wide), 6.60 action (the launch arc continues into the slowed splash), 8.75 time (rate snaps to 1), 9.55 action (foe driven down into S06), 10.55 action (Battle Beast falling into S07), 11.75 and 13.05 gaze. The two flashes sit on the hits (9.00, 9.30), never on a cut.
- **Check:** QA-CAM-01, QA-CAM-06, QA-VFX-02

### L03-0147 · FX-PILLAR, FX-LAUNCH, FX-BOOM, FX-SETTLE
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\05 Set props and VFX as directed performers.md`
- **Gist:** Give story-relevant set elements and effects a response schedule, choose stillness deliberately, and stage effects with source, travel, interaction and disappearance.
- **Verdict:** APPLIED
- **Applies to:** C4 §5 props (slabs, rocks, pillar swap, craters, the standing mace); response timing by front arrival; C4 §4; QA-VIS-02
- **How:** Every set element has a scheduled state: the slabs heave at 6.20 and settle by τ 7.80; the pillar holds intact until the boom front reaches its dent (9.6833), then cracks; column tops peel in distance order; the mace stays deliberately still as the world moves around it. No set element reacts before its cause arrives.
- **Check:** QA-VIS-02, QA-ANI-18

### L03-0148 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\06 Trailer purpose and promises to the player.md`
- **Gist:** A trailer needs a stated purpose and at most three promises, each proven by honest footage, with staged cinematic material labelled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — no trailer is produced for update 324; the cut is an in-game ultimate, not marketing footage.
- **Check:** —

### L03-0149 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\07 Trailer capture and the Alyx interaction study.md`
- **Gist:** Plan captures by verb and outcome with a slate, handles before and after, and one clean full take of each action.
- **Verdict:** REFERENCE
- **Applies to:** C8 §8 owner Play sessions A–C and §9 evidence pack; QA-VIS-03
- **How:** Each owner recording is slated (session, target hero and scale, quality tier) and covers the full 18 s with handles from the trigger to gameplay return, so the evidence shows one clean uncut take of the ultimate before any stills are pulled from it.
- **Check:** QA-VIS-03

### L03-0150 · AU, S04, K-06
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\08 Sound direction and honest audio review.md`
- **Gist:** Tie every sound to an event with a job, separate world from editorial sound, plan silences, and never certify a mix without listening.
- **Verdict:** APPLIED
- **Applies to:** `CinemaCues264.Q.Beast324` (cues keyed to §8.3 event names); the hush [9.18, 9.30); slow-motion treatment 6.40–8.75; C5 §1.2, §11.2; QA-AUD-01…04
- **How:** Every cue is keyed to a named event (land1, launch, clash, blow, crash, roar) rather than a free offset; the slowed beds are editorial, the impacts world sound; the planned silence before the blow is the hush (beds silent 9.18–9.30). C5's listening pass is mandatory: no mix is reported good from the table alone.
- **Check:** QA-AUD-03, QA-AUD-04

### L03-0151 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\09 Iteration without rushing or endless polish.md`
- **Gist:** Spend time on named uncertainties through gates (intent, layout, performance, presentation, runtime), log specific defects, change one variable, and hand off honestly.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 build order (camera-only pass with mannequins → bodies with effects off → VFX and audio → config and full QA); 06 Build log defect format; C8 §10
- **How:** The build order is the gate list: geography and screen direction approved with mannequins before any animation; the clash bodies (B3–B6) with effects off before B1–B2 and B7–B9; VFX only on approved motion. A broken layout found during VFX sends the shot back to layout. Defects are logged as exact observations ("camera aim follows the head at 9.05").
- **Check:** QA-VIS-01, QA-CAM-02

### L03-0152 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\10 Director practice and production prompt.md`
- **Gist:** Four practice drills and a reusable director prompt: purpose first, an attention timeline, shot contracts, block before polish, and an evidence ledger.
- **Verdict:** REFERENCE
- **Applies to:** brief §3 (purpose, choice, complication, decisive change, consequence); C1/C8 practice; QA-VIS-01
- **How:** The brief already answers the prompt's opening: purpose (Battle Beast wins a worthy clash), choice (he drops the mace and meets his rival bare-fisted), complication (the rival owns the sky), decisive change (K-06), consequence (the crater and the roar). Its eight-second exchange drill matches the K-05/K-06 block Phase C proves first.
- **Check:** QA-VIS-01

### L03-0153 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\INDEX.md`
- **Gist:** Index of ten direction and trailer notes with their evidence scope (sampled Alyx and Animation Mentor frames; no audio or continuous review).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0143…0152.
- **Check:** —

## 02 R6 Animation\Directed Production\Eclipse and Animation

### L03-0154 · global, C2
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\01 Eclipse-only production with deliberate blocking.md`
- **Gist:** Eclipse-only route: write the objective, sketch five key poses with floor contacts, block whole ideas, then refine root and support before limbs and compare saved versions.
- **Verdict:** REFERENCE
- **Applies to:** C2 pose library and blocking order; Eclipse as review/authoring tool (brief §1.2-10); BeastData324 `poses`; QA-ANI-05
- **How:** 324's poses are data in `BeastData324` played by the composer, with Eclipse used to review and author them (no exported Animation asset). The order still applies: the §7.4 signature poses with their floor contacts first, then breakdowns that explain each transition, then root and support, then torso and arms, then head and mane.
- **Check:** QA-ANI-05, QA-CON-05

### L03-0155 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\02 Eclipse and Blender are three different exchanges.md`
- **Gist:** Rig import, armature export and animation sync between Eclipse and Blender are separate exchanges, each needing its own witness and explicit bone maps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 324 uses no Eclipse–Blender exchange; poses are composer data and the set is reused from 281.
- **Check:** —

### L03-0156 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\03 Measured Blender bridge checks and limits.md`
- **Gist:** Executed bridge checks: axis round trips pass, exact 1° and 120° FOV boundaries fail, spins survive only with intermediate samples, and an animated camera parent drifts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Eclipse–Blender transfer is used; the spin-sampling lesson is applied where 324 has spins (L03-0206).
- **Check:** —

### L03-0157 · K-05, K-06, global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\04 FPS phase timing and the cost of retiming.md`
- **Gist:** State beats in seconds with FPS, move contact-linked effects, reactions and sounds together when retiming, and never scale a whole action uniformly.
- **Verdict:** CONSTRAINT
- **Applies to:** the 60 fps grid of brief §8; contact-linked rows at 9.00/9.30 (FX-CLASH/BOOM, flash frames 540/558, `clash`/`blow` cues, the foe's reaction); C7 §6.4 conversion table; QA-CON-02, QA-ANI-18
- **How:** All beats are in seconds on the 60 fps grid with both real t and τ. If any F± event moves (for example land1 by +0.05), its dust row, cue and reaction move with it in one edit and the conversion table is regenerated; the locked contacts and DamageAt never move. The slow motion is a rate map applied to the body clock, not a uniform stretch of the strikes, which keep 4–8 frames at rate 1.
- **Check:** QA-CON-02, QA-ANI-18

### L03-0158 · K-01…K-12
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\05 R6 support contacts and meaningful footwork.md`
- **Gist:** Ledger each support interval (planted, pivoting, releasing, airborne, landing), measure the right point with both per-frame and cumulative drift, and give every step a purpose.
- **Verdict:** APPLIED
- **Applies to:** C3 §3 contact ledger; the composer `plant` constraints; QA324 `plants` probe; C2 §4; QA-ANI-05, QA-ANI-06, QA-ANI-07
- **How:** Every Battle Beast support state is declared (vault airborne, K-01 three-point plant, K-02a rising plants, K-03 sprint plants ≥ 3 frames, K-04 load, airborne rise, K-08 landing, K-09…K-11 purposeful steps, K-12 braced roar) and probed at the sole corners: ≤ 0.05 per frame and ≤ 0.10 cumulative, with only the declared skids (≤ 0.6 at K-01, ≤ 0.4 at K-08) exempt. Each rim step has a job (closing on the crater).
- **Check:** QA-ANI-05, QA-ANI-06, QA-ANI-07

### L03-0159 · K-05, K-06, B5
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\06 Anime accents without R6 twitching.md`
- **Gist:** Purposeful discontinuity only: build strikes back from the contact pose, drive them with the whole body, time them in seconds, and define what holds during a held impact.
- **Verdict:** APPLIED
- **Applies to:** `BB_RISE_PUNCH` → K-05 pose → `BB_HAYMAKER` → K-06 pose; holds 3 and 4 (bodies and props frozen, particles at TimeScale 0.05, shake and flash on real t); C2 §4.5, C4 §1.5; QA-ANI-02, QA-ANI-19
- **How:** Both punches are authored backward from their contact poses at K and at the chest witness, with load in the torso and shoulder (rising body behind the left jab, hip-and-torso turn behind the haymaker). During each hold the contract is explicit: bodies and props do not move, the hit stack holds its birth frame, the camera shake and flash continue on real time. No random jitter is added.
- **Check:** QA-ANI-02, QA-ANI-19, QA-ANI-16

### L03-0160 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\07 Twitch diagnosis by the first failing stage.md`
- **Gist:** Find a twitch at its first failing stage (keys, export, runtime actor, camera, capture) before smoothing; Motor6D writers can fight, and spins and plants need their own witnesses.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 (only joint writer on the doubles); BeastDirector324 (Animator removed or idle on doubles, per 323); C8 §5.2 `stepsTau`; QA-ANI-01, QA-ANI-16
- **How:** A pop is localised before anything is smoothed: composer output sampled in Edit (data stage), the double's evaluated Motor6D transforms (runtime stage), the camera from a fixed diagnostic view, then the Play recording. The doubles have a single joint writer (the composer), so no Animator track or kit script competes; a 180°-crossing root turn gets an intermediate witness.
- **Check:** QA-ANI-01, QA-ANI-16, QA-CON-05

### L03-0161 · S01–S09
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\08 Camera calibration and shot-to-shot continuity.md`
- **Gist:** Calibrate framing, not lens numbers; give each camera move a verb, avoid aiming at a snapping head, record cut obligations, and plan every return path.
- **Verdict:** APPLIED
- **Applies to:** C1 shot verbs (S01 reveal then accompany, S02 reveal authority, S03 pull-back reveal, S04 slow-motion reveal, S05 punctuate twice, S06 prove scale, S07 consequence, S08 threat then release, S09 held result); look targets on the chest; `CameraLease324`; QA-CAM-02, QA-LIF-05
- **How:** Each shot's move has its verb and its framing is checked at 16:9, 4:3, 21:9 and 19.5:9 in picture coordinates, not by FOV alone. Look targets ride the torso, never the head, so the 2.25 head snap and the roar's head-back do not jerk the lens. The return path is the lease restore under black at 17.80 on every exit.
- **Check:** QA-CAM-02, QA-CAM-05, QA-LIF-05

### L03-0162 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\09 Actual reference review and community evidence.md`
- **Gist:** Sampled Eclipse tutorial stills and two community showcase snapshots; community reports, creator source, engine docs and inspected footage carry different evidence weight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — Eclipse armature-import and TikTok showcase evidence with no bearing on 324's composer-driven poses; the evidence-class rule is applied at L03-0103.
- **Check:** —

### L03-0163 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\10 Director and animator production prompt.md`
- **Gist:** The vault's operating directive for directed R6 cutscenes: references, purpose, seconds-and-FPS shot ledgers, R6 rules, first-stage diagnosis, non-mesh VFX, scoped cleanup and honest delivery.
- **Verdict:** APPLIED
- **Applies to:** the whole package (brief §1–§12, C1–C8); C8 §10 report (FIXED · IMPROVED · TESTED · FOUND · NEXT); QA-VIS-01…04
- **How:** 324 follows the directive point by point: reference receipts (C6), a purpose and objective (brief §3), seconds-and-FPS shot ledgers with support, prop and effect origins (C1–C4), the R6 crouch/kick standard (QA-ANI-09), effects-off review first, non-mesh VFX with origins, cleanup scoped to the cut's own resources, and a final report that separates statically verified, Edit-tested and Play-reviewed facts.
- **Check:** QA-VIS-01, QA-ANI-09, QA-LIF-02

### L03-0164 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\11 Proficiency benchmark and evidence gates.md`
- **Gist:** A library does not prove skill; a progressive benchmark of small exercises with failure conditions set beforehand, A/B comparisons and honest receipts does.
- **Verdict:** REFERENCE
- **Applies to:** C8 §3 test matrix (thresholds fixed before Phase C); 06 Build log A/B entries; QA-VIS-03
- **How:** Every 324 probe threshold is written before the build (for example K-05/K-06 within 0.2 at five scales, plants ≤ 0.05/0.10), so a pass cannot be argued after the fact; each revision is kept as A and B with the same camera, and the report never cites vault size as evidence of quality.
- **Check:** QA-ANI-10, QA-VIS-03

### L03-0165 · K-05, K-06, B5, B6
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\12 Real reference to R6 force and recovery.md`
- **Gist:** Sampled push-pull lesson adapted to R6: brace behind a defined contact, let a first attempt meet resistance and the strategy change, and show recovery when resistance gives way.
- **Verdict:** APPLIED
- **Applies to:** K-05 (force meets force, neither body passes), K-06 (changed strategy: the other fist through the opened guard), the recoil fall K → L2; C2 §4.5–4.6, C3 §2.5–2.7; QA-ANI-10, QA-ANI-14
- **How:** The clash is staged as this exact lesson: at K-05 both bodies are braced behind their fists and the first attempt is stopped; Battle Beast changes strategy (left arm recoils, right haymaker through the gap) and K-06 succeeds; when the resistance gives way his body continues on an unopposed recoil arc he must catch, landing at L2. The effects-off pass must read this without the stacks.
- **Check:** QA-ANI-10, QA-ANI-14, QA-VIS-01

### L03-0166 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\13 Historical Bane failure study and repair order.md`
- **Gist:** A historical Bane audit passed duration and damage checks but failed joints, contacts, plants and screen direction; repair support first, then contact, then camera.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 acceptance (QA-CON passing never implies QA-ANI or QA-CAM passing); repair order in Phase C; QA-ANI-05, QA-ANI-10, QA-CAM-06
- **How:** 324's contract checks (18.0 s, DamageAt 9.30, one damage event) are reported separately and cannot close a motion finding. If probes fail, Phase C repairs plants and support first, then K-05/K-06 contact, then camera and screen direction, rerunning only the affected probes plus neighbours, and keeps both exports.
- **Check:** QA-ANI-05, QA-ANI-10, QA-CAM-06

### L03-0167 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\INDEX.md`
- **Gist:** Index of thirteen Eclipse and animation notes, including two measured bridge experiments and the Bane failure study.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0154…0166.
- **Check:** —

## 90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19

### L03-0168 · —
- **Path:** `90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19\INDEX.md`
- **Gist:** Home index of the directed-production expansion: four tracks, the Blender bridge results and the evidence scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation and accounting; the tracks' notes are entered individually.
- **Check:** —

## 03 VFX\Directed Production\Modeling and Cinematic VFX

### L03-0169 · FX-PILLAR, FX-CRASH, S03, S06, S09
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\01 Model for the directed shot.md`
- **Gist:** Approve models from the shots that use them: three shape scales, silhouettes from the final lens, and a per-shot visibility ledger.
- **Verdict:** REFERENCE
- **Applies to:** reused 281 props (PillarCrack, Crater, Slabs, Debris, the mace); C1 §6 backdrop audit; QA-VIS-02
- **How:** Nothing is remodelled, but each reused prop is judged from the lens that needs it: the pillar crack from S06's high wide (does the split read at that size?), the crater bowl from S08a's lens inside it, the standing mace in S03 and S09. A prop that fails its shot is reframed or scaled within the set, not rebuilt.
- **Check:** QA-VIS-02

### L03-0170 · K-01, B1, QA-ANI-12
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\02 Rigid R6 accessories and contact envelopes.md`
- **Gist:** Rigid accessories belong to one body part; test them across the hero's real pose envelope and separate intended overlap from broken fitting, never shrinking the character.
- **Verdict:** APPLIED
- **Applies to:** the mace on `MaceGrip135F` (right arm, pose key `Weapon`, `Wardrobe134B`); the mane and costume on the double; the foe's kept costume; C2 §6; QA-ANI-12, QA-ANI-13
- **How:** The mace is owned by the right fist until release (1.80), then by the world; its grip offset is read from the double, not guessed. Battle Beast's accessories are checked across his envelope (BB_VAULT, BB_FERAL_LAND, BB_LOAD deep tuck, BB_RISE_PUNCH, BB_HAYMAKER, BB_ROAR); intended overlap is listed, everything else must clear by 0.2. No double is shrunk to hide clipping.
- **Check:** QA-ANI-12, QA-ANI-13

### L03-0171 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\03 Diagnose shading before rebuilding topology.md`
- **Gist:** Before rebuilding a mesh, classify the artifact (silhouette, geometry, shading, normal map or lighting) and change one variable at a time through the export pipeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no mesh is modelled or re-exported for 324; the 281 set is reused as imported.
- **Check:** —

### L03-0172 · FX-LAUNCH, FX-PILLAR, FX-CRASH
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\04 Materials and UVs across camera cuts.md`
- **Gist:** A material must read as one object across cuts: keep an identity sheet, test it under the strongest planned light and the closest view, and treat metalness as a material distinction, not shine.
- **Verdict:** REFERENCE
- **Applies to:** copied 281 props (Sand and Sandstone materials, manifest role colours); intact vs cracked PillarCrack; craters; C4 §5.1; QA-VIS-02
- **How:** The moving props keep the set's material identity in every shot: the torn rocks read as the same sandstone in S03's wide, S04's backlit close and S06's high wide, and the cracked pillar variant must match the intact one's colour and roughness at the swap frame (9.6833) so the change reads as damage, not a new object. Checked in the S04 backlit stills.
- **Check:** QA-VIS-02

### L03-0173 · K-01, B1, FX-LAUNCH
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\05 Animated props and transform ownership.md`
- **Gist:** Props need a state table with one transform owner per state, release from the held pose at that exact transform, and no deferred work after cancellation.
- **Verdict:** CONSTRAINT
- **Applies to:** the mace (held on `MaceGrip135F` → planted 1.43 → released 1.80 → anchored); BeastFX324 prop tracks (`keys`, `ballistic`, `appear`, `swap`); C2 §6, C7 §2.9; QA-ANI-05, QA-LIF-03
- **How:** The mace has one owner per state: the double's grip Motor6D until 1.80, then a frozen world CFrame taken at the release frame (no jump, no re-spawn at the root). Every moving prop is owned by a pure τ track in BeastFX324 and nothing else writes its CFrame. An interrupt cancels all pending prop work; the real character's mace is never touched.
- **Check:** QA-ANI-05, QA-LIF-03, QA-LIF-02

### L03-0174 · S04, S05, global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\06 Spatial non-mesh VFX as shot composition.md`
- **Gist:** Compose effects into the picture: protect face, acting hand and target, give near, middle and far depth distinct roles, use the smallest carrier, and recheck when cameras change.
- **Verdict:** APPLIED
- **Applies to:** S04 depth layers (near: +x rocks R01, R03, R05, R07, R09, R11 and grit; middle: the two fists and wake stacks; far: FX-SUN and the −x rocks against the sky); C4 §5.3, §6; QA-CAM-10, QA-VIS-02
- **How:** The splash is composed in three depths with different jobs, never one flat layer of debris; the protected regions are both faces, Battle Beast's drawn-back right arm and the fist gap. Effects are checked at the actual S04 arc lens (8.10–8.40) and at one side diagnostic view. The reduced tier keeps origin, direction and contact for every family.
- **Check:** QA-CAM-10, QA-VIS-02, QA-ACC-06

### L03-0175 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\07 Forge cue lifecycles and retiming boundaries.md`
- **Gist:** Forge's installed runtime had Finished but no Clear; plan cues as preparation, trigger, active, residue and cleanup, keep retiming attached to landmarks, and keep restart separate from seeking.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 row lifecycle; C4 §1.7 (no Forge runtime); late start (QA-NET-01); random-order sampling (QA-FPS-03)
- **How:** Each fx row has the five phases (bind at `new()`, trigger at its τ, active window, residue, teardown), attached to named events, not free waits. Seeking is honest: bodies, props and lights are pure functions of τ and reconstruct at any time, but already-born particles cannot, so a late start skips old bursts instead of replaying them. Forge exports nothing at runtime.
- **Check:** QA-NET-01, QA-FPS-03, QA-LIF-03

### L03-0176 · K-06, FX-BOOM, global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\08 Lighting readability and overdraw budgets.md`
- **Gist:** Light focal relationships, separate form light from energy light, budget the busiest overlap, cut decoration first, and keep a comfort-reduced version.
- **Verdict:** APPLIED
- **Applies to:** actor lights (Battle Beast warm key, foe sun rim) vs the FX light; busiest window 9.30–9.70 (boom stack, dome, ground ring, peels); C4 §3.3–3.4, §7, §3.8; QA-VFX-04, QA-PERF-01, QA-ACC-01
- **How:** Form light (the two actor PointLights, steady, never flickering) is separate from energy light (one FX light curve at 9.00/9.30/10.20). The budget is checked at the worst overlap, the boom with dome and ground ring, not the average frame (≤ 600 particles, ≤ 3 lights). Low and ReducedFlashes drop motes, extra rings and the FX light first, keeping every contact cue.
- **Check:** QA-VFX-04, QA-PERF-01, QA-ACC-01

### L03-0177 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\09 Directed visual acceptance and production prompts.md`
- **Gist:** Define each shot's purpose and end state before judging detail, review in stages (staging, animation, materials, VFX, cut, runtime), log exact defects, and answer the reviewer questions.
- **Verdict:** REFERENCE
- **Applies to:** C8 §7.2 per-shot sign-off; brief §9.9 stages; QA-VIS-01, QA-VIS-02
- **How:** C8's per-shot sign-off uses these questions (does the focal silhouette survive the effect peak, is the quiet moment intentional, does the next shot begin from a believable state). Its "preserve Loco190" line is outdated: the Movement pack 322 now governs locomotion (owner 2026-10-21), and 324 reuses its Run2 legs for the sprint.
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0178 · FX-CLASH, FX-BOOM, FX-SUN
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\10 Inspected visual references and study drills.md`
- **Gist:** Two inspected official Roblox images: an explosion sheet separating peak brightness from peak area, and a beam diagram showing that endpoint orientation shapes the curve.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM phase order (flare core 0.07–0.12 s, then rings, then the dust dome reaching its largest area about 1 s later); FX-SUN Beam fallback; C4 §1.6; QA-VIS-02, QA-VFX-06
- **How:** The boom's brightest moment and largest moment are deliberately apart: the warm core and flash peak on the hold frames at 9.30, while the dome and ground ring reach their greatest area near 10.3 at low value. If the FX-SUN Beam fallback is used, its attachments' axes are set explicitly so the sun quads do not bow.
- **Check:** QA-VFX-06, QA-VIS-02

### L03-0179 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\INDEX.md`
- **Gist:** Index of ten modeling and cinematic VFX studies with their evidence limits and the dated Forge "Finished without Clear" finding.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0169…0178; the Forge finding is applied at L03-0175.
- **Check:** —

## 90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19

### L03-0180 · —
- **Path:** `90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19\Scope and growth ledger.md`
- **Gist:** Vault growth accounting toward the owner's tripling request: measured baseline, literal targets and coverage gaps by area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — vault inventory accounting; no rule for this cut.
- **Check:** —

## 03 VFX\Non-mesh Production\Design Recipes

### L03-0181 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\02 A charge aura that preserves the fighter.md`
- **Gist:** Recipe for a Goku charge aura in non-mesh layers (perimeter, inward gathering, focus glow, ribbons, release, dissipation) that keeps face, hands and stance readable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — Battle Beast has no charge aura; his only "charge" is the bodily slow-motion draw-back (L03-0101).
- **Check:** —

### L03-0182 · S04, K-05, FX-CLASH
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\03 A directed beam with source travel and contact.md`
- **Gist:** Directed-beam recipe: a source collar, a travelling front and a contact corona that appears only on arrival, with no bending to stay connected.
- **Verdict:** REFERENCE
- **Applies to:** the approach (FX-DIVE, FX-SLOW wakes) vs the contact stack (FX-CLASH); C4 §4.6–4.8; QA-VFX-08
- **How:** No beam attack exists, but the arrival rule does: nothing glows at either fist during the approach or the S04 splash; the corona (CLASH_A core, ring, sheet) is born only when the fists actually meet at 9.00. The wakes are the "travel" layer and stop at τ 7.0875.
- **Check:** QA-VFX-08, QA-VFX-02

### L03-0183 · K-01, K-03, K-05, K-06, K-07, K-08, FX-LAND1, FX-SPRINT, FX-CRASH, FX-LAND2
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\06 Blade speed contact sparks and ground dust.md`
- **Gist:** Sword recipe: trace the real path, keep hit and miss visibly different, spark only at real contact, and raise dust only at ground events, world-relative.
- **Verdict:** APPLIED
- **Applies to:** `sparkDisc`/`sparkSand` (only at K-05, K-06); dust rows only at ground events (LAND1, SPRINT_i, LOAD, LAUNCH_BLAST, CRASH_A, LAND2, STEP_1–3, ROAR_*); C4 §4; QA-VFX-08, QA-ANI-18
- **How:** Sparks of sand-light appear only where fists meet fist or chest; dust rises only where a sole, palm, the mace head, the foe's back or the roar meets the sand, from world-space carriers at those contacts that stay put as the actor leaves. No effect plays on the airborne recoil or the rise; no limb trace is used (C4 §4.9).
- **Check:** QA-VFX-08, QA-ANI-18

## 03 VFX\Non-mesh Production\Engine and Lifecycle

### L03-0184 · FX-VAULT, FX-DIVE, FX-SLOW, FX-BOOM
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\01 Specify particle birth and carrier motion separately.md`
- **Gist:** Specify particle birth, initial motion and later following separately; an anchored carrier moved by CFrame passes no velocity, sphere shapes need a BasePart, and velocity-oriented streaks fail near rest.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 carriers (anchored invisible Parts moved by CFrame); body streams (`VAULT_AIR`, `RISE_AIR`, `DIVE_*`, `FALL_*`) with `align = "velocity"` from `C.Velocity`; `BOOM_DOME` sphere emitter on the carrier Part; C4 §1.4, §4.9; QA-VFX-08, QA-VFX-01
- **How:** Because carriers are anchored and moved by CFrame, no emitter relies on VelocityInheritance; streak directions come from the composer's analytic velocity. Body streams are rate-gated by speed (`rateFrom`, vMin 12–20) so velocity-aligned streaks never show near rest (the apex hold, the crest at 0.55). The dome's sphere emission parents to a BasePart, not an Attachment.
- **Check:** QA-VFX-08, QA-VFX-01

## 03 VFX\Non-mesh Production\Expansion 02\Design Recipes

### L03-0185 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\02 Shield contact and refraction-like cues.md`
- **Gist:** Recipe for a non-mesh shield with a clear boundary, local contact response and honest "refraction-like" labelling, for Green Lantern or Doctor Strange contexts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — no shield exists in 324; the foe's guard is a body pose, not an energy boundary.
- **Check:** —

## 03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle

### L03-0186 · K-01, K-07, K-08, K-09…K-12, FX-LAND1, FX-LAND2
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\02 Surface effects need contact frames and missing-hit policies.md`
- **Gist:** Surface effects need an action-specific witness, a stable contact frame with a tangent fallback, a moving-support policy and a named outcome when nothing is hit.
- **Verdict:** CONSTRAINT
- **Applies to:** witnesses `sole_L`, `sole_R`, `palm_R`, `maceHead` (fallback `palm_R`), foe back at X; Rim sole heights from a G1 raycast onto the copied crater meshes (C4 §4.10); C2/C3 contact rows; QA-ANI-07, QA-VFX-08
- **How:** Every ground effect uses the contacting part's witness, never a root-down cast. The Rim stance K-09…K-12 sits on the crater's outer slope, so its sole heights come from a G1 raycast against the copied crater meshes, not y 0. Each `dir` is a fixed A-space vector (no per-frame normal wobble); if the mace detach fails, LAND1_MACE falls back to `palm_R` and MACE_TRICKLE is skipped.
- **Check:** QA-ANI-07, QA-VFX-08

### L03-0187 · global, FX-LAND1
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\06 Synchronize R6 attachment effects across animation and preview clocks.md`
- **Gist:** Declare every clock and frame origin, give events an authority, calibrate R6 attachment offsets per pose, separate follow from detach, and separate pose inspection from continuous playback.
- **Verdict:** CONSTRAINT
- **Applies to:** real t / τ / particle-age clocks (brief §8.1); witness offsets on the doubles scaled by sB and s (fist tips, `maceHead`); BeastUltPreview324 modes (scrub vs run); C8 §2; QA-FPS-03, QA-VFX-08
- **How:** Witness offsets (fist tips for K-05/K-06, the mace head) are calibrated on the actual doubles in the vault, landing, splash and haymaker poses at each target scale. The harness labels its modes: scrubbing τ checks poses and props, a clean run from 0 checks particles, which cannot be reconstructed by seeking. Event authority: the server owns damage; composer contacts own effects.
- **Check:** QA-FPS-03, QA-VFX-08

### L03-0188 · K-05, K-06, global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\07 Design accessible impact and record quality evidence.md`
- **Gist:** Judge flashes on the composite image, design reduced-flash and reduced-motion variants alongside the main one, keep cues redundant without clutter, and label every evidence method.
- **Verdict:** APPLIED
- **Applies to:** the two warm flashes and the ReducedFlashes/HitFlash vignette pulse (72, 52, 30); CameraShake/ReducedMotion (no shake, no FOV punch); QA-VFX-07 hue rule; C4 §3.5, §3.8; QA-ACC-01…04, QA-VFX-02, QA-VFX-06
- **How:** The cut has only two flashes, 0.30 s apart, never full-screen white (frames ≥ 0.78 transparent, warm). The reduced variants are designed with it: ReducedFlashes replaces the frames with a warm vignette pulse and drops the FX light; reduced motion removes shake and FOV punch but keeps the S04 arc. Each hit still reads through shape and pose. The zebra check runs on the composite stills.
- **Check:** QA-ACC-01, QA-ACC-03, QA-VFX-02, QA-VFX-06

## 03 VFX\Non-mesh Production\Expansion 02\Visual Studies

### L03-0189 · FX-CRASH, FX-LAND1, FX-LAND2
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\04 Water explosion distinguishes surface movement from bright impact.md`
- **Gist:** Sampled showcase stills: water reads through a surface footprint, a rising splash and fading droplets, with a brief bright accent that must not dominate.
- **Verdict:** REFERENCE
- **Applies to:** the sand analogue in ground impacts: footprint (`ringGround`), rising front (`dustFront`/`dustColumn`), droplets (`grain`, `grit`), brief accent (FX light at the crash); C4 §4.2, §4.10; QA-VIS-02
- **How:** The same hierarchy organises the sand impacts: a low ring on the floor gives the footprint, the dust front rises out of it in the travel direction, grains fall and fade, and the only bright element (the 10.20 crash light) is short. Review with the light off: the crash must still read as sand, only less emphatic.
- **Check:** QA-VIS-02

## 03 VFX\Non-mesh Production\Lab

### L03-0190 · FX-SLOW, global
- **Path:** `03 VFX\Non-mesh Production\Lab\Logical timing does not guarantee identical rendering.md`
- **Gist:** Scheduled emission keeps birth counts across frame rates, yet a 250 ms gap still dumps a clump; late work, stale ownership and trail discontinuities each need a named policy.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 burst window LATE 0.25 τ-s; director instance ownership on deferred work; C4 §1.5; QA-VFX-03, QA-FPS-01, QA-LIF-04
- **How:** After a hitch, bursts more than 0.25 τ-s late are dropped, not dumped together; streams catch up only by rate. Every deferred callback checks that the director instance that scheduled it is still the live one, so a second run never inherits the first run's work. No Trail is used, so no discontinuity bridge can form.
- **Check:** QA-VFX-03, QA-FPS-01, QA-LIF-04

## 03 VFX\Non-mesh Production\Visual Studies

### L03-0191 · S06, S08b, S09, FX-BOOM, FX-ROAR
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\02 Abyss Blitz and the camera-background test.md`
- **Gist:** Sampled showcase stills: test effects on light, dark and busy grounds from elevated, low and overhead views; an overhead-only failure means collapsed height separation.
- **Verdict:** APPLIED
- **Applies to:** FX-BOOM (dome at height vs ground ring at y 0.05) from S06's high wide; FX-ROAR (ground sheet and rings vs `ROAR_SKY` above the head) from S08b low and S09; QA-VIS-02
- **How:** The layered effects are checked from the views that can collapse them: the S06 high lens looks down on the boom, so the dome shell and the ground ring must stay visibly separate in height and timing (ring 0.2333 τ-s after the blow); the roar's ground rings and its sky rings are checked from the low S08b lens and the wide S09 against both sand and sky.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17

### L03-0192 · global
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\Completion and validation.md`
- **Gist:** R6 research completion report; its cross-review fixed two rules: measure support relative to moving surfaces, and give spins dense samples or explicit spin data.
- **Verdict:** CONSTRAINT
- **Applies to:** plant probes (all 324 supports are on static sand or the static crater, measured in A); prop spins as explicit axis and °/τs (C4 §5.3); QA-ANI-05, QA-ANI-03
- **How:** Both corrected rules apply: supports are measured in the static arena frame A (none of Battle Beast's plants is on a moving surface), and every intended rotation is explicit data (rock spins 120–320°/τs about named axes, declared root spins in `spins`), never inferred from end orientations. Also confirms the newer non-mesh rule over the old geometry-only wording.
- **Check:** QA-ANI-05, QA-ANI-03

## 03 VFX\R6 Production\Direction and VFX

### L03-0193 · B3–B6, FX-SLOW, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\R6 Production\Direction and VFX\Animate the effect across the whole attack.md`
- **Gist:** Animate an effect through the attack's phases (gather, commit, transport, contact, residue) on a phase sheet shared with the animator, never peaking aftermath before contact.
- **Verdict:** APPLIED
- **Applies to:** shared phase sheet C2 ↔ C4: gather (dive and rise wakes, the slow window), commit (launch 6.20, haymaker 9.05), transport (rise, dive, knock-down), contact (K-05, K-06 stacks), residue (dome, ground ring, crater, settle); C4 §1.6; QA-VFX-08, QA-ANI-18
- **How:** The effect families follow the bodies' phases on one sheet, so the dome, ground ring and crater can never peak before the blows they result from. Because OneShot flipbooks span particle lifetime, any lifetime change to a dust row is checked for its internal timing (its bloom must not slide after the contact).
- **Check:** QA-VFX-08, QA-ANI-18

### L03-0194 · B4, S04
- **Path:** `03 VFX\R6 Production\Direction and VFX\Anime rhythm on a rigid R6 body.md`
- **Gist:** Name the anime property wanted, compare rhythms built from the same R6 poses at normal speed, drive from the leading mass, and author holds as states without noise.
- **Verdict:** APPLIED
- **Applies to:** B4's named property ("a loaded silhouette held before release": `BB_RISE_PUNCH` vs `TG_DIVE` in the splash); the hit-stop holds; C2 §5, §7 (noise ≤ 2°); QA-ANI-16, QA-VIS-01
- **How:** The property is named: the splash holds two loaded silhouettes before the release, and each body is driven from its leading mass (Battle Beast's rising chest, the foe's diving shoulder). During the slow window motion is authored (arm draw-back, mane), not noise; Phase C compares two or three rhythm options of the 8.50–9.30 release built from the same poses, at normal speed.
- **Check:** QA-ANI-16, QA-VIS-01

### L03-0195 · S05, FX-CLASH, FX-BOOM
- **Path:** `03 VFX\R6 Production\Direction and VFX\Camera tests for beams particles and trails.md`
- **Gist:** Review effects from attacker, target and observer views, edge-on, close and against bright and dark grounds, through turns, stops and repeats.
- **Verdict:** APPLIED
- **Applies to:** `CLASH_A` plane-oriented layers (`planeNormal` = A ±z) seen from the S05 +x lens; `ringAcross` at BOOM_A; C4 §4.8–4.9; QA-VIS-02
- **How:** S05 looks along A −x, so layers lying in the plane between the fists are seen edge-on: the crescents and sparks read as the intended thin vertical sheet, but a ring in that plane would collapse to a line. Proposal for C4: keep `ringBright` at CLASH_A camera-facing (or tilt its plane ≥ 30° toward the lens) and confirm in the 9.00 and 9.0167 S05 stills; same check for `ringAcross` at 9.30.
- **Check:** QA-VIS-02

### L03-0196 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Claude authoring and critique prompt pack.md`
- **Gist:** Six working prompts: retrieve evidence that changes the work, author on the real R6 rig, diagnose twitches falsifiably, coordinate non-mesh layers, critique the saved output, enforce project boundaries.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C working method; C6 receipts; C8 §7, §10; brief §1.2 rules
- **How:** Phase C runs these as gates: purposeful references with receipts, poses on the actual double's rig (no invented joints), a falsifiable diagnosis for any pop, a per-layer spec for every effect, critique of the saved Edit/Play output (never the intention), and the boundaries (no live-target freeze, no uploads, no publish, non-mesh rule).
- **Check:** QA-VIS-01, QA-CON-05

### L03-0197 · K-05, K-06
- **Path:** `03 VFX\R6 Production\Direction and VFX\Diagnose twitching before adding hit stops.md`
- **Gist:** Tell snaps from twitches, isolate the moving layer step by step, and give hit stops an explicit contract; reactions never precede contact.
- **Verdict:** CONSTRAINT
- **Applies to:** holds at 9.00 (3 frames) and 9.30 (4 frames) as an explicit contract (C4 §1.5 rule 3); the foe's reactions; only the doubles freeze; QA-ANI-18, QA-ANI-19
- **How:** The hold contract is written out: bodies and props freeze in τ, stacks hold their birth frame at TimeScale 0.05, flash and shake continue on real t. The foe's guard opening starts at or after 9.00 and the launch at or after 9.3667, never before. Only the cutscene doubles freeze; the real target's control is the server's business and is not touched by the visual hold.
- **Check:** QA-ANI-18, QA-ANI-19

### L03-0198 · —
- **Path:** `03 VFX\R6 Production\Direction and VFX\INDEX.md`
- **Gist:** Index of eight R6 direction and non-mesh studies with word counts and evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0193…0197, 0199…0201.
- **Check:** —

### L03-0199 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Non-mesh 3D effects are spatial assemblies.md`
- **Gist:** Non-mesh means no imported effect mesh, not true volume: give each 2D layer a spatial job, decide what follows and what stays, and note where the illusion fails.
- **Verdict:** APPLIED
- **Applies to:** C4 layer tables (carrier, space, orientation, texture, trigger, lifetime, value role, tier); the A / contact / body / sky spaces; C4 §1.1, §1.4; QA-VFX-01
- **How:** Each layer in C4 carries the full spec this note asks for, and the follow/stay choice is explicit: body streams follow their witness, emitted particles stay in world space, hit stacks capture their contact point once, FX-SUN rides the camera at 300 studs. Known weak angles are listed (edge-on rings from S05, see L03-0195).
- **Check:** QA-VFX-01, QA-VIS-02

### L03-0200 · B1, B3, B7, B8
- **Path:** `03 VFX\R6 Production\Direction and VFX\Pose-to-pose support and silhouette.md`
- **Gist:** Build support before decoration: ledger support states, use the rigid leg's real bottom as the contact, compare plants in the support's frame, and sample breakdowns between keys.
- **Verdict:** APPLIED
- **Applies to:** C2 support ledger and pose library; sole-bottom witnesses; breakdown sampling between `BB_LOAD` → launch, `BB_RISE_PUNCH` → `BB_HAYMAKER`, landing → rise; QA-ANI-05, QA-ANI-07, QA-ANI-12
- **How:** Support is built first for every phrase (which leg or palm takes the body, and when it transfers), using the flat bottom of the rigid leg as the contact at sand height (or the raycast crater height at the Rim). The breakdown between each key pair is sampled at 60 Hz for limb-through-torso passes, not only the keys.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-12

### L03-0201 · K-05, K-06, B5, S05
- **Path:** `03 VFX\R6 Production\Direction and VFX\R6 combo contact and recovery staging.md`
- **Gist:** Stage a combo as changing relationships: a two-actor contact ledger, gaps checked from the real camera, reactions after contact, one dominant beat, each recovery enabling the next action.
- **Verdict:** APPLIED
- **Applies to:** K-05/K-06 two-actor ledger (C3 §3.3, §4); S05 lens gap check; one dominant beat (K-06); C2 §4.5; QA-ANI-10, QA-ANI-18, QA-CAM-05
- **How:** The exchange is two changing relationships, not two identical swings: K-05 is a fist-on-fist stalemate, K-06 the decisive blow. Both contacts are verified from the S05 lens and a second diagnostic view (≤ 0.2 at all five scales, no air punch, no deep penetration), the foe's reactions start at or after contact, and K-06 alone gets the dominant stack, flash and hold.
- **Check:** QA-ANI-10, QA-ANI-18, QA-CAM-05

### L03-0202 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\INDEX.md`
- **Gist:** Home index of the R6 animation and non-mesh VFX research, with a retrieval table by failure type and evidence boundaries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — routing only; the routed notes are entered at L03-0192…0217.
- **Check:** —

## 02 R6 Animation\R6 Production\Mechanics

### L03-0203 · B3, B5, B8, C2
- **Path:** `02 R6 Animation\R6 Production\Mechanics\01 Classic R6 is a rigid silhouette system.md`
- **Gist:** Classic R6 is six rigid pieces: write a representation contract, translate articulated references into whole-limb silhouettes, and redesign rather than stretch when a pose is impossible.
- **Verdict:** APPLIED
- **Applies to:** C2 §1.1 measured rig and §1.2 sign table; Battle Beast's scaled double (sB nominal 1.5); poses `BB_LOAD`, `BB_RISE_PUNCH`, `BB_HAYMAKER`, `BB_ROAR`; QA-ANI-09, QA-ANI-13
- **How:** The comic's bent elbows and knees are translated, not copied: the splash pose reads through the rising chest, the left arm forward and the right arm drawn far back; the load is the owner's tucked-thigh crouch; the roar is chest up, head back, arms back and down. Ready, loaded, committed, contact and recovery silhouettes are checked at gameplay size before secondary motion, and no limb is stretched or translated to hit a pose.
- **Check:** QA-ANI-09, QA-ANI-13

### L03-0204 · K-01…K-12
- **Path:** `02 R6 Animation\R6 Production\Mechanics\02 Plan support before moving the root.md`
- **Gist:** Define each contact's promise, ledger support before moving the root, and measure several sole points in the support's own frame against tolerances set beforehand.
- **Verdict:** APPLIED
- **Applies to:** sole-corner witnesses (front-inner, rear-inner, outer) on both legs; the static frame A; K-01 three-point (short double/triple support); QA324 `plants`; QA-ANI-05, QA-ANI-07
- **How:** Plants are measured at two or three corners of each rigid leg's bottom face, never the part centre, in arena space A (static ground). Each contact states its promise (flat plant, declared skid ≤ 0.6 at K-01 and ≤ 0.4 at K-08, airborne), tolerances are fixed in C8 before the build, and multi-point supports stay short because rigid legs cannot hold while the torso travels far.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0205 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\03 Diagnose twitching by separating animation owners.md`
- **Gist:** Twitches often come from competing writers: inventory every root and joint writer, isolate stage by stage, compose offsets once from a fresh base, and never apply travel twice.
- **Verdict:** CONSTRAINT
- **Applies to:** the writer table: BeastChoreography324 (joints and roots of both doubles), BeastDirector324 (camera), BeastFX324 (props); `CinematicActors104` doubles with no Animator tracks; the composer's `noise` layer; QA-ANI-16, QA-CON-05
- **How:** Each transform has one writer: the composer for both doubles' Motor6Ds and roots, the director for the camera, FX for props; QA-CON-05 rejects any Animation/AnimationTrack use. The 2° noise layer is composed from the freshly evaluated base pose each frame, never accumulated, and the root's travel is applied only once (no extra stage offset).
- **Check:** QA-ANI-16, QA-CON-05

### L03-0206 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\04 Preserve rotation and contact across Blender export.md`
- **Gist:** Equivalent poses can carry different Euler values, so conversions can swing joints the long way; probe between keys, preserve intended spins, and compare at matched times.
- **Verdict:** CONSTRAINT
- **Applies to:** pose convention (brief §9.5: torso-space degrees, converted once); composer interpolation (quaternion); declared `spins`; QA-ANI-01, QA-ANI-03
- **How:** No Blender export is used, but the same failure can happen in the composer when degree-authored poses are converted: interpolation stays quaternion-shortest unless a spin is declared in `spins`, and the `stepsTau` probe samples between keys (60 Hz and targeted times), so a long-way swing between `BB_RISE_PUNCH` and `BB_HAYMAKER` shows as a > 30°/frame step.
- **Check:** QA-ANI-01, QA-ANI-03

### L03-0207 · B3, B7, B8, K-09…K-11
- **Path:** `02 R6 Animation\R6 Production\Mechanics\05 Fighting steps pivots and stops need contact intent.md`
- **Gist:** Every step needs a purpose; pivots name their contact region, stops catch the body, airborne actions declare launch, path and landing, and combos chain from the stance the last move left.
- **Verdict:** APPLIED
- **Applies to:** sprint (close distance) and brake into load (stop that catches the body, 5.85); launch L → K and recoil K → L2 (airborne contracts); the three rim steps K-09…K-11 (close on the crater); C2 §4.3, §4.6–4.7; QA-ANI-05
- **How:** Each lower-body action has its verb: the sprint closes distance, the last plants brake and catch the body into the load, the launch and the recoil each declare direction, path and landing, and the three planted steps close on the crater rim so the roar starts from their final stance. No neutral reset between phrases.
- **Check:** QA-ANI-05, QA-ANI-14

### L03-0208 · global, FX-SLOW
- **Path:** `02 R6 Animation\R6 Production\Mechanics\06 Use time-based rhythm without smoothing away impact.md`
- **Gist:** Separate authoring, runtime and display clocks, state seconds with frames, drive procedural motion from elapsed time, and check entries, exits and loop seams.
- **Verdict:** APPLIED
- **Applies to:** composer as a pure function of τ; C1 camera lag time-sampled (frame-rate independent, `1 − exp(−λ·dt)` form); cutscene entry (black 0.00–0.30) and exit (restore under black 17.80); QA-FPS-01, QA-FPS-03
- **How:** All motion is evaluated from τ (or real t for the camera), never advanced per frame, so 30, 60 and 144 Hz give the same poses; where the camera uses lag it is the time-based exponential form. Entry and exit seams are hidden under black by design, and the hit-stop holds are presentation-only (server damage at 9.30 is unaffected).
- **Check:** QA-FPS-01, QA-FPS-03

### L03-0209 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\07 A falsifiable R6 animation repair benchmark.md`
- **Gist:** Replace quality adjectives with seven independent evidence gates (rig, support, continuity, ownership, timing, transfer, behaviour preservation) and a defect loop that changes one cause at a time.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §3 grouping and §10 report; the seven gates mapped to QA ids (rig: QA-ANI-09/13; support: QA-ANI-05/07; continuity: QA-ANI-01/16; ownership: QA-CON-05; timing: QA-FPS-01/02; transfer: Edit vs Play; preservation: QA-LIF-07, QA-CON-04)
- **How:** The final report lists each gate as passed, failed or not run, never averaged; a hard failure in one gate (for example a K-06 miss at scale 2.0) stays open whatever the others show. Defects are logged as interval and symptom, and each repair changes one causal layer.
- **Check:** QA-CON-04, QA-LIF-07, QA-ANI-05

### L03-0210 · —
- **Path:** `02 R6 Animation\R6 Production\Mechanics\INDEX.md`
- **Gist:** Index of the seven-note R6 mechanics curriculum with a reading route by failure type.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0203…0209.
- **Check:** —

## 02 R6 Animation\R6 Production\Prompts

### L03-0211 · global, C2, C4
- **Path:** `02 R6 Animation\R6 Production\Prompts\Claude R6 animation production directive.md`
- **Gist:** The vault's six-stage R6 directive: diagnose, learn from chosen footage, author support on the real rig, time in seconds, fit non-mesh effects to the motion, review the dressed hero with evidence.
- **Verdict:** APPLIED
- **Applies to:** C2 (support and poses on the actual double), C4 (effects phased with the body; props remain meshes), C8 (review of the dressed doubles, not a proxy); QA-ANI-12, QA-VIS-01
- **How:** Beyond L03-0163, two stage rules bind 324: review is on the dressed doubles (Battle Beast's mane, Wardrobe134B and the mace; the target's own costume) because they change silhouette and clearance, and the physical objects (mace, slabs, rocks, pillar, craters) stay meshes while every energy, dust and pressure layer is non-mesh.
- **Check:** QA-ANI-12, QA-VFX-01, QA-VIS-01

### L03-0212 · global
- **Path:** `02 R6 Animation\R6 Production\Prompts\Reference receipt and rejection checklist.md`
- **Gist:** A reference receipt records source, excerpt, review mode, observation, adaptation and limitation; the checklist rejects shortcuts and grades work as authored, visually reviewed or integrated.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts (M1 description; M2–M6 sampled frames); every chapter's "Reference receipts"; C8 §10 completion levels
- **How:** Every 324 receipt carries the eight fields, and the final report states the completion level honestly: after Phase C Edit work the cut is an "authored, visually reviewed candidate"; it becomes "integrated" only after the owner's Play sessions (C8 §8). Shortcuts on the rejection list (score claims, frame counts as smoothness, "used the vault") are not accepted as evidence.
- **Check:** QA-VIS-04

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References

### L03-0213 · K-06, FX-BOOM
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\01 Compact sword arc and clean recovery.md`
- **Gist:** Sampled block-rig sword stills: a thin streak appears only during each sweep and has cleared by the recovery, keeping the guard clean.
- **Verdict:** REFERENCE
- **Applies to:** the carry layers of the hits (`crescent`, `sparkSand`, 0.14–0.26 s); Battle Beast's recovery after K-06; C4 §1.6; QA-VIS-02
- **How:** The transferable point is presence-then-absence: the boom's crescents and sparks exist only through the carry phase and have cleared before his recoil silhouette needs to read (by about 9.65), so the recovery is clean. No streak is attached to the fist itself (C4 §4.9).
- **Check:** QA-VIS-02

### L03-0214 · K-05, K-06
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\02 Changing sword planes without constant glow.md`
- **Gist:** Sampled block-rig sword stills: two attack planes read apart through arm direction, torso yaw and root level, with the glow cleared in between.
- **Verdict:** REFERENCE
- **Applies to:** K-05 (left fist straight along the axis) vs K-06 (right haymaker rising 12.7° off the chest normal, with torso turn); C2 §4.5; QA-VIS-01
- **How:** The two blows must read as different planes with effects off: the jab travels along the action axis with a square torso, the haymaker swings through with torso yaw and a higher shoulder line. Nothing glows between them (9.10–9.28), which keeps the change of plane visible.
- **Check:** QA-VIS-01

### L03-0215 · K-01, K-08, B1, B7
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\03 Block rig landing and recovery silhouette.md`
- **Gist:** Sampled block-rig stills: a landing reads as airborne silhouette, first contact, compression and deliberate recovery; plan support first, label skids, and never trust the shadow as contact proof.
- **Verdict:** APPLIED
- **Applies to:** `BB_FERAL_LAND` at L1 (1.43) and L2 (10.70); declared skids; FX-LAND1/FX-LAND2 fronts below the knee; C2 §4.1, §4.6; QA-ANI-06, QA-ANI-07, QA-VIS-01
- **How:** Both landings follow the four reads (airborne shape, first contact, compression with tucked thighs, purposeful rise toward the next action), support is planned before the arc so the arc ends on a feasible stance, skids are declared with distance and direction, and contact is judged at the sole witnesses with the dust off, not from shadows.
- **Check:** QA-ANI-06, QA-ANI-07, QA-VIS-01

### L03-0216 · B5, S05
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\04 Sparring exchange and readable anime accents.md`
- **Gist:** Sampled Roblox spar stills: open staging lets actors read alone; define the initiator, reaching limb and target path, and save accents for changes of state.
- **Verdict:** REFERENCE
- **Applies to:** S05 staging (two bodies against the sky with the clear floor below, K above the column tops); accents only at 9.00 and 9.30; C1 S05, C3 §4; QA-VIS-01
- **How:** K was placed above the column tops over the clear floor for this reason: the two actors read alone against sky. The exchange's contract is stated: both reach (left fist meets right), the foe's guard opens, Battle Beast initiates K-06, the foe's path is along d₆. Accents appear only on the two state changes, never as constant intensity.
- **Check:** QA-VIS-01

### L03-0217 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\INDEX.md`
- **Gist:** Index of four sampled block-rig showcase studies (128 requested timestamps, sampled stills only).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0213…0216.
- **Check:** —

## Verdict counts

Entries: **217** (L03-0001…L03-0217), one per path of `ledger_batches/batch_03.txt`, in batch order; path order and id sequence verified against the batch file at 50, 100, 150, 200 and 217.

| Verdict | Count |
|---|---:|
| APPLIED | 71 |
| CONSTRAINT | 35 |
| REFERENCE | 52 |
| SUPERSEDED | 1 |
| NOT-APPLICABLE | 58 |
| **Total** | **217** |

NOT-APPLICABLE by reason: NA-RECORD 29 · NA-OTHER-HERO 12 · NA-BLENDER 9 · NA-DUPLICATE 4 · NA-API 3 · NA-GAMEPLAY 1. SUPERSEDED: L03-0074 (afterimage poses; owner "no avatar copies" and C4 §4.9).

Highest-value applications for 324 (for the application matrix):

1. **FX-LAUNCH hanging debris** — L03-0089 (velocity families), L03-0008 (deterministic tracks), L03-0017/L03-0026 (visible source and setup): four slabs, twelve torn rocks and the fine grit cloud born at L at 6.20 are what hangs in the S04 splash.
2. **FX-BOOM as one travelling front** — L03-0112, L03-0075, L03-0087: shock front at 120 studs/τs, ground ring at τ 7.5708, pillar crack at 7.6542, column peels in distance order; dome = firm rim + soft shell + ground contact.
3. **FX-SLOW clock contract** — L03-0039, L03-0041, L03-0053, L03-0190: TimeScale = rate (0.05 in holds), stream rates per τ-second × TimeScale, LATE 0.25 τ-s, no replayed bursts for late joiners.
4. **K-05 → K-06 as resistance then changed strategy** — L03-0165, L03-0201, L03-0137, L03-0133: fist-on-fist stalemate, then the haymaker through the opened guard at full speed; reactions only after contact.
5. **Contact-true dust and sparks** — L03-0183, L03-0186, L03-0122, L03-0135: sparks only at K-05/K-06, dust only at real ground contacts from the touching part's witness, ground layers kept below the soles' read, Rim heights from a G1 raycast.

## Open questions for the lead

1. **Edge-on clash ring (L03-0195).** `CLASH_A` orients its layers by `planeNormal` = the action axis, which the S05 +x lens sees edge-on; a ring in that plane would collapse to a line. *Default:* keep crescents and sparks plane-oriented (the intended thin sheet), make `ringBright` at CLASH_A camera-facing (or tilt its plane ≥ 30° toward the lens), and confirm on the 9.00 / 9.0167 stills; same check for `ringAcross` at 9.30. Proposal for C4.
2. **Hit-stop visibility at 30 Hz (L03-0057, L03-0051).** The 3-frame (0.050 s) and 4-frame (0.0667 s) holds can show as one or two frames on a 30 Hz client. *Default:* accept (holds are locked, brief §8.2); QA-FPS-01 reports the worst case across phase offsets, and the flash latch guarantees at least one drawn flash frame per hit.
3. **The one flipbook id (L03-0006, L03-0048, L03-0054).** `VFX_smoke_flip4x4` has not been cell-inspected for late bright cells or blank lead-in. *Default:* Phase C inspects first/peak/last cells against sky and sand; if it fails, swap the four dust layers to `VFX_smoke_puff` (already in the bank) with blending off.
4. **Dark ring one frame after the hold (L03-0027).** `CLASH_B`/`BOOM_B` open one frame after release. *Default:* keep; stills at 9.0667 and 9.3833 must read as the same hit opening, and nothing new may appear in 9.10–9.28.
5. **Forge version record (L03-0009, L03-0050).** Previewing PRESETS in Forge needs the installed plugin version logged. *Default:* log the visible version and the local package hash in 06 Build log; if Forge cannot be operated, type C4's values directly (Forge stays authoring-only, nothing ships).
6. **Stale locomotion wording in vault notes (L03-0177).** Several directed-production notes still say "preserve Loco190". *Default:* the Movement pack 322 (owner 2026-10-21) governs; this ledger does not edit vault notes, so flag it for the vault-maintenance pass.
7. **Caped targets at K-06 (L03-0020, L03-0024).** A kept cape could cover the chest receiver on the hold frames at some scales. *Default:* nudge the S05 lens (C1) or the cape's settle, never remove the costume; record per-scale stills in the scale matrix.
