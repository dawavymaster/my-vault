---
title: "Darth Vader Ultimate 324 — Ledger 03 (VFX, AI authoring, R6 curriculum, directed production, non-mesh production)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324, vfx, r6, non-mesh-vfx]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 03 — VFX, AI authoring, R6 curriculum, directed production, non-mesh production (batch B03)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [C4 VFX, lighting and the aura](../chapters/C4%20VFX,%20lighting%20and%20the%20aura.md) · [batch list](../ledger_batches/batch_03.txt) · precedents [Battle Beast 324 ledger 03](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_03.md), [Spider-Man 323 ledger 03](../../Spider-Man%20Ultimate%20323/ledgers/ledger_03.md)

**Batch:** B03, `ledger_batches/batch_03.txt`, 217 paths, entries L03-0001…L03-0217 in batch order, grouped under `##` folder headings.

**Counts per verdict:** APPLIED 78 · CONSTRAINT 36 · REFERENCE 42 · SUPERSEDED 3 · NOT-APPLICABLE 58 (total 217; breakdown in "Verdict counts" at the end).

**Method.** Offline only (no Studio, no web). Every note given an APPLIED or CONSTRAINT verdict, and every note touching darkness, light, blades, projectiles, Force gestures, slow motion, corridors or two-actor contact, was opened and read for this cut; index and session-record notes were checked by title and summary. Gists reuse the Battle Beast 324 and Spider-Man 323 ledgers where accurate; verdict, "Applies to", "How" and "Check" are written fresh for THE HALLWAY: the blade built from three Beams plus a PointLight (C4 §2), the aura (FX-AURA-HAZE/RIM/FLICKER, GRADE-PRESSURE), the strobes E1–E8, the bolt Beams (C3 §4 table B01–B20), the deflection sparks D1–D5, the Force pin/push/catch/hold/throw as low-alpha ripples plus ColorCorrection/Blur pulses (C4 §6.5–6.9, §7.2), no `Trail` instances (SaberTrailPolicy133), no gore (QA-VFX-07), and the R6 curriculum applied to the walk, the deflections and the stroke (C2 §5). Values quoted are the chapters' as written on 2026-10-24; reconciliation (04) may change them. No entry claims media viewing: where a note reports sampled frames, the entry relies on the note's written observations only. "Proposal for Cn" marks a change no chapter has made.

## 13 Tools and Plugins\Cinematic Atlas\Authoring tools

### L03-0001 · FX-PUSH, FX-CATCH, FX-DEFLECT
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\A practical Forge curve authoring workflow.md`
- **Gist:** Use Forge to answer one small timing question, such as an impact ring's expansion curve, comparing saved revisions under a fixed camera before adding layers.
- **Verdict:** APPLIED
- **Applies to:** FX-PUSH (`forceWave`, `forceWaveEdge`); FX-CATCH (`forceDark` 9-stud ring); FX-DEFLECT (`deflectFlare`); C4 §1.6; VaderFX324 PRESETS; QA-VIS-02
- **How:** Forge stays an authoring bench (brief §1.2-10). Phase C previews one PRESET at a time in Edit mode from the shot lens that uses it (S07 for the push wave, S08 for the catch ring, S05 for the D4/D5 flare) in the dark hall, compares three size-over-life curves with lifetime fixed, and asks one question: does the ring stay ≥ 0.86 transparent and clear the palm by its first visible frame? The chosen native values are typed into PRESETS.
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0002 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI Blender scripts as reproducible authoring jobs.md`
- **Gist:** AI-written Blender scripts should be reproducible jobs with recorded version, inputs and outputs; a zero exit code never proves a correct look.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — the hall is built from Parts by the copied v120 builder and no Blender job is expected (brief §1.2-10); "execution is not visual success" is carried by L03-0004.
- **Check:** —

### L03-0003 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI texture tools for surface detail and effect masks.md`
- **Gist:** AI material and mask tools give concepts; a usable effect mask needs directional shapes and negative space rebuilt under real alpha and moderation limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no texture is generated or uploaded (brief §1.2-3); C4 §1.3 uses 13 existing keys from `VFXTextures181`/`165` only.
- **Check:** —

### L03-0004 · S02, S08, S11, global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\An AI review loop that produces falsifiable art decisions.md`
- **Gist:** Ask a reviewer a testable question about one named intention at a fixed camera and phase; findings split observation, requirement, hypothesis and a discriminating test.
- **Verdict:** APPLIED
- **Applies to:** S02 ignition frame; S08 clash frame; S11 K-05; C8 §8.4 defect log; QA-VIS-01, QA-CAM-10, QA-CAM-11
- **How:** Every QA-VIS finding is logged as observation → requirement threatened (e.g. "at 14.05 the palm is unoccluded and the opponent's torso sits upper-right with effects on") → hypothesis (the 9-stud catch ring crossing the palm) → a one-variable retest from the same shot camera, labelled still/sampled/continuous. "Make it more chilling" is never a review question; "is the blade the brightest region at 4.30–4.50" is.
- **Check:** QA-VIS-01, QA-CAM-10, QA-CAM-11

### L03-0005 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Forge runtime contracts and the scale overload discrepancy.md`
- **Gist:** Forge's emit-with-scale overload drops its scale in source; a cancelled cinematic should end only its own effects, and restore must not wait on effect callbacks.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 (teardown), VaderDirector324 (restore); C4 §1.6; C7 §4–5; QA-LIF-02, QA-LIF-03, QA-VFX-05
- **How:** No Forge module ships and no `EmitModule` call is made (C4 §1.6), so the scale bug cannot reach us. The transferable rule binds: VaderFX324 destroys only its own carriers, Beams, lights, scorch and dent props; the restore under black at 24.60 (and on every interrupt: 2.0, 4.31, 13.2, 14.07, 19.31, 23.0) never waits for an effect to report finished, and never clears Battle Beast 324's or the map's effects.
- **Check:** QA-LIF-03, QA-VFX-05

### L03-0006 · FX-PUSH, FX-CATCH, FX-THROW
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\From rendered frames to a verified flipbook contract.md`
- **Gist:** A rendered sequence becomes a usable flipbook only after framing, alpha, cell layout and phase checks at gameplay size over dark, bright and mid backgrounds.
- **Verdict:** APPLIED
- **Applies to:** `dustFront` (`VFX_smoke_flip4x4`, Grid4x4, OneShot) in PUSH_FLOOR_1…4, CATCH_FLOOR, LAND; C4 §1.3; QA-VIS-02
- **How:** The only flipbook in the cut is an existing id, so the contract is an inspection, not an export: at G1 the first, peak and last cells are viewed over the three backgrounds this hall actually has (black floor, strobe-lit haze, the cold door-spill pool at z ≥ 31), at the S07/S08/S09 sizes. A blank lead-in or a late bright cell is a reject; fallback `VFX_smoke_puff` (open question 7).
- **Check:** QA-VIS-02

### L03-0007 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\INDEX.md`
- **Gist:** Index of eight authoring-tool studies with word counts, a reading order and evidence limits on Forge, Blender versions and Adobe tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0001…0009; content carried there.
- **Check:** —

### L03-0008 · FX-DEFLECT, FX-STROKE
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Procedural simulation is an authoring source not a Roblox export.md`
- **Gist:** Choose the runtime representation before simulating; seeds may vary secondary detail, but contact point, direction and release frame stay fixed.
- **Verdict:** REFERENCE
- **Applies to:** FX-DEFLECT `sparks` (cone 30° on C3's `outDir`); FX-STROKE `sparks` 34 on d₅; C4 §6.3, §6.10
- **How:** Nothing is simulated (particles and Beams only), but the principle frames the spark rows: per-run variation may change individual streak angles inside the cone, never the cone axis, the contact point `C.ContactPoint("Dn")`/K-05 or the frame. Look at the D3 and K-05 stills: the fan must point along the outgoing bolt and down-forward away from both faces in every run.
- **Check:** QA-VIS-02

### L03-0009 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\VFXForge identity and capability evidence matrix.md`
- **Gist:** Identifies zilibobi's VFX Forge, records the local plugin file and hash, and separates advertised features from verified runtime support.
- **Verdict:** REFERENCE
- **Applies to:** C4 §1.6; 06 Build log; open question 9
- **How:** Before any PRESET preview, Phase C logs the visible Forge version and the local package hash beside the note's `forge-v2.4.0-rc1.rbxm` record; capabilities not verified there (curve presets, mesh decals) are not relied on. If Forge cannot be operated, C4's values are typed directly.
- **Check:** —

## 04 Characters and Pop Culture\Cinematic Atlas\Character candidates

### L03-0010 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Bayonetta.md`
- **Gist:** Candidate dossier: body, weapon and large summon read as one performance, quieter transitions between the biggest silhouettes, and no Witch-Time slowdown of opponents.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — summons and Witch Time have no counterpart; our only slow motion is the locked 12.85–13.90 window.
- **Check:** —

### L03-0011 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Dante.md`
- **Gist:** Candidate dossier: chain a small arsenal so each ending prepares the next action, avoid dead-time taunts, and finish on a full-speed strike.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — Vader has one weapon and never changes hands (C2 §4.3); the full-speed finish is carried by L03-0133.
- **Check:** —

### L03-0012 · B5, S08, FX-CATCH, FX-PIN
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Doctor Fate.md`
- **Gist:** Candidate dossier: authority through a few ordered planes moved by small gestures; a ring directly behind the head merges with it, and bright overlaps stay brief.
- **Verdict:** APPLIED
- **Applies to:** FX-PIN `PIN_PALM`; FX-CATCH `CATCH_PALM`, `CATCH_RING`; S06, S08; C4 §6.5, §6.7; QA-CAM-10, QA-VIS-02
- **How:** Vader's authority is the same grammar: a stable helmet and one small palm gesture moving a large mass. The note's warning binds the Force rings: from the S08 lens the palm sits at screen (0.472, 0.360) and the helmet at (0.300, 0.251), so the 9-stud `CATCH_RING` opening at 14.1167 will pass behind the helmet contour. It is dark (≥ 0.86), but it must not read as a halo on the mask. Proposal for C8: a QA-VIS still at 14.1167 judging the helmet silhouette with the ring on.
- **Check:** QA-VIS-02, QA-CAM-10

### L03-0013 · S02, S12
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Gambit.md`
- **Gist:** Candidate dossier: tiny thrown props read through hand pose, brief charge accents and clean trajectories; every prop needs a known launch hand and end state.
- **Verdict:** REFERENCE
- **Applies to:** the hilt in S02 (`V_IGNITE_PRE` → `V_IGNITE`, the thumb press) and S12 (`V_DEACT_PRESS` 22.72); C2 §5.2, §5.8
- **How:** The hilt is a small prop that must read from 22 studs: the 10-frame fist lift and 4-frame set before 4.30 and the thumb press before 22.80 are the "hand pose carries intent" cue. The blade is never thrown (C2 §4.3), so the launch half of the note does not transfer.
- **Check:** QA-CAM-11

### L03-0014 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\INDEX.md`
- **Gist:** Index of sixteen candidate dossiers with their production questions, the G-only control rule and later sampled-motion coverage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0010…0026.
- **Check:** —

### L03-0015 · B3, B6, K-07
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Juggernaut.md`
- **Gist:** Candidate dossier: heavy momentum as plant, lean, drive, brake and reset; strides accelerate with the lean, braking shows feet and torso, dust follows the force path.
- **Verdict:** APPLIED
- **Applies to:** Vader's walks (C2 §5.3, §5.6), the closing step at VA (10.05), the gather 18.85 and stamp 19.30; `STEP_nn` pushes; K-07; QA-ANI-05
- **How:** His walk is committed momentum: weight shift onto the right foot at 6.10, `in2` acceleration from rest at 6.70, a steady 2.8 studs/s with a 0.05 footfall dip, a visible brake into the closing step (root stops at VA 11.90 by 10.05), and the 1.9 → 4 studs/s surge of the stamp. "Dust follows the force path" is why the `STEP_nn` mist ring fires from the planting sole only; the aura is a state, not dust, and stays separate.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0016 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Larfleeze.md`
- **Gist:** Candidate dossier: possession made visible through a few distinct orange construct creatures, battery-guarding body language and a greedy finale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — constructs and possession acting; nothing transfers to the corridor.
- **Check:** —

### L03-0017 · B4, S06, FX-PIN
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Magneto.md`
- **Gist:** Rework dossier: metal assembled from visible sources by a small composed gesture; material needs source, weight and route; flags an old clamp move breaking G-only.
- **Verdict:** APPLIED
- **Applies to:** the pin (C2 §5.4 `V_PIN_START` → `V_PIN` → `V_PIN_CLOSE`); T3's lift (C3); FX-PIN `PIN_LIFT`, `PIN_CEIL`; S06; QA-ANI-18
- **How:** The note's isolate–lift–release grammar is the pin: the hand stops at 10.40, closes 7° at 10.4333, and T3 leaves the floor at ≥ 10.4667 (two frames later), reaching the ceiling at 10.55 while Vader's torso stays composed. "Show where material originates" becomes the `PIN_CEIL` dust and grit born at the K-03 ceiling point, not in open air. The G-only flag does not apply: this is cutscene presentation (brief §1.2-12).
- **Check:** QA-ANI-18, QA-VIS-02

### L03-0018 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Mysterio.md`
- **Gist:** Candidate dossier: an illusion fighter may misdirect the eye but must keep hits, health and controls truthful; one fixed foreground object anchors each reveal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — illusion staging; our reveal is literal light (L03-0127).
- **Check:** —

### L03-0019 · S08, S09
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Nightcrawler.md`
- **Gist:** Candidate dossier: author the whole leap, then hide part of it, so arrival continues the takeoff's line; keep one stable landmark across each discontinuity.
- **Verdict:** REFERENCE
- **Applies to:** the leap (C3 §2.3, ballistic from (0.4, 0, 33.5) at 12.75 to KC); the S07 → S08 cut at 12.60 and S08 → S09 at 14.10; C1 §2.4
- **How:** The opponent's leap is authored whole in τ and the cuts hide parts of it; at each cut the ballistic line must continue and one landmark must persist (the bulkhead at z 17.2 and the blade's red line). Look at the 12.60 and 14.10 boundary stills.
- **Check:** QA-CAM-01, QA-ANI-14

### L03-0020 · B5, B6, B7, S08, S11
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Omni-Man.md`
- **Gist:** Viltrumite dossier: settled torso and tracking gaze between commitments, pelvis and shoulder drive each strike, cape lags but never covers contact, brightest layer only on confirmed contact.
- **Verdict:** APPLIED
- **Applies to:** Vader's look constraint (lead 3–4, `target.head` 12.95–18.40); the stroke (C2 §5.7); the cape (C2 §4.6); FX-STROKE; QA-ANI-12, QA-VFX-02
- **How:** Between commitments the torso stays settled and the helmet tracks (look at the opponent through the leap, the hold and the second walk). The stroke is driven from the stamp and root surge, not the arms alone. The cape clears K-05 by 1.84 (C2 §4.5). The brightest event of the cut is reserved for the confirmed contact at 19.30 (stroke flare, impact light 2.0, the only bright latched frame); K-01 is a dark pulse.
- **Check:** QA-VFX-02, QA-ANI-12

### L03-0021 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Plastic Man.md`
- **Gist:** Candidate dossier: elastic transformation as a punchline, compressing, delaying, extending, overshooting and recovering while one recognizable anchor stays fixed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — elastic bodies; R6 rigid and no stretch (brief §1.2-7).
- **Check:** —

### L03-0022 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Samus Aran.md`
- **Gist:** Candidate dossier: armored body-form transitions (slide, fold, unfold) that open a firing route, with collision expectations kept honest.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — morph transitions; the troopers' firing is covered by L03-0138.
- **Check:** —

### L03-0023 · FX-AURA-HAZE
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Sandman.md`
- **Gist:** Candidate dossier: a sand body gathers, compacts, strikes and crumbles; author main volumes, let sparse edge particles show breakup, and thin them until hands read.
- **Verdict:** REFERENCE
- **Applies to:** FX-AURA-HAZE (`AURA_BODY`, `AURA_WISP`) around the pin and push hands; C4 §3.2
- **How:** "Thin the edge particles until the hands read" is the check on the aura peaks at 10.40 and 11.80 (body rate 14–15/τs): in the S06 and S07 stills the raised left palm must stay a clean shape against the haze. The carriers already sit behind the torso; look for haze drifting forward past the forearm.
- **Check:** QA-VIS-02

### L03-0024 · B2, B6, S03, S10
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Spawn.md`
- **Gist:** Candidate dossier: a cape should frame the active hand rather than swallow the torso; chains need visible attachment and authored curves that set force lines.
- **Verdict:** APPLIED
- **Applies to:** Vader's cape (C2 §4.6: `CapeSpring089`, fallback `capePitch`); `AURA_SHADOW` on the cape top; S03, S06, S10b; QA-ANI-12, QA-VIS-02
- **How:** Vader's controlled menace is the same as the note's: a heavy centre with a cape that frames. Every raised arm stays in front of the hinge (largest Left X 167° at the flick), so the cape never covers the pin, push or catch palm; the cape-side haze darkens behind him, never over the acting hand. In S03 and S10b the cape silhouette against strobe-lit haze is a deliberate frame.
- **Check:** QA-ANI-12, QA-VIS-02

### L03-0025 · B2, B3, B7, S02, S11, S12
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Vergil.md`
- **Gist:** Candidate dossier: economical draw, cut and sheath; a brief held result links cause and displacement, with no long pause before the decisive strike.
- **Verdict:** APPLIED
- **Applies to:** ignition (4.30, 0.18 s), deflections D1–D5 (6-frame wrist moves), the wind-up and stroke (C2 §5.7), deactivation (22.80, 0.15 s); QA-ANI-09
- **How:** Settle–align–draw–pass–sheath maps one-to-one: `V_DARK_STAND` (settle), `V_IGNITE_PRE` (align), the 0.18 s ignition (draw), the 7-frame stroke through K-05 with a 4-frame hold (pass and held result), the 0.15 s retraction (sheath). Each deflection arrives at rest one frame before the bolt: "selected in advance". The held wind-up is 20 frames, not a long pause, and the stroke follows at full speed.
- **Check:** QA-ANI-09, QA-ANI-02

### L03-0026 · B1, B2, S01, S02
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Zatanna.md`
- **Gist:** Candidate dossier: a reveal satisfies when it rests on an earlier visible fact and screen direction stays consistent, so a change reads as intent.
- **Verdict:** REFERENCE
- **Applies to:** the withhold → reveal (B1–B2); S01, S02; C1 §4.1–4.2
- **How:** The ignition reveal rests on facts set up before it: the defenders aiming into the dark (S01), the strobe edges and the breath at 2.80 (sound before image), E3's strobe rim on his back in S02. Both S01 and S02 are neutral axis shots looking −z, so the reveal happens where the audience was already looking.
- **Check:** QA-CAM-11

## 03 VFX\Cinematic Atlas\Directional VFX lab

### L03-0027 · FX-IGNITE, FX-DEFLECT, FX-STROKE, FX-CATCH
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A 150 millisecond accent delay can split one action into two events.md`
- **Gist:** Delaying a contact accent 150 ms after arrival made one impulse read as two events; onset, first visibility and peak are distinct moments.
- **Verdict:** APPLIED
- **Applies to:** `igniteFlare` (4.30), `deflectFlare` at D1–D5, `STROKE_A` (19.30), `CATCH_RING` (14.1167); AU one-shots; C4 §2.3, §6.3, §6.7, §6.10; QA-AUD-04
- **How:** Accents are birthed on the contact frame itself (deflect flare on the D-frame, stroke flare on 19.30), with no fade-in, so first visibility equals onset. The only deliberate offset is the catch ring one frame after the 3-frame hold (contact, freeze, release: one event in three states, 0.067 s, well under the 150 ms that splits events). The ignite flare one frame before visible blade length is a lead, not a lag. Sound one-shots land within one frame of their visuals.
- **Check:** QA-AUD-04, QA-VIS-02

### L03-0028 · D1–D5, K-01, K-02, K-05
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A contact-looking image is not a verified runtime hit.md`
- **Gist:** An authored contact picture proves no runtime hit; a visual needs event id, contact point, orientation, phase time, cleanup owner and a missing-hit policy.
- **Verdict:** CONSTRAINT
- **Applies to:** every contact FX row (`C.ContactPoint(id, τ)`); C3 §4.2 bolt binding; C2 §5.3 deflection points; DamageAt 19.30 (server); QA-ANI-10, QA-CON-02
- **How:** Effects never decide a hit: the one damage event is the server's 19.30, and each FX contact row is placed from the composer's contact witness at its τ, with an owner (VaderFX324) and a missing-hit outcome (STROKE_FLOOR skipped if the tip is > 0.4 above the floor). The nominal D points disagree between C2 (e.g. D1 (0.96, 3.32, 7.95)) and C3 (D1 (−0.90, 2.00, 4.96)); C3's bind-time solve will flag `C3-BOLT-WARN` for all five. Proposal for C3: set `bolts[i].deflect = { blade = u }` from C2's table (open question 3).
- **Check:** QA-ANI-10, QA-CON-02

### L03-0029 · FX-STROKE, FX-IMPACT-WALL, FX-PIN
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Aftermath uses a separate clock from the main streak.md`
- **Gist:** Aftermath fragments get their own births and lifetimes; each layer should end naturally, with a global cleanup only as a safeguard and nothing before onset.
- **Verdict:** APPLIED
- **Applies to:** `STROKE_SMOKE` (τ 18.5667), `STROKE_FLOOR` (18.60), `scorchSmoke`/`embers` on wall hits, `PIN_HOLD`; C4 §1.5; QA-VFX-05
- **How:** Residue rows have their own birth times after the contact (smoke one frame after the K-05 hold, the floor fan at 18.60) and their own lifetimes, so every impact layer ends by itself within 1.6 τ-s (CLEANUP-01). The restore at 24.60 is only the safeguard. Nothing residual is born before its contact (no smoke before 19.30).
- **Check:** QA-VFX-05, QA-VIS-02

### L03-0030 · FX-BOLT, FX-IMPACT-WALL, K-02
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\An authored contact plane gives the streak a destination.md`
- **Gist:** A directional streak meeting a declared surface reads as impact, unlike a symmetric ring that reads as a scanner; the contact mark sits at the meeting point.
- **Verdict:** APPLIED
- **Applies to:** the bolt Beams (C4 §6.2) and their end surfaces (C3 §4.1: walls, ribs, ceiling, floor, C2 front face); `C189_DarthVader_Scorch` props; FX-IMPACT-WALL; QA-VIS-02
- **How:** Each bolt is a directional dash with a declared destination (e.g. B08/D3 ends at (6.40, 2.30, 24.70), 0.10 under C2's top edge at 8.05); sparks leave along the reflected direction and the scorch prop sits at that point on the surface normal. Impacts never use a symmetric ring. The Force rings are symmetric on purpose (a field, not an impact), which is why they stay dark and low-alpha.
- **Check:** QA-VIS-02

### L03-0031 · —
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\INDEX.md`
- **Gist:** Index of the directional lab: a cyan impulse meets an authored panel, and a 150 ms accent shift splits one event into two.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0027…0033.
- **Check:** —

### L03-0032 · global
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Layer-isolated comparisons reveal what a timing revision changed.md`
- **Gist:** Prove a revision changed only what it claims: diff specs by key, render layers alone, demand untouched layers match exactly, keep both versions.
- **Verdict:** REFERENCE
- **Applies to:** C4 G1 knobs (strobe Neon peak, ExposureCompensation, Atmosphere density); 06 Build log
- **How:** When G1 lowers the strobe Neon peak to (170, 20, 15) (C4 open question 8) or moves ExposureCompensation, the build log records a key diff of `strobes`/`light` only and compares the S05 still before and after with everything else identical.
- **Check:** QA-VIS-02

### L03-0033 · K-01, K-05, FX-PUSH
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Sparse flipbook cells can miss the event that justified the texture.md`
- **Gist:** A 16-cell atlas sampled every 0.075 s missed a 0.015 s accent rise; evaluate event times directly, since resolution cannot fix temporal omission.
- **Verdict:** CONSTRAINT
- **Applies to:** QA probes at the contact frames (K-01 frames 843–845, K-05 1158–1161, D1–D5); `dustFront` OneShot; C8 §2.2
- **How:** Probes evaluate the composer and FX state at the exact event times (14.05, 19.30, each D τ), never infer them from a coarse frame grid. The `dustFront` flipbook's 16 cells over a 0.6–1.0 s life cannot carry a sub-frame accent, so no row relies on a flipbook cell for its peak.
- **Check:** QA-ANI-10, QA-FPS-03

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15

### L03-0034 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Final campaign report.md`
- **Gist:** Atlas campaign audit: raw Euler bakes worsened flips, a random probe schedule missed a known defect, and all media review was sampled stills.
- **Verdict:** REFERENCE
- **Applies to:** the composer's quaternion slerp (C2 wrist channel included); C8 sampling grids (§2.2)
- **How:** Two findings matter: rotation is blended as quaternions (the new `Wrist` channel uses the same slerp, C2 §4.2), and C8's probes run on fixed dense grids (60 Hz plus the 240 Hz grid) rather than random sample times.
- **Check:** QA-ANI-16

### L03-0035 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\INDEX.md`
- **Gist:** Home index of the Cinematic and AI VFX Atlas: session-by-session additions, boundaries and next research work.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign index; its notes are ledgered individually here and in B02/B04.
- **Check:** —

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media

### L03-0036 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media\INDEX.md`
- **Gist:** Inventory of 35 saved reference videos with every sampled timestamp per file; all review was sampled stills, with no continuous viewing or audio review.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — media inventory; none of its videos is a Star Wars source (the corridor samples are in Intensive Research, B04).
- **Check:** —

## 03 VFX\Cinematic Atlas\Moving VFX lab

### L03-0037 · FX-AURA-HAZE, FX-BOLT, FX-IMPACT-WALL
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A deposited segment belongs to its birth position.md`
- **Gist:** A moving source and its residue need separate coordinate owners; deposited history stays at its birth position, and relocations need a declared reset.
- **Verdict:** APPLIED
- **Applies to:** aura streams (`space = "W"`), bolt Beams (fixed-length, repositioned from `C.Bolt(id, τ)`), scorch props; C4 §3.2, §6.2
- **How:** The aura streams are world-space so the haze he sheds stays in the hall where he was ("darkness in his wake", visible behind him in S05 and S10a); only birth follows his torso and feet witnesses. Bolts deposit nothing: a bolt is a 2.4-stud Beam pair evaluated from its analytic path each frame, and its scorch is a prop fixed at the impact point.
- **Check:** QA-VFX-03, QA-VIS-02

### L03-0038 · FX-BOLT
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A sparse atlas can omit the moving head endpoint.md`
- **Gist:** A 16-cell export skipped the moving head's arrival and fade though the path was right; approve low-sample captures only with arrival and disappearance witnesses.
- **Verdict:** REFERENCE
- **Applies to:** bolt heads at fire (muzzle clamp) and at each end τ; QA-VIS stills at D1–D5
- **How:** A bolt crosses the S04/S05 frames in 7–15 frames, so sampled review stills must include the first frame after each muzzle (tail clamped to the muzzle) and the end frame at the surface, or the review proves nothing about arrival.
- **Check:** QA-VIS-02

### L03-0039 · global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\An AI moving-effect brief needs four separate clocks.md`
- **Gist:** A moving-effect brief must separate source travel, segment birth, segment age and playback clocks, protect other inputs, and report timing failures plainly.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.4 clock table; VaderFX324; QA-FPS-02, QA-VFX-03
- **How:** Our four clocks are named: τ (bursts, blade track, blade-light flicker, bolts), real t (strobes, panels, spill, rim, grade, latched frames, pulses), particle `TimeScale` = `C.Rate(t)` (0.05 in holds), and flipbook playback (OneShot over Lifetime). Consequence: the blade light freezes in the K-01 hold while the strobes keep pulsing on real t, which is intended.
- **Check:** QA-FPS-02, QA-VFX-03

### L03-0040 · FX-AURA-HAZE
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Changing trail persistence does not change the source journey.md`
- **Gist:** A longer trail lifetime also keeps width and opacity young longer; persistence is not quality, so decide what the history must say first.
- **Verdict:** REFERENCE
- **Applies to:** aura lifetimes (feet 2.2–3.0, body 1.6–2.4, shadow 1.4–2.0 τ-s); C4 §3.2
- **How:** There are no trails, but the aura's lifetimes are the same decision: the history says "where he has just been", about one stride behind him. Raising lifetimes to look "denser" would also keep the haze young and opaque longer and fog the corridor; tune density by rate, not life.
- **Check:** QA-VFX-08

### L03-0041 · global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Emission cadence belongs to effect time rather than update count.md`
- **Gist:** Schedule emissions on effect time with catch-up, never one per update; report lateness, and never replay an old impact as if it had just happened.
- **Verdict:** APPLIED
- **Applies to:** VaderFX324 bursts (window (prev, cur], LATE 0.25 τ-s, re-arm on rewind); `STEP_nn` from C2's K-07 plants; strobes as pure functions of t; QA-VFX-03, QA-FPS-03
- **How:** Bursts fire once per τ crossing; streams use engine Rate with analytic inputs; the strobes, panels and pulses are functions of real t, so 30/60/144 Hz agree within 10 %. A client joining late (or a hitch longer than 0.25 τ-s) skips a stale deflection burst rather than replaying it out of time.
- **Check:** QA-VFX-03, QA-FPS-03

### L03-0042 · —
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\INDEX.md`
- **Gist:** Index of six moving-effect studies separating travel, deposited history, cadence, age and atlas playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0037…0043.
- **Check:** —

### L03-0043 · B7, S12, FX-DEACTIVATE
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Stopping travel does not erase every remaining segment.md`
- **Gist:** An effect has several endings; disabling emission differs from clearing residue, and cancellation, relocation and reuse each need their own reset rule.
- **Verdict:** APPLIED
- **Applies to:** FX-DEACTIVATE (22.80–22.95), aura rates → 0, residue ≤ 3.0 τ-s; restore at 24.60; C4 §3.2, §6.11; QA-VFX-08
- **How:** At the deactivation the aura streams stop being fed (rates linear to 0 over 22.80–22.95) but are not cleared: the residue thins in the last strobes, which is what QA-VFX-08 permits ("absent after 22.95 except residual haze"). The FX folder is destroyed only at the restore under black; interrupts destroy immediately (L03-0093).
- **Check:** QA-VFX-08, QA-VFX-05

## 03 VFX\Cinematic Atlas\Non-mesh VFX lab

### L03-0044 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Alpha and gutter checks that reject bad exports.md`
- **Gist:** A validator counts only if it can fail: it must reject swapped cells, dirty gutters and truncation, and zero-alpha borders do not prove clean filtering.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 `check.py` (receipt R15); C8 §7 known-bad controls; QA-VFX-07
- **How:** C4's offline colour probe found no failure; that only counts once it is shown to fail on planted defects: a red spark (hue 2°) on a body row, a near-white core (255, 236, 236, v120's), an unknown texture id. C8's known-bad controls include those three fixtures.
- **Check:** QA-VFX-07, QA-VFX-01

### L03-0045 · FX-CATCH, FX-PUSH
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Analytic pulse construction with straight alpha.md`
- **Gist:** An analytic ring-and-spark sequence is reproducible, but its perfect symmetry reads as a scanner pulse and its soft halo vanishes on light backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** the Force rings (`forceDark`/`forceEdge`, `ring_soft`/`ring_sharp`); C4 §1.3 (the rejected `shock_ring` inner echo)
- **How:** The scanner read is why C4 rejected `shock_ring` and keeps every Force ring dark, single and short (0.30–0.55 s). The light-background failure does not arise in this hall; the dark-background failure (a dark ring vanishing on black) does, and is handled by L03-0046.
- **Check:** QA-VIS-02

### L03-0046 · FX-PIN, FX-PUSH, FX-CATCH, FX-HOLD
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Changing only ring color reveals a background tradeoff.md`
- **Gist:** Darkening only the ring colour helped contrast on a light field but cost luminosity on a dark one; one-variable changes expose such tradeoffs.
- **Verdict:** APPLIED
- **Applies to:** Force dark (30, 24, 28) and edge (120, 98, 104) rings; C4 §8 "the dark scene"; QA-VIS-02
- **How:** Our tradeoff is inverted: a dark ring reads against strobe-lit haze and the door spill but vanishes against black. C8 measures a ≥ 3 code-value change around each ring at its peak frame (effects on vs off); a ring that fails gets one variable changed, the edge layer's transparency lowered 0.03 at a time (floor 0.86), never a brighter colour.
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0047 · —
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\INDEX.md`
- **Gist:** Index of the analytic pulse lab: frames, atlases, dark/light diagnostics, test groups and six studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0044…0050.
- **Check:** —

### L03-0048 · FX-PUSH, FX-CATCH, FX-THROW
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sixteen atlas cells and the duration they actually encode.md`
- **Gist:** An atlas can have the right size but the wrong duration: sampling convention, blank cells and OneShot-over-lifetime playback decide the time it encodes.
- **Verdict:** REFERENCE
- **Applies to:** `dustFront` lifetimes in PUSH_FLOOR, CATCH_FLOOR, LAND; C4 §11.1
- **How:** With OneShot the 16 cells stretch over each particle's Lifetime, so the dust front's visible evolution is set by C4's lifetime range, not by a frame rate. A front that must settle before the next beat (CATCH_FLOOR before the 14.65 throw) needs its lifetime checked against that gap.
- **Check:** QA-VIS-02

### L03-0049 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sparks follow birth and age instead of frame counters.md`
- **Gist:** Evaluate sparks from absolute time with identity-seeded variation so any frame order gives the same state; offline determinism is not engine particle sync.
- **Verdict:** CONSTRAINT
- **Applies to:** the spec state probed by QA-FPS-03 (composer, blade, bolts, FX row firing); C8 §6.15
- **How:** Everything authored is a function of τ or t (bodies, blade, bolts, strobes, lights, pulses), so random-order sampling must equal the forward pass. Engine particle positions are not deterministic and are not probed; probes compare which rows fired, their birth τ and counts.
- **Check:** QA-FPS-03

### L03-0050 · FX-BLADE, FX-AURA-HAZE
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Translate the sprite experiment into a bounded Roblox test plan.md`
- **Gist:** Test a new emitter alone first (fixed camera, recorded settings, neutral colour and transparency), mind OneShot and LightEmission semantics, and check normal and interrupted endings.
- **Verdict:** APPLIED
- **Applies to:** G1 look-dev (brief §9.9-1); `bladeCore`/`bladeGlow`/`bladeHalo`; `AURA_SHADOW` (LightEmission 0) vs `AURA_BODY` (LightInfluence 1); QA-VIS-02
- **How:** G1 lights the built hall at O and previews each new layer alone from a fixed S02/S03 lens with the settings recorded: the three blade Beams one at a time, then the aura streams. LightEmission blends additively and does not light the scene: the body haze is visible only where the blade or a strobe reaches it, and the shadow layer darkens only what is behind it. Each is also checked when cut off at an interrupt (4.31).
- **Check:** QA-VIS-02, QA-LIF-03

## 03 VFX\Cinematic Atlas\Phase-preserving VFX lab

### L03-0051 · K-05, FX-STROKE
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\A retained contact peak can still arrive late.md`
- **Gist:** Capturing the brightest moment does not fix timing: the peak can display late or linger, so capture, display and hold are separate results.
- **Verdict:** REFERENCE
- **Applies to:** the K-05 stack (stroke flare, impact light 2.0 held 4/60 τ, `FLASH_STROKE` frames 1158/1159); C4 §6.10, §7.1
- **How:** Three separate facts are checked on the 19.30 stills: the peak is drawn on the contact frame (latched, not one frame late), it holds through the 4-frame real hold because τ is frozen, and it releases at 19.3667 without lingering into the collapse.
- **Check:** QA-VFX-02, QA-VFX-06

### L03-0052 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\An AI sampler must report timing failures separately from image gains.md`
- **Gist:** An AI-assisted revision must report timing failures beside image gains, with protected inputs, one permitted change and separate acceptance answers.
- **Verdict:** REFERENCE
- **Applies to:** C8 §4 headline report; C8 §8.4 defect log
- **How:** A Phase C revision that makes a still prettier (say a denser push wave) is reported with its timing answers alongside (does the front still reach z 22.0 at 12.0167; do T4/T5 still hit the walls after it), never folded into one "improved" line.
- **Check:** QA-VIS-01

### L03-0053 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Capture timestamps and playback clocks are different contracts.md`
- **Gist:** A texture cannot carry its capture times; OneShot plays cells with equal allocation, so ship the schedule with it and tabulate source time, display start and end.
- **Verdict:** CONSTRAINT
- **Applies to:** the real ↔ τ conversion table (C7 §6); `dustFront`; VaderData324
- **How:** The same separation holds for the spec: body data is in τ, camera/audio/strobes in real t, and the conversion (τ = t to 12.85, τ = t − 0.75 after 14.10, τ = t − 0.8167 after 19.3667) travels with the data as C7's table, so nobody reads a τ value as a real time. The flipbook's cells carry no times, so no row assumes a cell lands on an event.
- **Check:** QA-CON-02, QA-FPS-02

### L03-0054 · K-05, K-01
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Crossfading samples cannot recover an omitted envelope peak.md`
- **Gist:** Blending between stored samples can never exceed them, so a crossfade cannot restore a peak no sample captured; it may also show two half-silhouettes.
- **Verdict:** REFERENCE
- **Applies to:** contact keys in C2/C3 (K-05 at u 0.90 on τ 18.55; KC at τ 13.35); composer blends
- **How:** A contact pose that is only reached between keys will be missed by any blend, so both principal contacts are explicit keys on their τ frames, and pose layers blend into them rather than past them (no "two half-silhouettes" of the blade at the stroke).
- **Check:** QA-ANI-10

### L03-0055 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Export validation must travel with the capture schedule.md`
- **Gist:** Validate stored data and its schedule separately, prove the validator rejects damaged inputs, and never let a structural pass stand in for correct timing.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderChoreography324 strict validator; C8 §7 known-bad controls; QA-CON-02
- **How:** The strict validator that triggers the fallback (brief §9.7) must reject planted bad specs (an event off the 8.3 times, a hold missing from `events.holds`, a `Trail` row) in the harness, and a validator pass is reported separately from the timing probes (QA-FPS-02, QA-CON-02).
- **Check:** QA-CON-02, QA-LIF-06

### L03-0056 · —
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\INDEX.md`
- **Gist:** Index of the phase-preserving lab: one capture-time change keeps a stronger peak that then arrives late or is held too long.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0051…0057.
- **Check:** —

### L03-0057 · K-01, K-05
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Test temporal sample density before increasing texture resolution.md`
- **Gist:** Sweeping sample counts and offsets showed more resolution cannot fix a temporal omission; record best and worst offsets, since lucky alignment hides fragility.
- **Verdict:** APPLIED
- **Applies to:** holds 14.05 (3 frames = 0.050 s) and 19.30 (4 frames = 0.0667 s); the latched frames; QA-FPS-01; open question 6
- **How:** On a 30 Hz client a 3-frame hold can be drawn as one or two frames depending on phase. QA-FPS-01 runs the 30 Hz pattern at several phase offsets and reports the worst case; the latch guarantees at least one drawn frame of each flash. Holds are locked (brief §8.2), so the result is reported, not "fixed" by lengthening.
- **Check:** QA-FPS-01

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents

### L03-0058 · FX-BOLT, FX-BLADE, FX-DEFLECT
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents\GDC2017 - artistic principles and an original AI review protocol.md`
- **Gist:** GDC talk study: effects serve play through shape, contrast, colour and timing; brief each as formation, transport and consequence, varying one thing per revision.
- **Verdict:** APPLIED
- **Applies to:** bolt vs blade design (C4 §1.2: bolts 0.07 wide, 2.4 long, hue 10–21°; blade 0.10 core, hue 1–5°, pale core); D1–D5; QA-VIS-02
- **How:** The talk's grayscale-inset test is the bolt/blade separation check: in a grayscale S05 still the bolt must read as a short bright dash and the blade as a longer, softer line with a hot core. Each bolt is briefed as formation (muzzle flare 0.05 s), transport (96 studs/s dash, C3) and consequence (deflect flare, or scorch and sparks at the surface).
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab

### L03-0059 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab\AI VFX briefs - an offline validation experiment.md`
- **Gist:** AI can turn an effect idea into a machine-checkable brief whose validator rejects twenty kinds of malformed input, from missing attachments to wrong units.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 §11 `LAYERS`/`PRESETS`/`fx` rows; the witness list of C4 §10-12; C7 validator
- **How:** Every `fx` row must resolve offline: preset and layer names exist, the witness (`emitter`, `palm_L`, `sole_L`, T-n `muzzle`, contact ids) is one C2/C3 define, the clock field matches the time column (τ vs real), and counts respect the 600 budget. A row naming an undefined witness fails the validator, not the run.
- **Check:** QA-CON-05, QA-VFX-04

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15

### L03-0060 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 01 report.md`
- **Gist:** First Atlas session: note counts, eleven downloaded videos, sampled-review totals, retrieval failures and active minutes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting.
- **Check:** —

### L03-0061 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 02 report.md`
- **Gist:** Second session: dense cutscene studies, a Blender procedural ribbon lab, the Forge source check and the GDC study, with validation counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting; the studies it lists are ledgered individually.
- **Check:** —

### L03-0062 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 03 report.md`
- **Gist:** Third session: showcase staging studies, the analytic non-mesh lab and studio case studies, with media and audit counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting.
- **Check:** —

### L03-0063 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 04 report.md`
- **Gist:** Fourth session: contact and continuity studies, a Blender camera lab whose timeline markers overrode cameras, and the directional accent-delay experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting; the accent-delay study is L03-0027.
- **Check:** —

### L03-0064 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 05 report.md`
- **Gist:** Fifth session: Disorder action studies, a fixed-length support lab with sub-frame join errors, and the phase-preserving capture lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting only; the Disorder studies themselves are in B02 (M4).
- **Check:** —

### L03-0065 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 06 report.md`
- **Gist:** Sixth session: raw Euler bakes worsen at dense intervals while continuity-aware conversion removes the flip; a random probe schedule missed a known defect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — both findings are carried by L03-0034.
- **Check:** —

### L03-0066 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 07 report.md`
- **Gist:** Final session: acting and aftermath studies, an intention lab with four retained fractional-frame join failures, and the trail-width appearance lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — campaign accounting.
- **Check:** —

## 03 VFX\Cinematic Atlas\Studio VFX case studies

### L03-0067 · —
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\INDEX.md`
- **Gist:** Index of five studio and creator VFX case studies with their sampled-review scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0068…0072.
- **Check:** —

### L03-0068 · S07, global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Omni-Effects - spatial ownership tests for AI concept video.md`
- **Gist:** AI video models lose control as simultaneous effects multiply; judge each effect's location, identity and timing separately, and add effects one at a time.
- **Verdict:** APPLIED
- **Applies to:** build order (brief §9.9-3/4: bodies with effects off, then VFX); C8 §8 QA-VIS effects-off pass; S07 (the busiest moment)
- **How:** Effects are added in layers with a review between each: blade and blade light → strobes and panels → aura → bolts and deflections → Force rows → impacts. At S07 (wave, air streaks, four floor fronts, two wall stacks, T3 dropping, the far charge) each element's location, identity and time is judged separately; the first one that hides T4/T5's flight is cut back.
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0069 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Particle-driven is not the same as mesh-free.md`
- **Gist:** Particle data can still be drawn as meshes; a non-mesh brief must state its boundary and record data, drawing, motion source and shipped output.
- **Verdict:** CONSTRAINT
- **Applies to:** C4 §1.1; `Vader264Assets`/`DarthVader189Assets` exclusions; QA-VFX-01
- **How:** The boundary is recorded: data = C4 rows; drawn = ParticleEmitters and Beams only (the blade is three Beams + a PointLight; bolts two Beams each); motion = τ/real functions; shipped = no MeshPart effect (DV264_Blade, BladeTrail, ForcePushWave, ChokeGlow, SparkBurst, C189 SaberCore/Glow, BoltCore/Glow, DeflectBurst, ForceRing excluded). Scorch and WallDent are declared solid props, not effects.
- **Check:** QA-VFX-01, QA-CON-05

### L03-0070 · S03, S10b
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros comparison clips - separate surface flow volume and reactive detail.md`
- **Gist:** Sampled publisher clips: surface-treatment density decides what costume and pose survive; check named landmarks through formation, peak and decay.
- **Verdict:** REFERENCE
- **Applies to:** helmet, chest box, cape edge as landmarks under the aura; C4 §3.2 "faces and the read of the body"
- **How:** In the S03 close-up and the S10b frontal walk, name three landmarks (helmet dome, mask, chest panel) and check each survives the aura at its peak density; no particle is born within 0.6·sV of the head centre.
- **Check:** QA-VIS-02

### L03-0071 · B1, B2, S02, FX-IGNITE
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros spawn - assemble a body and then release the image.md`
- **Gist:** A materialisation reads as ordered state changes with one job per layer; secondaries quiet before the reveal, and residue never resembles a new attack.
- **Verdict:** APPLIED
- **Applies to:** aura states (C4 §3.2: base 4/0/3/0 before 4.30, activated from 4.48); FX-IGNITE (`igniteFlare`, `igniteMotes`); S02
- **How:** The reveal is ordered: black with only feet mist and shadow at base rates, a strobe edge, the ignite flare one frame before visible blade, the blade growing in 0.18 s, then the aura "wakes" (ramp 4.30–4.48). Secondaries are quiet before the reveal, and the eight ignite motes thrown at 3–6 studs/s must die as sparks, never read as a projectile toward the defenders.
- **Check:** QA-CAM-11, QA-VFX-08

### L03-0072 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Twaff showcase - build a visual dialect before adding more detail.md`
- **Gist:** A creator showcase shows a moveset coheres through a few stable visual decisions while each move keeps its own verb.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.2 colour families; FX-BLADE, FX-BOLT, FX-PIN…FX-THROW, FX-STROKE
- **How:** The cut's dialect is four decisions held everywhere: the blade is red with a pale core and is the only steady light; the Force is dark and low-alpha with no light; bolts are hot orange-red dashes; contacts on bodies are orange-yellow sparks. Each Force beat keeps its own verb inside that dialect (pin = ripple on the ceiling, push = travelling corridor of rings, catch = one ring burst, hold = a line of rings, throw = streaks).
- **Check:** QA-VIS-02, QA-VFX-07

## 03 VFX\Cinematic Atlas\VFX and AI

### L03-0073 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\AI critique packets that separate observation from edits.md`
- **Gist:** Give an AI reviewer a controlled packet and a precise question; separate observation, diagnosis and correction, and settle disagreement with a targeted capture.
- **Verdict:** REFERENCE
- **Applies to:** C8 §8 QA-VIS reviewer packets
- **How:** Reviewer packets carry the shot camera, τ and real time, the tier and the receipt beside each still (e.g. S12 at 23.60 with C6's M1 receipt); disagreements are settled by a new capture at that frame, not by argument.
- **Check:** QA-VIS-01

### L03-0074 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Afterimage poses instead of smeared bodies.md`
- **Gist:** Show speed with a few sparse pose echoes at decisive silhouettes instead of long smears, never as a row of equally opaque clones.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** Overridden by the owner's "no avatar copies" rule (2026-10-10) and SaberTrailPolicy133 (brief §1.2-4: no saber smears or swept sheets). Nothing in this cut needs echoes; speed is the stroke's 7 frames and the light it throws.
- **Check:** QA-VFX-01

### L03-0075 · FX-BLADE, S02, S03, S08
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Apparent thickness in translucent energy shells.md`
- **Gist:** A translucent shell looks thick through a firm rim, a softer inner face, selective flow and ground contact, checked from outside and inside.
- **Verdict:** APPLIED
- **Applies to:** the blade (C4 §2.1–2.2: `bladeCore` 0.10, `bladeGlow` 0.36, `bladeHalo` 0.86, `VFX_trail_soft`); `bladeEndOn`; QA-CAM-11, QA-VIS-02
- **How:** This is the v264 fault and its fix: v264's Neon core plus two translucent shells gave three hard concentric edges ("a tube"). C4 builds apparent thickness from nested soft falloffs (a firm pale-red core, a red body, a dark-red air) with no hard edge, and checks it from the views that break it: close (S03, halo capped at 0.35), far (S02/S04) and end-on (the `bladeEndOn` orb for k > 0.80). The floor and walls catching the blade light are its "ground contact".
- **Check:** QA-CAM-11, QA-VIS-02

### L03-0076 · FX-DEFLECT, FX-STROKE, FX-IMPACT-WALL
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Asymmetric silhouette grammar for violent energy.md`
- **Gist:** Give violent energy a silhouette grammar of forward wedges, one trailing mass and hooked fragments, so force direction reads in a single still.
- **Verdict:** APPLIED
- **Applies to:** spark fans (D1–D5 on `outDir`, K-05 on d₅, walls on the reflected direction); C4 §6.3, §6.10; QA-VIS-02
- **How:** Every violent burst is a directional fan (cone 30°, gravity −40), never a symmetric starburst: in the D3 still the sparks point back down the lane toward C2; in the 19.3667 still they fan down-forward off the guard toward the floor. Force direction reads in one frame without the bolt or the blade.
- **Check:** QA-VIS-02

### L03-0077 · FX-BLADE, FX-BOLT
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Beam compilers with endpoint and gradient validation.md`
- **Gist:** A beam generator must validate both scene-resident endpoints, curvature, width and gradient resolution, and plan for textures that fail to load.
- **Verdict:** CONSTRAINT
- **Applies to:** the blade's three Beams (Segments 12) and the six bolt rigs (Segments 2); `VFX_trail_soft` readiness; C4 §2.2, §6.2; C7 §4; QA-VFX-01, QA-LIF-06
- **How:** Both attachments of every Beam live on carriers inside the cut's folder in workspace before the Beam is enabled; the blade's tip fade (0.04 → 0.6 over the last 6 %) needs its 12 segments. An unloaded `VFX_trail_soft` turns the blade into flat hard-edged strips (v120's look). Proposal for C7: readiness preloads `VFX_trail_soft` inside the ≤ 1.00 s black hold, and if it is not loaded by 4.30 only `bladeCore` is shown, at 0.6× width. Blade length differs (3.0 in C2 §4.1, 2.8 in C4 §2.2; open question 2).
- **Check:** QA-VFX-01, QA-LIF-06

### L03-0078 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Branch hierarchy for lightning crowns.md`
- **Gist:** A lightning crown needs one dominant route, a few forks and brief twigs with distinct persistence, leaving the owner's face and hands readable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — lightning belongs to other kits; this cut has none, and C4 rejected `VFX_energy_strip` because it reads as lightning.
- **Check:** —

### L03-0079 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Constraint briefs an effect generator can execute.md`
- **Gist:** Turn "make it spectacular" into an executable brief (purpose, anchors, phases, allowed representations, protected behaviour), demand a contradiction report, and prototype the riskiest assumption first.
- **Verdict:** REFERENCE
- **Applies to:** C4 conflicts list; G1 order
- **How:** "Just like the Rogue One aura" became C4's measurable rows; its contradiction report is C4's ten open questions. The riskiest assumption is tested first at G1: whether `TimeScale` slows emission (C4 open question 7), measured in the same harness call as the light count.
- **Check:** QA-VFX-09

### L03-0080 · S12, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Continuity between cinematic effects and gameplay effects.md`
- **Gist:** Hand an effect from cinematic to gameplay as one event: keep source, direction and phase, plan an exit state, and never replay a finished impact.
- **Verdict:** APPLIED
- **Applies to:** the end (blade retracts 22.80–22.95, cover 24.30, restore 24.60, fade-up 25.00); VaderDirector324 restore; QA-LIF-02
- **How:** The exit state is planned: the cinematic blade is out before the black, so the costume saber (hidden on the double by the 310 filter) returning in gameplay contradicts nothing; nothing of ours survives the restore; the damage happened at 19.30 and no gameplay effect replays it.
- **Check:** QA-LIF-02, QA-VFX-05

### L03-0081 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Curve resampling for parameterized energy paths.md`
- **Gist:** When a procedural path changes length, choose deliberately between a fixed number of samples and fixed spacing, or decorations bunch, stretch or pop.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — procedural curves; the blade grows along a straight Beam whose texture is `Stretch`, so nothing bunches (C4 §2.2).
- **Check:** —

### L03-0082 · FX-AURA-HAZE, FX-PUSH
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Depth stacks for planar explosion illusions.md`
- **Gist:** Fake a volumetric burst with a few complementary planes at deliberate depths, each with its own role, inside a declared camera envelope.
- **Verdict:** APPLIED
- **Applies to:** aura streams at distinct depths (feet mist y 0.15; body haze at torso +0.6 z; shadow and wisps at +0.7 z); `PUSH_WAVE` rings strung 4–5 studs deep; C4 §3.2, §6.6
- **How:** The aura is a depth stack: ground mist under him, lit haze on the cape side, an occluding black layer behind the shoulders, wisps above, one job each. The push wave is a stack of rings at different speeds (34–46 studs/s) so it reads as a travelling volume. The camera envelope is the shot list: S07's lateral view is where the wave is judged.
- **Check:** QA-VIS-02, QA-VFX-08

### L03-0083 · FX-DEACTIVATE, S12
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Dissolve as a moving frontier.md`
- **Gist:** A dissolve reads when a frontier travels through a form and leaves a changed state; its representation must be one the platform supports.
- **Verdict:** REFERENCE
- **Applies to:** the retraction (C2 track 1 → 0 over 22.80–22.95, ease in); C4 §2.3
- **How:** The retraction is a frontier: each Beam's tip fade is a fraction of its own length, so the round tip travels down into the emitter as `on` falls, and the blade light falls with `on^1.5`. Look at the 22.85 and 22.90 stills for a travelling tip, not a uniform fade.
- **Check:** QA-VIS-02

### L03-0084 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Effect manifests with stable identifiers and explicit units.md`
- **Gist:** Describe an effect as a versioned manifest with stable ids and explicit units; separate authored constants from runtime state; reject unknown or ambiguous fields.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderData324 `fx` child (row ids PIN_PALM, PUSH_WAVE, CATCH_RING, STROKE_A…), `version = 324`; C7 §6
- **How:** Rows keep stable ids that the QA log, the build log and reconciliation can cite; every time field states its clock (τ or real) and every size its unit (studs × sV); the validator rejects an unknown field rather than ignoring it, so a misspelt `ringFadeAbove` cannot pass silently.
- **Check:** QA-CON-05

### L03-0085 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Elastic recoil in magical constructs.md`
- **Gist:** A construct's recoil should flex around a stable anchor and stay subordinate, never crossing the opponent as if it were a second attack.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — constructs (Green Lantern); none in this cut.
- **Check:** —

### L03-0086 · FX-BLADE, FX-PIN, FX-PUSH, FX-CATCH, FX-HOLD
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Energy transfer joints and contact sockets.md`
- **Gist:** Design where energy meets a body or surface: align to the hand, orient caps to the contact normal, and decide what happens if the owner vanishes.
- **Verdict:** APPLIED
- **Applies to:** the blade emitter socket (hilt −Z 1.15 through `C.Blade(τ)` with the `Wrist` channel, C2 §4.1–4.2); palm sockets `palm_L`; `HOLD_RINGS` palm → opponent `Torso`; `ceilRipple` on the ceiling normal
- **How:** The note's named failure, a gap opening during a wrist turn because the effect follows the forearm, is exactly what the new wrist channel risks: the Beams must take their emitter from the hilt CFrame after the wrist is applied, never from `RightArm`. Palm rings sit at `palm_L`, the ceiling ripple lies on (0, −1, 0), and if a double is destroyed mid-cut its rows die with it rather than re-attaching to a replacement.
- **Check:** QA-ANI-12, QA-VIS-02

### L03-0087 · FX-PIN, FX-PUSH, FX-IMPACT-WALL, S01
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Environmental response without fabricated destruction.md`
- **Gist:** Environmental responses (dust, glow, marks) should come from real surfaces and follow the event, without implying destruction the game does not perform.
- **Verdict:** APPLIED
- **Applies to:** `PIN_CEIL` dust/grit and `PIN_DENT`; T4/T5 wall dents; scorch props; panel-death sparks (S01); `dustFront` floor sweeps; C4 §4.2, §6.4–6.6
- **How:** Every response comes from the surface the event touches: ceiling dust from K-03's point, wall dents at K-04a/b, floor fronts where the push front reaches z 14.7…22.0, scorch where a bolt ends. All are cosmetic, inside the remote set at O, and gone at the restore; no map geometry is touched.
- **Check:** QA-LIF-02, QA-VIS-02

### L03-0088 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Flipbook temporal sampling and atlas assembly.md`
- **Gist:** Pick flipbook frames around phase landmarks, keep master frames, record the time-to-cell mapping, and respect OneShot's lifetime-spanning playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — authoring a new atlas; none is made (no uploads). Playback of the existing one is L03-0048.
- **Check:** —

### L03-0089 · FX-STROKE, K-02, FX-IMPACT-WALL
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Fragment velocity families that explain force.md`
- **Gist:** Split debris into families (heavy carriers, medium links, fine agitation) so force reads; fine bits must not outrun the attack or fake contacts.
- **Verdict:** APPLIED
- **Applies to:** `STROKE_A` (34 sparks, 10 embers), `STROKE_SMOKE`, `STROKE_FLOOR`; K-02 crate stack (16 sparks, 6 embers, 5 smoke, 3 dust); C4 §6.4, §6.10
- **How:** The stroke stack has three families: fast sparks along d₅ (direction), slower embers that fall and cool (weight), smoke that rises (aftermath). Constraint on all three: no fine spark reaches the opponent's head or flies against the blade's arrival direction, and none lands on a body (QA-VFX-07).
- **Check:** QA-VFX-07, QA-VIS-02

### L03-0090 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Generated concepts versus approved runtime textures.md`
- **Gist:** AI-generated images and videos are concepts, not runtime textures; a usable texture needs a defined role, clean alpha, stable framing and a verified consumer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no generated texture enters the cut; only the 13 existing keys of C4 §1.3.
- **Check:** —

### L03-0091 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Geometry Nodes graph contracts and version probes.md`
- **Gist:** Treat an AI-written Geometry Nodes graph as an interface with named inputs and outputs, probe the installed version, and fail closed on missing nodes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Geometry Nodes work.
- **Check:** —

### L03-0092 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\INDEX.md`
- **Gist:** Index of forty VFX construction and AI-authoring studies, with the primary sources consulted and their version limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0073…0113.
- **Check:** —

### L03-0093 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Interrupted effect endings as authored states.md`
- **Gist:** Design separate endings for success, cancellation and anchor loss; essential cues end promptly, harmless residue may fade, replacement actors stay untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderDirector324 interrupt path; QA-LIF-03 interrupts at 2.0, 4.31, 13.2, 14.07, 19.31, 23.0
- **How:** An interrupt is its own ending: the blade, blade light, rim and impact light go to 0 at once; `VaderBlur324.Size` 0 and `VaderGrade324` removed; Lighting, Atmosphere and Sky restored. At 13.2 (inside the slow) and 14.07 (inside the hold) nothing may be left frozen; at 4.31 the half-grown blade must not finish growing. A respawned player's new character gets nothing of ours.
- **Check:** QA-LIF-03, QA-LIF-02

### L03-0094 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Lens artifacts confined to cinematic purpose.md`
- **Gist:** Use lens treatments only where a shot needs them, respect each post-effect class's placement rules, restore exactly, and never make vital cues depend on them.
- **Verdict:** CONSTRAINT
- **Applies to:** `VaderBlur324` (≤ 3.0, ≤ 0.30 s, only on the Force pulses), `VaderGrade324`, `VaderBloom324` (Threshold 1.30); C4 §5.3, §7.2; QA-ACC-01
- **How:** Blur exists only for the four Force pulses (pin 1.5, push 3.0, catch 2.5, throw 1.5) and is dropped with ReducedFlashes, so no beat depends on it: each Force beat also has its rings, dust and the bodies' reactions. Post objects are ours, parented where their class requires, and restored exactly; the map's own post effects are disabled and restored, never edited.
- **Check:** QA-ACC-01, QA-LIF-02

### L03-0095 · FX-BLADE, FX-STROKE, S02
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Luminous cores with readable internal structure.md`
- **Gist:** Brightness erases structure: give hot effects a compact peak, a coloured body and a darker interval, check grayscale, and keep the peak frame brightest.
- **Verdict:** APPLIED
- **Applies to:** `bladeCore` (255, 200, 195; LightEmission 1; Brightness 1.4: the only layer above Bloom Threshold 1.30); `bladeGlow`/`bladeHalo`; `STROKE_A`; QA-CAM-11, QA-VFX-06
- **How:** The blade is built as the note asks: a thin pale peak, a red body, a darker red air, and nothing white (no colour with all channels ≥ 230). The ignition frame is checked for the blade being the brightest region (QA-CAM-11), the stroke frame for zebra ≤ 0.5 %. The same stills are taken with Bloom off, where the blade must still read as core plus body.
- **Check:** QA-CAM-11, QA-VFX-06

### L03-0096 · FX-IMPACT-WALL, FX-STROKE
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Material transitions from flame to smoke to ash.md`
- **Gist:** End fire by changing material over time, flame to smoke to sparse remnants, from the same place and direction, so the residue reads harmless.
- **Verdict:** REFERENCE
- **Applies to:** embers cooling 255, 176, 90 → 196, 100, 40 (never into red); `scorchSmoke`; C4 §6.4
- **How:** Bolt impacts end as glint → embers cooling in orange → grey smoke rising from the same point. Look at the K-02 crate stills from 8.05 to 8.8 for that order.
- **Check:** QA-VFX-07

### L03-0097 · K-01, K-05, S08, S11
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Negative space channels inside radial bursts.md`
- **Gist:** Design a burst's empty channels first (attacker to contact, around the target's outline, between lobes) so the action stays findable from every view.
- **Verdict:** APPLIED
- **Applies to:** hollow `ring_soft`/`ring_sharp` palm rings (C4 §8); the palm–opponent channel at the clash frame; d₅ spark direction; QA-CAM-10
- **How:** The palm rings are hollow, so the palm is never covered; the hold rings fly palm → torso and leave the head clear; at 14.05 the blade passes 0.073 screen units from the palm and never across it (C1 §4.5); the stroke sparks fan down-forward, leaving both faces and the blade-on-guard silhouette empty. The palm channel is probed: QA-CAM-10's ray test.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0098 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Offline lints for effect artifact readiness.md`
- **Gist:** Lint effect artifacts offline (structure, resources, lifecycle, assumptions, review status), parse code with a real parser, and prove the lint against broken fixtures.
- **Verdict:** CONSTRAINT
- **Applies to:** staged sources in `RobloxGames/Pending324/vader324/` (C7 §11 manifest); C4 receipt R15 (`stylua` parse)
- **How:** Every staged Luau file and data block is parsed with a real parser (stylua/selene) before install, ids are checked against the allow-list, and each FX row's lifecycle (birth, end, cleanup owner) is present. The lint's broken fixtures join C8's known-bad controls; a passing lint means "structurally ready", not "reviewed".
- **Check:** QA-CON-05

### L03-0099 · S01, S04
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Parameter search with fixed cameras and controlled variants.md`
- **Gist:** Search parameters in a small, explainable family with fixed camera, timing, background and seed, criteria set beforehand, robustness re-checked across cameras.
- **Verdict:** REFERENCE
- **Applies to:** G1 knobs: ExposureCompensation (−0.4…0, nominal −0.10), Atmosphere Density (0.25–0.45, nominal 0.36); C4 §5.1–5.2
- **How:** Each knob is searched with its criterion written first ("the defenders read as silhouettes in the S01 still at 2.90"; "haze never swallows a defender at 20 studs in S04"), three values at a fixed lens, then re-checked from S12.
- **Check:** QA-VIS-02

### L03-0100 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\ParticleEmitter compilers with bounded property contracts.md`
- **Gist:** Compile emitters from an allowlisted contract: separate continuous layers from bursts, key bursts to event ids, state follow behaviour, verify asset readiness.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 PRESETS → emitter properties; C4 §11.1–11.2
- **How:** Streams (aura, hall haze, fog, `PIN_HOLD`, `HOLD_*`, `THROW_AIR`, `SKID`) carry rate keys and a stop rule; bursts are keyed to named events (D1–D5, K-02…K-06, pin, push, catch, throw, stroke). Follow behaviour is explicit: only `bladeEndOn` is `LockedToPart`; everything else is world-space after birth. Only allow-listed properties are written.
- **Check:** QA-CON-05, QA-VFX-01

### L03-0101 · B4, B7
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Phase portraits for charging resonance.md`
- **Gist:** Escalate a charge through several coordinated variables rather than scale alone, keep the release distinct from any pulse, and design a clean transition into release.
- **Verdict:** REFERENCE
- **Applies to:** the push wind (11.40–11.7167, with the 10-frame tension hold) and aura peak ramp (11.70 → 11.80); the held wind-up (18.85–19.1833); C2 §5.4, §5.7
- **How:** Both of Vader's "charges" escalate through body, aura and sound together rather than growing an effect: the push loads the torso 8°, the aura body rate climbs 9 → 15/τs, and the release (thrust 11.80) is a different event from the build. The wind-up builds by stillness and the C5 hush, not by a glow.
- **Check:** QA-AUD-03, QA-VIS-01

### L03-0102 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Procedural cross sections and taper preservation.md`
- **Gist:** A curve-built mesh needs an explicit cross-section and taper, or it twists, collapses or reads as the wrong material even with a correct centreline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX — curve-built meshes; the blade's taper is Beam `Width0`/`Width1` (0.10 → 0.085, C4 §2.2).
- **Check:** —

### L03-0103 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Reference evidence cards before effect reconstruction.md`
- **Gist:** Before rebuilding a reference effect, record an evidence card of source, version, interval, review mode, camera motion, landmarks and open questions.
- **Verdict:** CONSTRAINT
- **Applies to:** C4/C6 receipts (R13 *Rogue One*: memory/description only; R3 Tantive IV corridor sheet, sampled frames, provenance unverified); QA-VIS
- **How:** The aura and the hallway are rebuilt from M1, which the vault holds only as memory: every chapter labels it so, and no value may claim to be measured from the film. Effects borrowed from the corridor sheet (narrow bolts, haze reveals) cite the sheet and its interval (28–43 s) with its fan-upload limitation.
- **Check:** QA-VIS-01

### L03-0104 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Regression galleries and evidence-based promotion.md`
- **Gist:** Promote effects through labelled evidence states (proposal, offline, export, isolated preview, reviewed gameplay), keep baselines and failures, and never average away blocking defects.
- **Verdict:** REFERENCE
- **Applies to:** C8 §10 evidence pack; v264 baseline (`Blender/Vader264/out/previews/fx_sheet.png`)
- **How:** The evidence pack keeps v264's failed tube blade and arc sheet as the baseline the new blade is shown beside, and each effect carries its state (offline-checked, isolated preview, reviewed in shot). One blocking defect (a red spark on a body) fails the effect regardless of other scores.
- **Check:** QA-VIS-01

### L03-0105 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Resumable authoring after failed tool calls.md`
- **Gist:** Checkpoint authoring stages with evidence; after a failed or timed-out call, inspect the actual state before retrying so nothing is doubled or deleted.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C exact-string insertions into `UltimateConfig101`, `UltimateClient101`, `Cutscenes324`, `CinemaCues264`, `AssetStreaming310` (brief §1.3); backups `_pre324y`
- **How:** These five scripts are shared with Battle Beast 324. After any failed or timed-out Studio call, the integrator re-reads the script before retrying, so the `-- 324y` block or the `Q.Vader324` table is never inserted twice and the BB rows are never lost. Proposal for C7: each insertion is guarded by a search for its marker string (insert only if absent), and the post-write compile check records the FNV of the result.
- **Check:** QA-CON-05, QA-CON-04

### L03-0106 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Simulation caches and baked output provenance.md`
- **Gist:** Treat a simulation bake as a derived artifact with recorded scene revision, range, settings and output; never mix stale and fresh cache frames.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no simulation bakes.
- **Check:** —

### L03-0107 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Stable point identity for deterministic variation.md`
- **Gist:** A seed gives stable variation only when the elements receiving random values keep stable identities; never change seed and tested parameter together.
- **Verdict:** CONSTRAINT
- **Applies to:** bolt ids B01–B20 and D1–D5 (C3 §4.1); FX row ids; per-row seeds
- **How:** Variation is keyed to stable ids (bolt id, row id), never to list position, so adding a bolt in reconciliation does not reshuffle the existing sparks. When a row is retuned at G1, its seed stays fixed for that comparison.
- **Check:** QA-FPS-03

### L03-0108 · FX-BLADE, FX-AURA-FLICKER, FX-BOLT
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Style grammar for heroes sharing one color.md`
- **Gist:** Heroes sharing a colour family need identity from contour, motion, edge texture, organisation and ending behaviour; test with a neutral colour before restoring the palette.
- **Verdict:** APPLIED
- **Applies to:** the three reds inside this cut: blade (255, 40, 34), strobes (205, 24, 18 / light 255, 30, 24), bolts (255, 78, 40 glow); C4 §1.2
- **How:** Inside one cut, three red things must stay distinct: the blade is a steady line that moves with his hand, the strobes are fixed pools that pulse on real t, the bolts are short travelling dashes. They differ in contour, motion and lifetime, not just hue. Proposal for C4: at G1 render the S04/S05 stills once with all three set to neutral grey; if the blade cannot be told from a strobe by shape and motion, fix the shape before the colour.
- **Check:** QA-VIS-02

### L03-0109 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Texture pass baking without accidental lighting.md`
- **Gist:** Decide what each baked map represents, keep lighting out of albedo, and verify target images and conventions rather than trusting a successful bake.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no texture baking.
- **Check:** —

### L03-0110 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Torsion and release in vortex columns.md`
- **Gist:** A vortex reads as one twisting volume when rotational phase varies with height around a stable axis, releasing stored twist outward.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — vortex and tornado effects; nothing in the corridor twists.
- **Check:** —

### L03-0111 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Trail compilers with path probes and reset fixtures.md`
- **Gist:** A trail plan must describe recorded history: attachment pair, lifetime, discontinuity policy and reset on relocation or reuse, proven with path fixtures.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** SaberTrailPolicy133 and brief §1.2-4: no `Trail` instances in this cut (QA-CON-05 scans for them). The bolts are fixed-length Beams repositioned each frame, so no history needs resetting.
- **Check:** QA-CON-05

### L03-0112 · B4, S07, FX-PUSH
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Traveling pressure fronts across geometry.md`
- **Gist:** A pressure wave should advance as one coherent front, with local responses only on real surfaces as it reaches them, never a flat ring sliding through steps.
- **Verdict:** APPLIED
- **Applies to:** `PUSH_WAVE` (rings flying +z at 34–46 studs/s), `PUSH_FLOOR_1…4` at 11.8333/11.8833/11.9500/12.0167 (z 14.7/16.7/19.4/22.0), `PUSH_DROP` strobes (11.84–11.96), T4/T5 walls 12.05/12.10; C4 §6.6
- **How:** C4 built the push exactly this way: one front at 40 studs/s from VB, local responses fired when the front reaches each z (floor dust and ripples, then E5/E6 choking as it passes, then the troopers hitting the walls). The note adds the check: in the S07 still sequence the floor fronts must appear in order down the hall, never all at once, and the ring corridor must not pass through the bulkhead pillars at z 17.2 as if they were painted.
- **Check:** QA-VIS-02, QA-ANI-18

### L03-0113 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\VFXForge capability verification without invented commands.md`
- **Gist:** Research VFX Forge as zilibobi's plugin, keep publisher claims, local package, active plugin and runtime module as separate records, and never invent commands.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the identity record is L03-0009 and the runtime boundary L03-0005/L03-0175.
- **Check:** —

## 03 VFX\Cinematic Atlas\VFX appearance refinement lab

### L03-0114 · FX-BOLT
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A stronger trail body can compete with its moving head.md`
- **Gist:** A heavier trail body competes with the moving head that marks the current position; give each layer one job and keep the active cue dominant.
- **Verdict:** APPLIED
- **Applies to:** bolt Beams (C4 §6.2): `boltCore` transparency 0.6 at the tail → 0.05 from 80 % to the head; `boltGlow` 0.85 → 0.35; head-to-tail width 1 → 0.4
- **How:** The bolt's head is the current position and carries the brightest, widest value; the 2.4-stud body tapers and fades behind it, so in a still the eye finds where the bolt is now, not where it was. Bolt speed is C3's (96 incoming, 122 deflected); at 1.6–2.0 studs per frame the head stays the dominant cue.
- **Check:** QA-VIS-02

### L03-0115 · FX-BOLT
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A wider streak can make its beads more obvious.md`
- **Gist:** Widening a segmented trail made it fuller but left the beads; width answers thinness, not discontinuity, which needs a different construction.
- **Verdict:** REFERENCE
- **Applies to:** bolt construction (one continuous Beam pair, Segments 2) vs a segmented trail
- **How:** Beads cannot arise: a bolt is one continuous Beam, not deposited segments. If a bolt reads too thin at S04's distance, width is the right knob (glow 0.24); if it reads broken, the cause is elsewhere (texture, frame rate), not width.
- **Check:** QA-VIS-02

### L03-0116 · FX-DEACTIVATE, FX-STROKE
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\An unchanged cleanup clock can have a different visible tail.md`
- **Gist:** A wider effect seemed to linger with unchanged lifetime; log separately when the source stops, when attention is released and when cleanup ends.
- **Verdict:** REFERENCE
- **Applies to:** the end sequence: blade off 22.95, rim off 22.95, aura residue to ~25.0, last strobe 23.60, cover 24.30; the stroke stack (flare 0.08 s, ring 0.20 s, smoke to ~1.6 τ-s)
- **How:** C8 logs three times per effect: source stop, attention release (when the eye leaves it), cleanup. The stroke smoke must have released attention by the collapse (20.10) even though it lives longer.
- **Check:** QA-VIS-02

### L03-0117 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\Ask an AI appearance assistant for a comparison and a verdict.md`
- **Gist:** Give an AI appearance task one defect and one constrained change, demand a comparison able to disprove it, and report mixed verdicts visually.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the review-packet discipline is L03-0004 and L03-0073.
- **Check:** —

### L03-0118 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\INDEX.md`
- **Gist:** Index of the trail-width appearance lab: one width change, fuller but still beaded, contrast unresolved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0114…0120.
- **Check:** —

### L03-0119 · FX-AURA-HAZE, FX-PIN, FX-PUSH
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\More coverage does not solve a weak light-background tail.md`
- **Gist:** More coverage did not rescue a pale tail on a light field; contrast is a value problem, and LightEmission blends rather than illuminates.
- **Verdict:** APPLIED
- **Applies to:** `AURA_BODY`/`AURA_FEET` (grey, LightInfluence 1), `AURA_SHADOW` (near-black, LightInfluence 0, LightEmission 0), Force dark rings; C4 §3.2
- **How:** C4's aura relies on exactly this: emissive haze would glow in the dark and make him glow (banned), so the haze is lit-only grey that appears where the blade or a strobe falls on it, and a separate near-black layer with normal blending supplies the darkness. If a layer fails to read, the fix is its value against its actual background (the spill in S01/S12, strobe-lit haze in S05/S10), not more particles.
- **Check:** QA-VFX-08, QA-VIS-02

### L03-0120 · FX-BLADE, FX-BOLT, S02, S04
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\The same width reads differently after minification.md`
- **Gist:** Effects read differently when small; judge at real display size, keep native evidence too, and let quality tiers preserve meaning rather than just scale down.
- **Verdict:** APPLIED
- **Applies to:** the blade at 22–35 studs (C4 §2.5: at 1080p inside the 864-px letterbox the core is ~7 px, the halo ~59 px); bolts at S04 distance; Low tier (C4 §5.5); QA-VIS-02
- **How:** The far shots are judged at real display size inside the letterbox (a 1080p frame and a phone-size frame), not from enlarged crops: the S04 deflection flares must still mark each D at 35 studs. Low tier keeps the blade, its light and the strobe timing unchanged and thins only particles, so its meaning survives.
- **Check:** QA-VIS-02, QA-ACC-06

## 01 Cutscenes\Cinematic Atlas\Visual studies

### L03-0121 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Doctor Fate - gesture symbol and dimensional layering.md`
- **Gist:** Sampled trailer stills show Doctor Fate's magic at hand, body and emblem scales in several colours, so one preset cannot describe it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — sigil magic in several colours; the gesture grammar that transfers is in L03-0012.
- **Check:** —

### L03-0122 · K-07, FX-AURA-HAZE
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Gemini Skins - separating costume identity from active energy.md`
- **Gist:** Sampled showcase stills separate persistent costume accents from temporary action energy; a broad ground-level field must not hide feet and contact points.
- **Verdict:** APPLIED
- **Applies to:** `AURA_FEET` (Box 3.2 × 0.2 × 3.2 at y 0.15, below the knees), `STEP_nn`; K-07 plants; S05, S10a/b
- **How:** The ground mist he walks out of is exactly a broad ground-level field, so it must not hide the soles that prove the plants. Proposal for C8: add effects-on stills at two footfalls in S05 (8.20, 8.95) and S10b (17.55, 18.30) where the planting sole must be distinguishable from the mist; if not, lower `AURA_FEET` birth transparency floor by 0.02 at a time.
- **Check:** QA-ANI-05, QA-VIS-02

### L03-0123 · S01, S04, S10
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Honor and Glory - heavy silhouettes and shield readability.md`
- **Gist:** Sampled film stills: weight reads from mass hierarchy, support changes, compression and settling rather than slow motion; one stable costume landmark links close and wide shots.
- **Verdict:** APPLIED
- **Applies to:** S04 (warm muzzle flashes near the lens, silhouettes behind); the walk's weight (C2 §5.1, §5.3); the helmet as the landmark from S02 to S03 to S10b
- **How:** Two lessons apply: weight comes from support and settling, so his heaviness is the 0.05 footfall dip and the stamp, not slowness; and warm firing close to the viewer can coexist with readable silhouettes behind it, which is S04's composition (muzzles at T4/T5 in the foreground, his silhouette down the lane). The helmet's simple dome is the landmark that links every scale.
- **Check:** QA-VIS-02

### L03-0124 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\INDEX.md`
- **Gist:** Index of four detailed sampled visual studies and six scouting cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0121…0131.
- **Check:** —

### L03-0125 · S02, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Metroid Dread - small playable silhouettes and clear threat contrast.md`
- **Gist:** Sampled trailer stills: a small figure stays identifiable when one strong cue survives and effects leave its silhouette clear.
- **Verdict:** REFERENCE
- **Applies to:** Vader small in frame (S02 at ~22 studs, S04 at ~35 studs)
- **How:** When he is small, one cue must survive: the blade line plus the helmet dome against strobe-lit haze. Look at the S04 opening still: if the aura merges his outline with the dark, thin the body haze in that shot before brightening anything.
- **Check:** QA-VIS-02

### L03-0126 · K-05, S11
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Still Here - ribbon identity and controlled brightness.md`
- **Gist:** Sampled film stills: a ribbon reads through a broad directional body with sparse strands and gaps; extreme flashes stay brief, bounded and come after direction is understood.
- **Verdict:** APPLIED
- **Applies to:** `FLASH_STROKE` (2 latched frames at 0.80/0.86 transparency), `STROKE_A`; the 20-frame held wind-up before it; C4 §7.1
- **How:** The cut's one bright release comes after direction is understood: the wind-up holds 18.85–19.1833 so the audience knows where the blade will fall, the stroke takes 7 frames, and only then the warm-red frames fire for two frames, bounded to ≥ 0.75 transparency and never white. The note's "energy kept away from the face" matches d₅ sending sparks away from both heads.
- **Check:** QA-VFX-02, QA-VFX-06

### L03-0127 · B2, S02, S03, FX-IGNITE
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Call - turning a small ignition into directional flight.md`
- **Gist:** Sampled film stills: a launch escalates from a small face cue, to a distant positional beat, to a flight shape aligned with the body.
- **Verdict:** APPLIED
- **Applies to:** the ignition reveal (S02, 4.30, ~22 studs) and the mask close-up (S03, 4.90–6.40); QA-CAM-11
- **How:** Our reveal uses the same three scales in a different order: a small light in a dark landscape (the ignition far down the hall, in the centre third), then the body-sized shape it reveals (silhouette, cape, haze), then the face-sized cue (S03: the mask lit red from below, the 5.60 head turn). Each scale has one job and the small ignition is the brightest thing on screen.
- **Check:** QA-CAM-11, QA-VIS-02

### L03-0128 · S01, S02, S06, FX-PIN
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Hex - graphic magic that follows a readable gesture.md`
- **Gist:** Sampled film stills: an effect reads when it grows from a readable gesture, keeps empty space, and lets its outline and core decay differently.
- **Verdict:** APPLIED
- **Applies to:** S01/S12 (the door spill separating silhouettes), S02 (E3's rim behind V0); the Force rows growing from `palm_L`; C4 §4.3, §4.5
- **How:** The study's best point for this cut: the environment separates the silhouette before any aura is asked to. The door spill backlights the defenders and the opponent (S01), E3 rims his back before the ignition (S02), and only then does the aura add darkness. Every Force effect starts at the open palm and leaves its centre empty.
- **Check:** QA-VIS-02, QA-CAM-10

### L03-0129 · S02, S03, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Witcher 4 tech demo - visual continuity across world scales.md`
- **Gist:** Sampled tech-demo stills: a change of scale stays followable when one anchor (a hero, prop, route or landmark) links close detail to the wide view.
- **Verdict:** REFERENCE
- **Applies to:** cuts S02 → S03 (22 → 4 studs) and S03 → S04 (4 → 35 studs)
- **How:** The blade is the anchor across these jumps: the same red line at the same screen side (his right) in all three shots. Check the 4.90 and 6.40 boundary stills.
- **Check:** QA-CAM-01

### L03-0130 · S07
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Warframe 1999 gameplay trailer - effect density in occupied scenes.md`
- **Gist:** Sampled trailer stills raise the density question: add effect layers one at a time and record the first that hides the target or attack direction.
- **Verdict:** REFERENCE
- **Applies to:** S07 (busiest frame: ≈ 265 live particles at 10.30–12.30, C4 §9)
- **How:** Same procedure as L03-0068, applied to the push: add wave, air streaks, floor fronts and wall stacks one at a time on the S07 still and record the first that hides T4/T5's flight or the far charge at 12.25.
- **Check:** QA-VIS-02

### L03-0131 · S07, S08, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Welcome to Noxus - alternate action and political staging.md`
- **Gist:** Sampled film stills: alternate wide spatial context with precise hand or face detail, setting up the route before the gesture and returning wide to explain results.
- **Verdict:** REFERENCE
- **Applies to:** the S07 wide (route: the opponent breaking from the door) → S08 orbit (the palm) → S09 (the throw's result)
- **How:** S07 shows the route of the charge before S08's gesture, and S09 widens enough for the flight to TL to read. Look at whether the 12.25 charge start is visible in S07's far background.
- **Check:** QA-VIS-02

## 04 Characters and Pop Culture\Directed Production\Character Direction

### L03-0132 · B2, B3
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\01 Batman - direct the approach before the gadget.md`
- **Gist:** Batman study (sampled stills): show the decision before the gadget, give the grapple a chosen anchor, and ledger the descent into a supported landing with a named foot.
- **Verdict:** REFERENCE
- **Applies to:** the head turn at 5.60 before the first step at 6.15 (C2 §5.2)
- **How:** The decision precedes the action: the helmet lifts and turns 7° toward T4/T5, the look takes over at 6.15, and only then does the walk begin. Check that the turn reads in S03 before the cut to S04.
- **Check:** QA-ANI-18

### L03-0133 · B7, S11
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\02 Flash - speed needs a geography reset.md`
- **Gist:** Flash study (sampled stills): speed must show start, route, target and end with a wide geography reset, and the final punch stays at full speed.
- **Verdict:** REFERENCE
- **Applies to:** the stroke at full speed (rate 1 from 14.10; slow motion only 12.85–13.90); S11 medium-wide
- **How:** The transferable rule is the finish: the decisive strike is never slowed (the owner's Flash v254 rule and brief §1.2-6). S11 is medium-wide so both full bodies read; the hit-stop, not slow motion, carries the weight.
- **Check:** QA-FPS-02

### L03-0134 · B7, K-05
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\03 Superman - flight separation and ethical framing.md`
- **Gist:** Superman study (sampled stills): flight poses differ for approach, braking and bracing; stage contact with minimal overlap, then restore separation to read consequence.
- **Verdict:** REFERENCE
- **Applies to:** K-05 (tip 0.27 past the guard plane, 0.03 short of the chest front, C2 §5.7); the follow-through retreat
- **How:** Contact is staged with minimal overlap and then separation returns: after the hold the blade only retreats (tip at z 28.50 by 18.6167, 2 studs in front), so the consequence (the collapse) reads without the blade inside the body.
- **Check:** QA-ANI-12, QA-VFX-07

### L03-0135 · B4, B6, K-04, K-06
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\04 Hulk - land somewhere meaningful.md`
- **Gist:** Hulk study (sampled stills): force needs a destination; plan landing place, facing and footprint, never snap the root afterwards, and order impact layers after contact.
- **Verdict:** APPLIED
- **Applies to:** the throw to TL (lands 15.00, declared skid 1.0 along +z, rest 15.35); T4/T5 into the walls (K-04 12.05/12.10); T3's drop (12.45); FX `LAND`, `SKID`, `T4_WALL`/`T5_WALL`; QA-ANI-06
- **How:** Every Force consequence has a destination planned before the motion: the opponent's back and hip land at TL facing −z (so the kneel-rise faces Vader), T4/T5 hit marked wall points and fall to rest, T3 drops behind him. Dust, sparks and dents fire on those contact frames, after contact, and no root snaps afterwards.
- **Check:** QA-ANI-06, QA-ANI-14

### L03-0136 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\05 Spider-Man - web anchors and action handoffs.md`
- **Gist:** Spider-Man study (sampled stills): show each anchor before relying on it, chain notice, act, release and arrive, and end every acrobatic phrase in a pose that starts the next.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — web anchors and acrobatics.
- **Check:** —

### L03-0137 · B3, D1–D5
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\06 Wolverine - pressure with readable recovery.md`
- **Gist:** Wolverine study (sampled stills): pressure needs a different intention per strike, a stable camera reference, distinct active and recovering arms, and weight-bearing steps.
- **Verdict:** REFERENCE
- **Applies to:** the five deflections (C2 §5.3: ACROSS, HIGH, BACK, LOW, HIGH); S05 lateral tracking
- **How:** Each deflection has its own plane and intention (D3 is the one that sends the bolt back), the S05 lens tracks at his pace as the stable reference, and the walk legs keep bearing weight under every blade move. Look at whether D2 and D5 (both HIGH) read as distinct in S04 vs S05.
- **Check:** QA-VIS-01

### L03-0138 · T1–T5, FX-MUZZLE
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\07 Iron Man - direct the weapon system.md`
- **Gist:** Iron Man study (sampled stills): technology reads as a system when each weapon answers a visible situation, with commitment scaled to the weapon and exact origins.
- **Verdict:** REFERENCE
- **Applies to:** the troopers' blasters (C3 §3, §4.1: muzzle witnesses, cadence); `muzzleFlare`
- **How:** Each bolt leaves an exact `muzzle` witness, and the fire cadence tells a story (eight bolts in the opening second, thinning as they lose heart). The muzzle flare sits at that witness on the fire frame, never at a root.
- **Check:** QA-VIS-02

### L03-0139 · B5, B6, S08, S09, S12
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\08 Omni-Man - held threat and the cost of motion.md`
- **Gist:** Omni-Man study (sampled stills): a held image stays active through unequal intention and distance; constant idling kills hierarchy, and the burst must change the relationship.
- **Verdict:** APPLIED
- **Applies to:** the Force hold (14.10–14.65: the opponent strains, Vader still with a 0.6° 3 Hz tremor); the final image (20.20–24.30); `HOLD_RINGS`, `HOLD_BODY`; C2 §5.6, §5.8
- **How:** The hold is a held image made active by unequal intention: the suspended opponent fights (micro-tremor ≤ 2°, strain wisps), Vader refuses to move beyond a tiny effort tremor. Neither idles. The flick at 14.65 changes the relationship (held → thrown). The same logic governs S12: he breathes and lifts his head once (21.40); nothing else moves until the blade goes out.
- **Check:** QA-ANI-19, QA-VIS-01

### L03-0140 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\09 Larfleeze - possessive acting without an orange recolor.md`
- **Gist:** Larfleeze study (static cover only; the animation lead was unavailable): make possession readable before power; the mesh-construct exception stays Green Lantern's alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — possession acting; the mesh exception does not extend to Vader.
- **Check:** —

### L03-0141 · global
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\10 Source ledger and character acceptance brief.md`
- **Gist:** Source ledger for the character studies (all sampled stills) plus a production prompt: objective first, per-phrase ledger, effects-off pass, target-side review.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §8 QA-VIS passes; S10a (over the opponent's shoulder); the hit player's experience (brief §3.2)
- **How:** Two review rules bind: an effects-off pass at normal speed from the shot cameras, and a target-side review, because the audience is the hit player. S01 and S10a are the target-side shots; the clash and the stroke are also reviewed with the opponent at scales 0.8 and 2.0.
- **Check:** QA-VIS-01, QA-ANI-10

### L03-0142 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\INDEX.md`
- **Gist:** Index of nine character-direction studies by directing question, with a reading route and the Eclipse/Forge tool line.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0132…0141.
- **Check:** —

## 01 Cutscenes\Directed Production\Direction and Trailers

### L03-0143 · B0–B7, global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\01 Duration that earns its place.md`
- **Gist:** Time is earned by a change in understanding: give each beat noticing, change and receiving intervals, keep fast actions fast, and judge pacing at real time.
- **Verdict:** APPLIED
- **Applies to:** the 25.00 s length (brief §3.4, down from v264's 40 s); per-beat intervals in C2/C3
- **How:** Each beat has the three intervals: the pin is noticed (hand rises 10.05–10.2667), changes (T3 to the ceiling 10.4667–10.55) and is received (Vader walks beneath, 10.55–11.40); the catch is noticed (palm rises 13.70), changes (14.05) and is received (the hold to 14.65). Fast actions stay fast (stroke 7 frames, deflections 6). The pacing review is done at real time, never scrubbing.
- **Check:** QA-VIS-01

### L03-0144 · S00–S12, global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\02 Shot contracts and continuity ledgers.md`
- **Gist:** Give each shot a one-screen contract with start, turn and end states, name who owns travel, and keep per-object continuity ledgers with boundary stills; causal props must be visible when they act.
- **Verdict:** APPLIED
- **Applies to:** C1 §3 per-shot sections; continuity of the hilt and blade state, T3 (pinned until 12.20, visible in S07's background), the scorch props (persist to 24.60), the opponent's costume; QA-CAM-01
- **How:** Each shot has a contract (S06: start = hand rising, turn = T3 hits the ceiling, end = Vader beneath T3), and per-object ledgers carry state across cuts: blade on from 4.48 to 22.80, T3 pinned in S06 and dropping in S07, scorch marks staying where bolts hit, the opponent landing in S09 and still at TL in S10a. Boundary stills at every cut prove each.
- **Check:** QA-CAM-01, QA-VIS-02

### L03-0145 · S07, S08, S10
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\03 Directing attention between characters.md`
- **Gist:** Write an attention score of who owns each moment and what softens, keeping the decisive silhouette clear through in-betweens and at small size.
- **Verdict:** APPLIED
- **Applies to:** the attention score: Vader owns S02–S06; S07 hands attention to the far charge (12.25) after the push; S08 is shared; S10a gives the kneel-rise (16.20) to the opponent while Vader keeps walking
- **How:** When the opponent decides to charge, Vader's activity becomes less informative (blade back to a low guard, his set step small) and the far doorway has negative space. In S10a the opponent's rise owns the foreground while Vader's walk continues in the haze without accents.
- **Check:** QA-VIS-01

### L03-0146 · S01–S12
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\04 Causality and editorial bridges.md`
- **Gist:** Make shots say "because", not "then": bridge cuts by action, gaze, shape or sound, keep geography anchors, and never patch a cut with a flash.
- **Verdict:** APPLIED
- **Applies to:** the cut list (8.3); the 5.60 head turn → S04 fire; S08 → S09 at 14.10 inside the hold; QA-CAM-01
- **How:** Cuts carry a "because": the head turn toward T4/T5 motivates their fire at 6.45; the push sends the eye down the hall where the charge starts; the S09 cut happens on the frozen catch so the throw continues it. No flash is used to hide a cut (the two latched frames sit on contacts, 14.05 and 19.30, not on cuts); black is used only at the start and end.
- **Check:** QA-CAM-01, QA-VFX-02

### L03-0147 · S01, FX-AURA-FLICKER, global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\05 Set props and VFX as directed performers.md`
- **Gist:** Give story-relevant set elements and effects a response schedule, choose stillness deliberately, and stage effects with source, travel, interaction and disappearance.
- **Verdict:** APPLIED
- **Applies to:** the set's response schedule: panel banks die 1.10–2.70 (C4 §4.2), strobes from 2.50 with scheduled misses, FX-AURA-FLICKER proximity gain, `PUSH_DROP`, `CATCH_DROP`, the last strobe 23.60; crates C1/C2; the door spill
- **How:** The corridor is a performer with a schedule: lights die toward the lens, strobes fail near him (gain 0.35 within 2 studs, 2-frame stutter), lamps choke as the push passes and as the catch lands, and the last pulse outlines him. Things that do not respond (the bulkhead, the console) are still by choice.
- **Check:** QA-VIS-02, QA-VFX-03

### L03-0148 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\06 Trailer purpose and promises to the player.md`
- **Gist:** A trailer needs a stated purpose and at most three promises, each proven by honest footage, with staged cinematic material labelled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — marketing trailers; this cut is in-match presentation, not a promise to buyers.
- **Check:** —

### L03-0149 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\07 Trailer capture and the Alyx interaction study.md`
- **Gist:** Plan captures by verb and outcome with a slate, handles before and after, and one clean full take of each action.
- **Verdict:** REFERENCE
- **Applies to:** C8 §8.3 captures (slates, stills list)
- **How:** QA-VIS captures are slated with shot, real t and τ, taken with handles (e.g. 4.20–4.60 around the ignition), plus one clean full run.
- **Check:** QA-VIS-01

### L03-0150 · AU-BREATH, AU-HUM, B1, B7
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\08 Sound direction and honest audio review.md`
- **Gist:** Tie every sound to an event with a job, separate world from editorial sound, plan silences, and never certify a mix without listening.
- **Verdict:** APPLIED
- **Applies to:** C5 `Q.Vader324`: the breath before any image (2.80), the ignition as the loudest clean event so far, the hush [19.18, 19.30), the stroke stack; the listening pass; QA-AUD-03
- **How:** Each cue has a job: the relay clunks explain the panels dying, the breath reveals him before light does, the hum rises with proximity, the hush makes the stroke land. The breath is a bank approximation (no breathing asset exists), so it is certified only by a human listening pass on speakers and headphones, never by waveform; if it does not read as breathing, C5's documented fallback is used.
- **Check:** QA-AUD-03, QA-AUD-05

### L03-0151 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\09 Iteration without rushing or endless polish.md`
- **Gist:** Spend time on named uncertainties through gates (intent, layout, performance, presentation, runtime), log specific defects, change one variable, and hand off honestly.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 vertical slices (G1 and camera-only pass → composer → bodies B5–B7, then B3–B4, then B1–B2 → VFX, audio, edits, QA); 06 Build log
- **How:** The gates are the build order: geography and screen direction are reviewed with mannequins before any animation, the clash and the stroke are built and passed before the walk, and effects come last. Each pass logs specific defects with one variable changed; the final report states what was verified statically, in Edit and in Play.
- **Check:** QA-VIS-01, QA-LIF-01

### L03-0152 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\10 Director practice and production prompt.md`
- **Gist:** Four practice drills and a reusable director prompt: purpose first, an attention timeline, shot contracts, block before polish, and an evidence ledger.
- **Verdict:** REFERENCE
- **Applies to:** the brief's beat sheet and shot list (§5–6), already in this form
- **How:** The brief already states purpose per beat and per shot; the prompt is a checklist for reviewing the chapters against it, not new data.
- **Check:** —

### L03-0153 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\INDEX.md`
- **Gist:** Index of ten direction and trailer notes with their evidence scope (sampled Alyx and Animation Mentor frames; no audio or continuous review).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0143…0152.
- **Check:** —

## 02 R6 Animation\Directed Production\Eclipse and Animation

### L03-0154 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\01 Eclipse-only production with deliberate blocking.md`
- **Gist:** Eclipse-only route: write the objective, sketch five key poses with floor contacts, block whole ideas, then refine root and support before limbs and compare saved versions.
- **Verdict:** REFERENCE
- **Applies to:** Eclipse as the review tool (brief §1.2-10); C2's pose library (§3) and plant table (§5.1)
- **How:** The bodies are authored as composer data, not Eclipse clips; Eclipse is used to review key poses. The note's order still governs: key poses with floor contacts first (`V_WALK_*`, `V_CATCH`, `V_WINDUP`, `V_STROKE_CONTACT`), root and support before limbs.
- **Check:** QA-ANI-05

### L03-0155 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\02 Eclipse and Blender are three different exchanges.md`
- **Gist:** Rig import, armature export and animation sync between Eclipse and Blender are separate exchanges, each needing its own witness and explicit bone maps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Eclipse–Blender exchange in this cut.
- **Check:** —

### L03-0156 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\03 Measured Blender bridge checks and limits.md`
- **Gist:** Executed bridge checks: axis round trips pass, exact 1° and 120° FOV boundaries fail, spins survive only with intermediate samples, and an animated camera parent drifts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Blender camera or clip bridge; C1's lenses are typed in Roblox FOV directly.
- **Check:** —

### L03-0157 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\04 FPS phase timing and the cost of retiming.md`
- **Gist:** State beats in seconds with FPS, move contact-linked effects, reactions and sounds together when retiming, and never scale a whole action uniformly.
- **Verdict:** CONSTRAINT
- **Applies to:** the 60 fps grid (chapter plan §0.3); events marked F± in brief §8.3; reconciliation retimes
- **How:** Every time is in seconds on the 60 fps grid with frame numbers beside it (14.05 = frame 843). When reconciliation moves an F± event (a D within ±0.05, oppLand ±0.05), the linked rows move with it: the bolt's fire time, the deflect flare, the spark burst, the ping cue, the trooper flinch. Nothing is retimed by uniform scaling; the only time warp is the locked rate map.
- **Check:** QA-CON-02, QA-AUD-04

### L03-0158 · K-07, K-08, K-10, K-11
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\05 R6 support contacts and meaningful footwork.md`
- **Gist:** Ledger each support interval (planted, pivoting, releasing, airborne, landing), measure the right point with both per-frame and cumulative drift, and give every step a purpose.
- **Verdict:** APPLIED
- **Applies to:** C2 §5.1 footfall table (15 footfalls, heel/toe/sole windows, hard handovers where the leg is vertical); C3 plants; QA-ANI-05, QA-ANI-07
- **How:** Vader's support is ledgered per footfall with named witnesses (`heel_*`, `toe_*`, sole), measured per frame (≤ 0.05) and cumulatively (≤ 0.10), and every plant lasts ≥ 0.30 s. Each step has a purpose: the walk, the closing step at VA, the step to VB, the set step square to the charge, the gather and the stamp into the stroke, the recovery step.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0159 · B7, K-05, D1–D5
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\06 Anime accents without R6 twitching.md`
- **Gist:** Purposeful discontinuity only: build strikes back from the contact pose, drive them with the whole body, time them in seconds, and define what holds during a held impact.
- **Verdict:** APPLIED
- **Applies to:** the stroke (C2 §5.7: `V_STROKE_CONTACT` first, 7 frames, worst steps ≤ 29.3°/frame, no snap declared); the 4-frame hold; deflections arriving at rest
- **How:** The stroke was built back from its contact (blade point u 0.90 at (0.60, 2.01, 30.20) on τ 18.55), driven by the gather, the stamp and a 4 studs/s root surge, timed in seconds. During the hold everything is frozen (τ stopped), and nothing is declared as a snap because every step stays under 30°/frame.
- **Check:** QA-ANI-01, QA-ANI-09, QA-ANI-19

### L03-0160 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\07 Twitch diagnosis by the first failing stage.md`
- **Gist:** Find a twitch at its first failing stage (keys, export, runtime actor, camera, capture) before smoothing; Motor6D writers can fight, and spins and plants need their own witnesses.
- **Verdict:** CONSTRAINT
- **Applies to:** the doubles' Motor6Ds (composer writes; the double's Animator must not); the cape hinge (`CapePhysics089` vs C2's fallback `capePitch`); the hilt weld C0 (director); C2 §4.6; QA-ANI-16
- **How:** A twitch is traced stage by stage: composer data (offline), the double in Edit, the camera, the capture. Three possible second writers exist in this cut and each has one owner: joints = composer only; cape hinge = `CapePhysics089` or the fallback, never both; hilt weld = the director from `C.Blade(τ)`. Proposal for C7: G1 records a writer inventory for both doubles and T1–T5 before the first harness run.
- **Check:** QA-ANI-16, QA-ANI-01

### L03-0161 · S08, global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\08 Camera calibration and shot-to-shot continuity.md`
- **Gist:** Calibrate framing, not lens numbers; give each camera move a verb, avoid aiming at a snapping head, record cut obligations, and plan every return path.
- **Verdict:** APPLIED
- **Applies to:** C1 §4.5 clash solve (NDC targets: torso (0.75, 0.24), helmet (0.30, 0.45), palm (0.44, 0.42)); `clashByScale`; the restore path; QA-CAM-10, QA-CAM-05
- **How:** C1 calibrates the clash frame by solving for screen positions at four aspect ratios, not by copying a lens value, and gives each move a verb (S01 push-in = pressure, S08 orbit = time stretching). The camera aims at stable witnesses (the fixed aim point (3.394, 3.776, 15.461)), never at the opponent's head during the leap. The return is the lease release under black at 24.60.
- **Check:** QA-CAM-10, QA-CAM-05

### L03-0162 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\09 Actual reference review and community evidence.md`
- **Gist:** Sampled Eclipse tutorial stills and two community showcase snapshots; community reports, creator source, engine docs and inspected footage carry different evidence weight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — evidence-weight bookkeeping for Eclipse; receipts discipline is L03-0212.
- **Check:** —

### L03-0163 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\10 Director and animator production prompt.md`
- **Gist:** The vault's operating directive for directed R6 cutscenes: references, purpose, seconds-and-FPS shot ledgers, R6 rules, first-stage diagnosis, non-mesh VFX, scoped cleanup and honest delivery.
- **Verdict:** APPLIED
- **Applies to:** the whole 324 process (brief §0, §1.2, §12); C8 §11 report
- **How:** The directive is followed as written: read rules first (done in every chapter), reference receipts (C6), seconds-and-frames ledgers (every chapter), R6 rules (QA-ANI-08/09), non-mesh effects (C4), scoped cleanup (QA-LIF-02), and an honest report that separates static, Edit and Play verification and ends with "Press Ctrl+S, then Publish."
- **Check:** QA-LIF-02, QA-VIS-01

### L03-0164 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\11 Proficiency benchmark and evidence gates.md`
- **Gist:** A library does not prove skill; a progressive benchmark of small exercises with failure conditions set beforehand, A/B comparisons and honest receipts does.
- **Verdict:** REFERENCE
- **Applies to:** C8 known-good/known-bad controls (§7)
- **How:** The probes' failure conditions are written before the run (e.g. QA-ANI-01: 0 frames over 30°/frame outside declared snaps), which is the benchmark discipline applied to this cut.
- **Check:** QA-ANI-01

### L03-0165 · B4, B5, B6, S07, S09
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\12 Real reference to R6 force and recovery.md`
- **Gist:** Sampled push-pull lesson adapted to R6: brace behind a defined contact, let a first attempt meet resistance and the strategy change, and show recovery when resistance gives way.
- **Verdict:** APPLIED
- **Applies to:** the push (C2 §5.4: lunge stance, rear leg 36° back on its toe, front 22°; wind 11.40–11.55, tension hold to 11.7167, thrust 5 frames); the opponent's strain in the hold (C3 §2.4); the flick
- **How:** The push is braced behind a defined line: weight on the front foot, root lowered 0.06, torso twist 18° (≤ 25°), with the load visible during a 10-frame tension hold before the thrust. The hold is the resistance beat: the opponent pushes against an invisible grip (strain tremor) until the flick; when the grip gives, both recover visibly (the arm lowers, the root moves into the first step).
- **Check:** QA-ANI-08, QA-VIS-01

### L03-0166 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\13 Historical Bane failure study and repair order.md`
- **Gist:** A historical Bane audit passed duration and damage checks but failed joints, contacts, plants and screen direction; repair support first, then contact, then camera.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §4 headline; the repair order in Phase C
- **How:** Contract checks (Duration 25.0, DamageAt 19.30, QA-CON-01) passing says nothing about motion. The headline reports pops, plants, contacts and screen direction separately, and repairs go support (K-07/K-08…) → contact (K-01, K-05, D1–D5) → camera, never the reverse.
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
- **How:** Reason: NA-RECORD — expansion index.
- **Check:** —

## 03 VFX\Directed Production\Modeling and Cinematic VFX

### L03-0169 · S01, S04, S12
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\01 Model for the directed shot.md`
- **Gist:** Approve models from the shots that use them: three shape scales, silhouettes from the final lens, and a per-shot visibility ledger.
- **Verdict:** REFERENCE
- **Applies to:** the props seen in shot: the hilt (`DV264_Hilt`), crates C1/C2, the v120 hall parts, optional `Vader264Assets` dressing
- **How:** The hilt and crates are approved from S02/S03 and S04/S12 lenses respectively, as silhouettes in the dark, not in a bright prop viewer; dressing pieces are chosen only if a lens sees them.
- **Check:** QA-VIS-02

### L03-0170 · FX-BLADE, B7
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\02 Rigid R6 accessories and contact envelopes.md`
- **Gist:** Rigid accessories belong to one body part; test them across the hero's real pose envelope and separate intended overlap from broken fitting, never shrinking the character.
- **Verdict:** APPLIED
- **Applies to:** the hilt welded to the Right Arm (C2 §4.1: grip at the fist end face, −45° base, `Wrist`); the helmet and cape envelope (C2 §4.5); QA-ANI-12
- **How:** The hilt belongs to the right arm and is tested across every pose of the cut: blade clearance to the torso ≥ 1.32, helmet 0.53 at the wind-up top, cape 1.84. The two-handed window's hilt-on-belly frames are declared hand contacts, not fitting errors (C2 conflict 8). Nothing is scaled down to avoid clipping; the wind-up was redesigned over the right shoulder instead.
- **Check:** QA-ANI-12, QA-ANI-13

### L03-0171 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\03 Diagnose shading before rebuilding topology.md`
- **Gist:** Before rebuilding a mesh, classify the artifact (silhouette, geometry, shading, normal map or lighting) and change one variable at a time through the export pipeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no mesh is rebuilt or exported.
- **Check:** —

### L03-0172 · S04, S05, S12
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\04 Materials and UVs across camera cuts.md`
- **Gist:** A material must read as one object across cuts: keep an identity sheet, test it under the strongest planned light and the closest view, and treat metalness as a material distinction, not shine.
- **Verdict:** REFERENCE
- **Applies to:** corridor steel and crates (dark grey Metal) under strobes and the blade; `EnvironmentSpecularScale` 0.35 (C4 §5.1)
- **How:** The steel must read as the same steel under the cold panels (S01), the red strobes (S05) and the blade (S03). The strongest planned light is the K-05 impact light (2.0, range 14); check the crates and walls at 19.30 do not flare white.
- **Check:** QA-VFX-06

### L03-0173 · FX-BLADE, global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\05 Animated props and transform ownership.md`
- **Gist:** Props need a state table with one transform owner per state, release from the held pose at that exact transform, and no deferred work after cancellation.
- **Verdict:** CONSTRAINT
- **Applies to:** the hilt (states: held unlit 0–4.30, lit 4.30–22.95, held unlit to 24.60; owner = director writing the weld C0 from `C.Blade(τ)`); the costume saber (hidden by the 310 filter); scorch/dent props (owner = FX); C7 §5
- **How:** The hilt has one owner in every state and is never released (he never throws it here; the saber-throw kit work belongs to another agent). The costume saber stays hidden on the double for the whole cut. Props placed by FX are shown from their `at` time and hidden again on rewind, and nothing deferred runs after an interrupt.
- **Check:** QA-LIF-03, QA-ANI-12

### L03-0174 · S03, S04, S08, global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\06 Spatial non-mesh VFX as shot composition.md`
- **Gist:** Compose effects into the picture: protect face, acting hand and target, give near, middle and far depth distinct roles, use the smallest carrier, and recheck when cameras change.
- **Verdict:** APPLIED
- **Applies to:** C4 §8 readability audit (fit: flare ≤ 0.45·H, ring ≤ 0.55·H, dust ≤ 0.35·H); S04 depth roles; S03 mask protection
- **How:** S04 is composed in depth: near = muzzle flares and departing bolts, middle = the lane and C2, far = the deflection flares on his blade. S03 protects the mask (no particle within 0.6·sV of the head centre); S08 protects the palm and the opponent's torso. `fit = true` rows re-measure H from the live camera at each burst, so a C1 lens change can only shrink an effect.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0175 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\07 Forge cue lifecycles and retiming boundaries.md`
- **Gist:** Forge's installed runtime had Finished but no Clear; plan cues as preparation, trigger, active, residue and cleanup, keep retiming attached to landmarks, and keep restart separate from seeking.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 row lifecycle; rewind re-arm (C4 §1.4); the harness `step`/`run` commands (C8 §5.2)
- **How:** No Forge runtime is used, so "Finished ≠ residue gone" is designed around: each row has preparation, trigger, active, residue and cleanup in τ. Seeking in the harness (setting τ backwards) re-arms bursts and hides props; restarting the cut is a separate full `new()`, so a scrubbed review never leaves duplicate rings.
- **Check:** QA-FPS-03, QA-LIF-04

### L03-0176 · S01–S12, global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\08 Lighting readability and overdraw budgets.md`
- **Gist:** Light focal relationships, separate form light from energy light, budget the busiest overlap, cut decoration first, and keep a comfort-reduced version.
- **Verdict:** APPLIED
- **Applies to:** C4 §4 light programme (≤ 8 lights, ≤ 3 FX), §5.4 light per shot, §9 budget (peak ≈ 265 particles at 10.30–12.30), §5.5 ReducedFlashes
- **How:** Form light and energy light are separate: the door spill and the rim shape silhouettes, the blade and strobes are the energy. Lights are budgeted at the busiest frame (5–6 lights during the push), and the comfort-reduced version (ReducedFlashes: cosine strobes 0.35–0.75, no Blur, no flash frame) keeps every beat. "If the hero vanishes when the effect turns off" is checked by the effects-off pass: Vader must still read from the spill and strobes alone.
- **Check:** QA-VFX-04, QA-ACC-01

### L03-0177 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\09 Directed visual acceptance and production prompts.md`
- **Gist:** Define each shot's purpose and end state before judging detail, review in stages (staging, animation, materials, VFX, cut, runtime), log exact defects, and answer the reviewer questions.
- **Verdict:** REFERENCE
- **Applies to:** C8 §8.2 per-shot sign-off
- **How:** Sign-off is staged per shot (staging → animation → VFX → cut → runtime). The note still says "preserve Loco190"; that wording is stale: Movement pack 322 (owner 2026-10-21) governs locomotion, and Vader's walk is authored data anyway (open question 10).
- **Check:** QA-VIS-01

### L03-0178 · FX-BLADE, FX-STROKE
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\10 Inspected visual references and study drills.md`
- **Gist:** Two inspected official Roblox images: an explosion sheet separating peak brightness from peak area, and a beam diagram showing that endpoint orientation shapes the curve.
- **Verdict:** APPLIED
- **Applies to:** the stroke stack (flare 0.08 s brightest, smoke later and wider); the blade and bolt Beams' curvature; C4 §2.2, §6.10
- **How:** Peak brightness and peak area are separated at K-05: the 1.2-stud flare peaks on the contact frame and dies in 0.08 s, the smoke reaches its larger area a second later at low value. The beam point binds the blade: attachment orientation bends a Beam when curve sizes are non-zero, and the hilt turns with the wrist. Proposal for C4/C7: set `CurveSize0 = CurveSize1 = 0` explicitly on all blade and bolt Beams so wrist rotation can never bow the blade.
- **Check:** QA-VIS-02

### L03-0179 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\INDEX.md`
- **Gist:** Index of ten modeling and cinematic VFX studies with their evidence limits and the dated Forge "Finished without Clear" finding.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0169…0178.
- **Check:** —

## 90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19

### L03-0180 · —
- **Path:** `90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19\Scope and growth ledger.md`
- **Gist:** Vault growth accounting toward the owner's tripling request: measured baseline, literal targets and coverage gaps by area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — vault accounting.
- **Check:** —

## 03 VFX\Non-mesh Production\Design Recipes

### L03-0181 · FX-AURA-HAZE, FX-AURA-RIM, S02, S03, S10
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\02 A charge aura that preserves the fighter.md`
- **Gist:** Non-mesh aura recipe in ordered layers (perimeter, gathering, focus, ribbons, release, dissipation) that keeps face, hands and stance readable; uniform cylinders read as enclosures.
- **Verdict:** APPLIED
- **Applies to:** FX-AURA-HAZE (`AURA_FEET`, `AURA_BODY`, `AURA_SHADOW`, `AURA_WISP`, `STEP_nn`); states base/activated/peak/off (C4 §3.2); QA-VFX-08
- **How:** Vader's aura follows the recipe's rules with a dark palette: Box carriers on Parts (the recipe's BasePart requirement), negative space at the face (nothing within 0.6·sV of the head) and on the hand-to-target line, different upper and lower regions (flat mist below the knees, rising lit haze on the cape side, black at the shoulders, wisps above), and no opaque shell (every layer ≥ 0.80 transparent). C8 tests three densities (Full, Low, ReducedFlashes) at the same lens; the read must survive Low.
- **Check:** QA-VFX-08, QA-ACC-06

### L03-0182 · FX-BOLT, FX-DEFLECT
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\03 A directed beam with source travel and contact.md`
- **Gist:** Directed-beam recipe: a source collar, a travelling front and a contact corona that appears only on arrival, with no bending to stay connected.
- **Verdict:** APPLIED
- **Applies to:** the bolts (C4 §6.2: `muzzleFlare` collar, travelling 2.4-stud head, `deflectFlare` or scorch only on arrival); core and glow sharing endpoints
- **How:** Each bolt is a travelling front, not a beam stretched to its target: the muzzle flare marks the source, the head travels on C3's line, and the contact layer appears only when the head arrives (deflect flare on the blade at the D-frame, or sparks and scorch at the surface). `boltCore` and `boltGlow` share endpoints with different widths and values. A deflected bolt re-aims at the contact point on the same frame; it never bends.
- **Check:** QA-ANI-10, QA-VIS-02

### L03-0183 · D1–D5, K-05, FX-DEFLECT, FX-STROKE
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\06 Blade speed contact sparks and ground dust.md`
- **Gist:** Sword recipe: trace the real path, keep hit and miss visibly different, spark only at real contact, and raise dust only at ground events, world-relative.
- **Verdict:** APPLIED
- **Applies to:** deflection sparks (10, D3 12), K-05 sparks (34), `STROKE_FLOOR` (only if the tip is ≤ 0.4 above the floor), `STEP_nn`, `LAND`, `SKID`; C4 §6.3, §6.9, §6.10
- **How:** Sparks fire only at real contacts (the five D points, K-02, K-04, K-05, the landing) and never on a miss: the fifteen bolts that miss him pass ≥ 2.27 from his centre line with no blade spark. Dust and mist rise only at ground events from the touching part. The recipe's blade-trace layer is not taken (SaberTrailPolicy133): the blade's motion reads from its own Beams and the light it throws on the walls.
- **Check:** QA-VFX-01, QA-VIS-02

## 03 VFX\Non-mesh Production\Engine and Lifecycle

### L03-0184 · global
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\01 Specify particle birth and carrier motion separately.md`
- **Gist:** Specify particle birth, initial motion and later following separately; an anchored carrier moved by CFrame passes no velocity, sphere shapes need a BasePart, and velocity-oriented streaks fail near rest.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 carriers (anchored Parts, Size 0.2, moved by CFrame); `THROW_AIR` (`windBody`, velocity-aligned, speed-gated 6–24); Box emitters for the aura; C4 §1.1
- **How:** Carriers are anchored and moved by CFrame, so `VelocityInheritance` gives nothing: every row states its own speed and direction. Velocity-aligned streaks are gated by speed (the throw air streaks only while the opponent moves 6–24 studs/s) so they never spin at rest. Box-shaped aura emitters are parented to carrier Parts, not Attachments.
- **Check:** QA-VIS-02

## 03 VFX\Non-mesh Production\Expansion 02\Design Recipes

### L03-0185 · FX-PUSH, FX-CATCH, FX-HOLD
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\02 Shield contact and refraction-like cues.md`
- **Gist:** Non-mesh shield recipe: show the boundary, the struck point and continued protection separately; call moving highlights "refraction-like" cues, never true refraction; link effort to performance.
- **Verdict:** APPLIED
- **Applies to:** the Force distortion (C4 §6.6: dark ring 0.86–0.90 + faint edge 0.90–0.93 + `pulsePush` CC/Blur); the catch and hold (§6.7–6.8); QA-VFX-02
- **How:** This is the honest-labelling rule for our "distortion": there is no refraction; we draw the warp's edges (a dark band with a faint light rim) and add a whole-frame ColorCorrection and Blur pulse for the wave's travel time. Chapters and the owner report call it a "distortion-like wave", never refraction. The effort link transfers to the hold: the opponent's strain tremor and the hold rings run only while Vader's palm is held, and stop at the flick.
- **Check:** QA-VFX-02, QA-VIS-02

## 03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle

### L03-0186 · K-02…K-06, FX-STROKE, FX-PIN
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\02 Surface effects need contact frames and missing-hit policies.md`
- **Gist:** Surface effects need an action-specific witness, a stable contact frame with a tangent fallback, a moving-support policy and a named outcome when nothing is hit.
- **Verdict:** CONSTRAINT
- **Applies to:** contact rows: `PIN_CEIL` (K-03 normal (0, −1, 0)), `T4_WALL`/`T5_WALL` (K-04a/b, normals ∓x), `LAND` (K-06), `STROKE_FLOOR`, `STEP_nn`; the hall is static (no moving support)
- **How:** Each surface effect takes its witness from the touching part (T3's back, T4/T5's torso, the opponent's hip, the blade tip, the planting sole), never a root raycast, and its normal from the known hall surface. Missing-hit outcomes are named: `STROKE_FLOOR` is skipped if the tip is above 0.4; if a target scale moves a wall contact off its nominal point, the row uses the solved contact. The hall is static, so no moving-support policy is needed.
- **Check:** QA-ANI-10, QA-VIS-02

### L03-0187 · global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\06 Synchronize R6 attachment effects across animation and preview clocks.md`
- **Gist:** Declare every clock and frame origin, give events an authority, calibrate R6 attachment offsets per pose, separate follow from detach, and separate pose inspection from continuous playback.
- **Verdict:** CONSTRAINT
- **Applies to:** frame origin (frame 0 = real 0.00; 14.05 = 843; 19.30 = 1158); event authority (server for DamageAt, composer for τ events, director for real-t); the `emitter` witness at hilt −Z 1.15; C8 §2.3
- **How:** Clocks and origins are declared (C8's τ oracle, 60 Hz frame numbers); the server owns damage, the composer owns body events, the director owns cuts, frames and audio. The emitter and palm offsets are checked in the extreme poses (wind-up, D5, pin) because a rigid R6 arm rotation can move an offset socket off the visible hilt or palm. Edit-mode pose stepping and continuous playback are both run.
- **Check:** QA-FPS-02, QA-ANI-12

### L03-0188 · S01–S12, FX-AURA-FLICKER, K-05
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\07 Design accessible impact and record quality evidence.md`
- **Gist:** Judge flashes on the composite image, design reduced-flash and reduced-motion variants alongside the main one, keep cues redundant without clutter, and label every evidence method.
- **Verdict:** CONSTRAINT
- **Applies to:** the strobes E1–E8 (C4 §4.3: ≈ 0.7 Hz per lamp, 2–3 lamps lit per frame, the 2-frame stutter dropout near Vader), `PUSH_DROP`, `CATCH_DROP`, the two latched frames; ReducedFlashes (C4 §5.5); QA-ACC-01
- **How:** The note's composite rule matters here because the cut's main light is a saturated red strobe, which the cited guidance treats as the most sensitive flash type. Each lamp is slow, but the composite (three pooled lights out of phase, plus the stutter adding a second dark-light transition inside each pulse near him) can approach three red transitions per second in shots where several lamps light large areas (S05, S10b). Proposal for C8: a composite probe on default settings counting saturated-red luminance transitions per second over ≥ 25 % of the frame, failing above 3/s; if it fails, C4 drops the stutter first, then widens phases.
- **Check:** QA-ACC-01, QA-VFX-02

## 03 VFX\Non-mesh Production\Expansion 02\Visual Studies

### L03-0189 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\04 Water explosion distinguishes surface movement from bright impact.md`
- **Gist:** Sampled showcase stills: water reads through a surface footprint, a rising splash and fading droplets, with a brief bright accent that must not dominate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — water effects; the "brief bright accent" principle is carried by L03-0126.
- **Check:** —

## 03 VFX\Non-mesh Production\Lab

### L03-0190 · global
- **Path:** `03 VFX\Non-mesh Production\Lab\Logical timing does not guarantee identical rendering.md`
- **Gist:** Scheduled emission keeps birth counts across frame rates, yet a 250 ms gap still dumps a clump; late work, stale ownership and trail discontinuities each need a named policy.
- **Verdict:** CONSTRAINT
- **Applies to:** VaderFX324 LATE = 0.25 τ-s; the director's watchdog (25 + 4 s); QA-VFX-03, QA-PERF-01
- **How:** A hitch at the stage build or a long frame would clump overdue bursts; the policy is named: bursts more than 0.25 τ-s late are dropped, not dumped; streams use engine Rate; a stale owner (a destroyed double) ends its rows. The ≈ 600-part hall build happens before the black lifts (readiness hold ≤ 1.00 s) so the worst hitch falls before any effect.
- **Check:** QA-VFX-03, QA-PERF-01

## 03 VFX\Non-mesh Production\Visual Studies

### L03-0191 · S01, S06, S12, global
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\02 Abyss Blitz and the camera-background test.md`
- **Gist:** Sampled showcase stills: test effects on light, dark and busy grounds from elevated, low and overhead views; an overhead-only failure means collapsed height separation.
- **Verdict:** APPLIED
- **Applies to:** the hall's three backgrounds (black, strobe-lit haze, cold spill pool); views low (S03, S10b, S12), up-angle (S06), lateral (S05, S07); QA-VIS-02
- **How:** Each dark effect is judged against all three backgrounds it meets: the push wave against black (vanishes; acceptable only because the walls and dust carry it) and against strobe-lit haze (must show); the aura against the spill (S01/S12). The S06 up-angle is the "unusual view" test for the ceiling ripple, which lies flat on the ceiling and is seen as an ellipse.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17

### L03-0192 · global
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\Completion and validation.md`
- **Gist:** R6 research completion report; its cross-review fixed two rules: measure support relative to moving surfaces, and give spins dense samples or explicit spin data.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-ANI-03 root rotation; T3's ceiling contact (K-03) measured in the hall frame; Vader's 35° forearm twist before the flick
- **How:** The hall is static, so supports are measured in H directly; T3's back on the ceiling is a support against a surface above, measured the same way (≤ 0.1 gap, ≤ 0.05 penetration). No spin is declared in this cut; fast rotations (the flick turn, the stroke's 23–29°/frame steps) are sampled on the 240 Hz grid so no long-way swing hides between frames.
- **Check:** QA-ANI-03, QA-ANI-10

## 03 VFX\R6 Production\Direction and VFX

### L03-0193 · B4, FX-PUSH, FX-PIN, FX-CATCH
- **Path:** `03 VFX\R6 Production\Direction and VFX\Animate the effect across the whole attack.md`
- **Gist:** Animate an effect through the attack's phases (gather, commit, transport, contact, residue) on a phase sheet shared with the animator, never peaking aftermath before contact.
- **Verdict:** APPLIED
- **Applies to:** the push phase sheet: gather (wind 11.40–11.55, aura ramp from 11.70), commit (thrust 11.7167–11.80, `PUSH_PALM`), transport (`PUSH_WAVE`, `PUSH_AIR`, floor fronts 11.8333–12.0167), contact (walls 12.05/12.10), residue (dust, dents); same for the pin and the catch
- **How:** C2's body phases and C4's rows share one sheet: the palm ring fires on the thrust frame, the wave travels while T4/T5 launch (≥ 11.8333), the wall stacks fire on C3's contact frames, and residue only after. Nothing residual peaks before 12.05.
- **Check:** QA-ANI-18, QA-VIS-02

### L03-0194 · B5, B7, K-01
- **Path:** `03 VFX\R6 Production\Direction and VFX\Anime rhythm on a rigid R6 body.md`
- **Gist:** Name the anime property wanted, compare rhythms built from the same R6 poses at normal speed, drive from the leading mass, and author holds as states without noise.
- **Verdict:** APPLIED
- **Applies to:** the held wind-up (20 frames), the push tension hold (10 frames), the K-01 hold (3 frames, τ frozen), the slow motion 12.85–13.90; C2 §5.4–5.7
- **How:** The property is named: "a loaded silhouette held before release" for the wind-up and the push, and "deliberate hang time" for the leap in slow motion. Holds are states: during K-01 nothing moves (no breath additive, no noise) until the declared tremor starts after 14.10. The motion is driven from the leading mass (root and stamp first, arms after).
- **Check:** QA-ANI-19, QA-VIS-01

### L03-0195 · S08, FX-CATCH, FX-BLADE
- **Path:** `03 VFX\R6 Production\Direction and VFX\Camera tests for beams particles and trails.md`
- **Gist:** Review effects from attacker, target and observer views, edge-on, close and against bright and dark grounds, through turns, stops and repeats.
- **Verdict:** APPLIED
- **Applies to:** `CATCH_RING` (9-stud ring at 14.1167, oriented to face the opponent's `Torso`); the S08 lens (−6.184, 1.0, 16.201), yaw 94.4°; `bladeEndOn`; QA-CAM-10
- **How:** The edge-on test fails on paper for the catch ring: oriented palm → torso, its plane is roughly perpendicular to +z, while the S08 lens looks almost along +x, so the ring is seen nearly edge-on and collapses to a thin vertical stroke at the cut's iconic moment. Proposal for C4: make `CATCH_RING`'s two layers camera-facing (or tilt their plane ≥ 30° toward the S08 lens) and confirm on the 14.1167 still; the floor ripple and dust keep their world orientation. The blade's end-on case is already covered by `bladeEndOn`.
- **Check:** QA-CAM-10, QA-VIS-02

### L03-0196 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Claude authoring and critique prompt pack.md`
- **Gist:** Six working prompts: retrieve evidence that changes the work, author on the real R6 rig, diagnose twitches falsifiably, coordinate non-mesh layers, critique the saved output, enforce project boundaries.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C agents (at most two in Studio; no Play; no uploads; never save or publish)
- **How:** The boundary prompt binds the integrators: work on the real doubles (measured sV, the real costume and cape), critique saved output rather than intentions, and stay inside the brief's scope (no edits to the kit, `Anim323`, `LocoPack322`, `CombatTiming324`, v120/v264 modules or Battle Beast's work).
- **Check:** QA-CON-04, QA-CON-05

### L03-0197 · K-01, K-05, global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Diagnose twitching before adding hit stops.md`
- **Gist:** Tell snaps from twitches, isolate the moving layer step by step, and give hit stops an explicit contract; reactions never precede contact.
- **Verdict:** CONSTRAINT
- **Applies to:** `events.holds = { {14.05, 3}, {19.30, 4} }`; QA-ANI-18 (reactions ≥ 2 frames after the cause); QA-ANI-19
- **How:** The hit-stops have a written contract: τ stops for exactly 3 and 4 real frames, nothing moves except the declared tremor after 14.10, and there is no catch-up. Reactions follow causes: T3 leaves the floor 2 frames after the pin peak, T4/T5 launch 2 frames after the thrust, the opponent is flung 2 frames after the flick peak and reacts to K-05 only after 19.30.
- **Check:** QA-ANI-18, QA-ANI-19

### L03-0198 · —
- **Path:** `03 VFX\R6 Production\Direction and VFX\INDEX.md`
- **Gist:** Index of eight R6 direction and non-mesh studies with word counts and evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0193…0201.
- **Check:** —

### L03-0199 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Non-mesh 3D effects are spatial assemblies.md`
- **Gist:** Non-mesh means no imported effect mesh, not true volume: give each 2D layer a spatial job, decide what follows and what stays, and note where the illusion fails.
- **Verdict:** APPLIED
- **Applies to:** C4 §1.1 and every row's space (H, Contact, Body); the known failure points: the end-on blade, the edge-on catch ring (L03-0195), dark layers on black
- **How:** Each layer has a spatial job and a follow rule (aura born on his body but left in the hall; contact rows captured once and held; the blade evaluated from the hilt every frame). The places where the 2D illusion fails are written down rather than hidden: a FaceCamera blade pointed at the lens (handled by `bladeEndOn` and C1 keeping it ≥ 25° off-axis at 4.30), a ring seen edge-on, a dark ring on black.
- **Check:** QA-VIS-02, QA-CAM-11

### L03-0200 · K-07, K-08, K-10, K-12
- **Path:** `03 VFX\R6 Production\Direction and VFX\Pose-to-pose support and silhouette.md`
- **Gist:** Build support before decoration: ledger support states, use the rigid leg's real bottom as the contact, compare plants in the support's frame, and sample breakdowns between keys.
- **Verdict:** APPLIED
- **Applies to:** C2 §5.1 (heel, toe and sole witnesses on the rigid leg's real bottom; 30 windows checked at 12 samples each by `check2.py`); C3 plants; QA-ANI-05, QA-ANI-07
- **How:** Support was ledgered before the blade and Force layers were added, and checked between keys, not only on them (each plant window sampled 12 times). Contacts use the leg's actual bottom edge (the final stance plants at y 0.083, the sole-centre height of a leg pitched 9.6°), so a rigid leg is never judged by a point that cannot touch.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0201 · K-01, K-05, S08, S11
- **Path:** `03 VFX\R6 Production\Direction and VFX\R6 combo contact and recovery staging.md`
- **Gist:** Stage a combo as changing relationships: a two-actor contact ledger, gaps checked from the real camera, reactions after contact, one dominant beat, each recovery enabling the next action.
- **Verdict:** APPLIED
- **Applies to:** the two-actor ledger (brief §7.3: K-01 fist ≥ 1.0 from the blade and ≥ 2.0 from the palm; K-05 ≤ 0.2 at contact, ≤ 0.25 penetration, no exit); C1's clash and stroke frames
- **How:** The cut is a sequence of changing relationships (distance at the door → leap → held → thrown → rising → struck), each gap checked from the real shot camera: at 14.05 from the S08 lens (no apparent touch between fist and palm), at 19.30 from S11 (the blade visibly on the guard, not in front of it). K-05 is the one dominant beat; each recovery (the opponent's kneel, Vader's settle) sets up the next.
- **Check:** QA-ANI-10, QA-CAM-10

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17

### L03-0202 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\INDEX.md`
- **Gist:** Home index of the R6 animation and non-mesh VFX research, with a retrieval table by failure type and evidence boundaries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — research index.
- **Check:** —

## 02 R6 Animation\R6 Production\Mechanics

### L03-0203 · B7, FX-BLADE
- **Path:** `02 R6 Animation\R6 Production\Mechanics\01 Classic R6 is a rigid silhouette system.md`
- **Gist:** Classic R6 is six rigid pieces: write a representation contract, translate articulated references into whole-limb silhouettes, and redesign rather than stretch when a pose is impossible.
- **Verdict:** APPLIED
- **Applies to:** C2 §4.2 the `Wrist` channel (a seventh pose channel on the welded hilt); C2 §4.5 the wind-up over the right shoulder; QA-ANI-09
- **How:** Two representation decisions follow the note: R6 has no wrist, so the "wrist-led" deflections are made by animating the hilt's weld (|p|, |y| ≤ 50°), a real wrist on a cube fist; and the film's two-handed overhead swing is impossible on R6 (both palms must stay within 1.58 of shoulders 2 studs apart, so the hands reach y 4.9 under a helmet at 5.5), so the wind-up was redesigned over the right shoulder rather than stretched.
- **Check:** QA-ANI-09, QA-ANI-12

### L03-0204 · K-07, K-08, K-11
- **Path:** `02 R6 Animation\R6 Production\Mechanics\02 Plan support before moving the root.md`
- **Gist:** Define each contact's promise, ledger support before moving the root, and measure several sole points in the support's own frame against tolerances set beforehand.
- **Verdict:** APPLIED
- **Applies to:** K-07 (Vader), K-08 (opponent at TG0), K-11 (T1–T5); QA-ANI-05 tolerances (≤ 0.05/frame, ≤ 0.10 total), QA-ANI-07
- **How:** Each plant's promise is stated (flat, heel, toe; declared skids only at K-06 and the T4/T5 falls), the support is ledgered before the root keys (C2 §5.1 then §5.3), and several sole points per foot are measured against tolerances fixed in the brief. The troopers kneeling behind cover (T1, T2) have the same promise for knee and foot.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0205 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\03 Diagnose twitching by separating animation owners.md`
- **Gist:** Twitches often come from competing writers: inventory every root and joint writer, isolate stage by stage, compose offsets once from a fresh base, and never apply travel twice.
- **Verdict:** CONSTRAINT
- **Applies to:** composer layer stack (walk layer, deflection layer, breath additive, look constraint, hand constraint, wrist channel); root ownership (root keys only); C7 §2
- **How:** Every frame the composer builds each joint once from a fresh base: walk + deflection mask {Right} + ≤ 5° root-yaw additive + breath additive + look, then constraints. Root travel comes only from the root keys, never also from a walk clip, so travel is not applied twice; the stamp's surge is in the root keys alone.
- **Check:** QA-ANI-16, QA-ANI-03

### L03-0206 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\04 Preserve rotation and contact across Blender export.md`
- **Gist:** Equivalent poses can carry different Euler values, so conversions can swing joints the long way; probe between keys, preserve intended spins, and compare at matched times.
- **Verdict:** CONSTRAINT
- **Applies to:** pose → quaternion conversion in the composer (incl. the new `Wrist` channel); C2's large arm values (Left X 160.3° at the pin, 167° at the flick)
- **How:** No Blender export exists, but the Euler hazard does: poses near 160–167° can convert to a long-way slerp. Probes sample between keys (240 Hz) at the pin and flick, and any channel that swings the long way is re-keyed with an intermediate pose.
- **Check:** QA-ANI-01, QA-ANI-16

### L03-0207 · B3, B4, B6, B7
- **Path:** `02 R6 Animation\R6 Production\Mechanics\05 Fighting steps pivots and stops need contact intent.md`
- **Gist:** Every step needs a purpose; pivots name their contact region, stops catch the body, airborne actions declare launch, path and landing, and combos chain from the stance the last move left.
- **Verdict:** APPLIED
- **Applies to:** C2 §5.1 footfalls 1–15; the opponent's charge, take-off and landing (C3 §2.2–2.5)
- **How:** Vader's steps each have intent: the closing step stops the body at VA, the step to VB sets the lunge-push stance, the set step (12.45) squares him to the charge, the gather and the stamp put him into the stroke, the recovery step centres the final stance. The opponent's leap declares launch (12.75 from (0.4, 0, 33.5)), path (ballistic, gCine 60) and an intercepted landing (stopped at KC), then a real landing at TL.
- **Check:** QA-ANI-05, QA-ANI-14

### L03-0208 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\06 Use time-based rhythm without smoothing away impact.md`
- **Gist:** Separate authoring, runtime and display clocks, state seconds with frames, drive procedural motion from elapsed time, and check entries, exits and loop seams.
- **Verdict:** APPLIED
- **Applies to:** procedural layers on τ (breath additive, hold tremor 0.6° at 3 Hz, blade hum and flicker 7.3/9.1/10.7 Hz); no runtime smoothing passes; QA-FPS-01
- **How:** Procedural motion is a function of τ, so the tremor and the flicker freeze in holds and slow in S08 consistently at any frame rate. The 2026-10-11 lesson (eight smoothing passes dulled the snap) is respected: curves are authored clean and the composer adds no smoothing filter. Entries and exits of each layer (breath in-starts, tremor start at 14.10) are checked for seams.
- **Check:** QA-FPS-01, QA-ANI-16

### L03-0209 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\07 A falsifiable R6 animation repair benchmark.md`
- **Gist:** Replace quality adjectives with seven independent evidence gates (rig, support, continuity, ownership, timing, transfer, behaviour preservation) and a defect loop that changes one cause at a time.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 §4 headline (pops, plants, contacts, screen direction) and the motion matrix; QA-CON-04 (behaviour preservation: `UltimateService101` unchanged)
- **How:** "Fluid" is replaced by gates that can fail: rig (measured sV, the doubles' joints), support (QA-ANI-05/07), continuity (QA-ANI-16), ownership (writer inventory, L03-0160), timing (QA-FPS-02), transfer (scales 0.8–2.0, QA-ANI-10) and behaviour preservation (kill switch QA-LIF-07, protected modules' FNV unchanged). Each defect loop changes one cause.
- **Check:** QA-ANI-01, QA-LIF-07, QA-CON-04

### L03-0210 · —
- **Path:** `02 R6 Animation\R6 Production\Mechanics\INDEX.md`
- **Gist:** Index of the seven-note R6 mechanics curriculum with a reading route by failure type.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0203…0209.
- **Check:** —

## 02 R6 Animation\R6 Production\Prompts

### L03-0211 · global
- **Path:** `02 R6 Animation\R6 Production\Prompts\Claude R6 animation production directive.md`
- **Gist:** The vault's six-stage R6 directive: diagnose, learn from chosen footage, author support on the real rig, time in seconds, fit non-mesh effects to the motion, review the dressed hero with evidence.
- **Verdict:** APPLIED
- **Applies to:** C2 and C3 authoring order; G1 (the real doubles, measured sV); QA-VIS-01
- **How:** The six stages map onto this cut: diagnose v264's failures (tube glow, the 1-frame graze at 33.03), learn from chosen references (M2 corridor sheet, M3 dossier, M5 Maul study), author support on the real rig, time in seconds on the 60 fps grid, fit the blade and Force effects to the motion's phases, then review the dressed double (costume, cape, helmet) with receipts, not a mannequin.
- **Check:** QA-VIS-01, QA-ANI-05

### L03-0212 · global
- **Path:** `02 R6 Animation\R6 Production\Prompts\Reference receipt and rejection checklist.md`
- **Gist:** A reference receipt records source, excerpt, review mode, observation, adaptation and limitation; the checklist rejects shortcuts and grades work as authored, visually reviewed or integrated.
- **Verdict:** CONSTRAINT
- **Applies to:** every chapter's receipt table (chapter plan §0.5); the owner report's grading (static / Edit / Play)
- **How:** Receipts carry the review mode honestly (*Rogue One*: memory/description; the corridor sheet: sampled frames; v264 previews: viewed renders), and the final report grades each part as authored, visually reviewed in Edit, or integrated in Play. A claim of viewing without a receipt is rejected.
- **Check:** QA-VIS-01

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References

### L03-0213 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\01 Compact sword arc and clean recovery.md`
- **Gist:** Sampled block-rig sword stills: a thin streak appears only during each sweep and has cleared by the recovery, keeping the guard clean.
- **Verdict:** SUPERSEDED
- **Applies to:** —
- **How:** The note's subject is when a sword streak helps; for this cut the answer is fixed by SaberTrailPolicy133 (no trails, no swept arc sheets, brief §1.2-4). The clean return to guard it shows is carried by L03-0214 and C2's deflection recoveries.
- **Check:** QA-CON-05

### L03-0214 · D1–D5, K-05
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\02 Changing sword planes without constant glow.md`
- **Gist:** Sampled block-rig sword stills: two attack planes read apart through arm direction, torso yaw and root level, with the glow cleared in between.
- **Verdict:** APPLIED
- **Applies to:** C2 §4.4 guard angles (D1 +10°/+62°, D2/D5 +51°/+52°, D3 +31°/+63°, D4 −26°/+56°; K-05 −22°/+15°); torso support ±2–5°
- **How:** On R6 the deflection planes read through whole-arm direction, the ≤ 5° torso support and the wrist channel, which C2 gives each D. The note's "no constant glow" part does not transfer as written (a lightsaber is always lit), but its point does: nothing extra appears between the planes; only the 0.07 s deflect flare marks each contact.
- **Check:** QA-VIS-01

### L03-0215 · K-06, K-12, B6
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\03 Block rig landing and recovery silhouette.md`
- **Gist:** Sampled block-rig stills: a landing reads as airborne silhouette, first contact, compression and deliberate recovery; plan support first, label skids, and never trust the shadow as contact proof.
- **Verdict:** APPLIED
- **Applies to:** the opponent's landing at TL (K-06: back and hip at 15.00, declared skid 1.0 along +z, rest 15.35) and the kneel-rise (16.20–16.90); T3's drop (12.45); C3 §2.5–2.6
- **How:** The thrown landing reads in four states: the flung silhouette, first contact of back and hip, a compressed slide, and a deliberate rise to one knee facing Vader. The skid is declared with distance and direction. In this dark hall there are no useful shadows (only the spill casts, under Future), so contact is judged only at the witnesses.
- **Check:** QA-ANI-06, QA-ANI-10

### L03-0216 · K-01, K-05
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\04 Sparring exchange and readable anime accents.md`
- **Gist:** Sampled Roblox spar stills: open staging lets actors read alone; define the initiator, reaching limb and target path, and save accents for changes of state.
- **Verdict:** REFERENCE
- **Applies to:** S08 and S11 staging (the corridor centreline kept clear between the pair); accents only at K-01 (dark) and K-05 (warm)
- **How:** The corridor is narrow, so "open staging" means the centreline between them is empty at both contacts (no trooper or crate behind the pair from the lens). Accents mark only the two changes of state; the deflections get small flares, not accents.
- **Check:** QA-CAM-10

### L03-0217 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\INDEX.md`
- **Gist:** Index of four sampled block-rig showcase studies (128 requested timestamps, sampled stills only).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists L03-0213…0216.
- **Check:** —

## Verdict counts

Entries: **217** (L03-0001…L03-0217), one per path of `ledger_batches/batch_03.txt` (217 lines), in batch order; id sequence and path order checked against the batch file at 50, 100, 150 and 217 entries.

| Verdict | Count |
|---|---:|
| APPLIED | 78 |
| CONSTRAINT | 36 |
| REFERENCE | 42 |
| SUPERSEDED | 3 |
| NOT-APPLICABLE | 58 |
| **Total** | **217** |

NOT-APPLICABLE by reason: NA-RECORD 29 · NA-OTHER-HERO 13 · NA-BLENDER 9 · NA-DUPLICATE 3 · NA-API 2 · NA-MESH-VFX 1 · NA-GAMEPLAY 1. SUPERSEDED: L03-0074 (afterimage poses: owner "no avatar copies", SaberTrailPolicy133), L03-0111 (trail compilers: no `Trail` instances), L03-0213 (sword streak: SaberTrailPolicy133).

**Highest-value findings for this cut (for the application matrix):**

1. **The clash ring is edge-on in the clash frame** — L03-0195 (with L03-0199, L03-0012): `CATCH_RING`, aimed palm → torso, lies in a plane the S08 lens sees almost edge-on, so the iconic dark ring would read as a vertical stroke at 14.1167. Proposal for C4 below.
2. **The blade is light, not a tube** — L03-0075, L03-0095, L03-0086, L03-0077, L03-0178: nested soft falloffs (core 0.10 / glow 0.36 / halo 0.86 on `VFX_trail_soft`), only the pale core above Bloom 1.30, emitter taken from the hilt after the wrist channel, `VFX_trail_soft` preloaded, curve sizes forced to 0.
3. **The red strobes need a composite flash check** — L03-0188 (with L03-0147): saturated red pulses from three pooled lights plus the 2-frame stutter near him can approach 3 transitions/s in S05/S10b on default settings; ReducedFlashes alone does not cover the default viewer.
4. **Contacts come from witnesses, and the D points disagree** — L03-0028, L03-0186, L03-0201, L03-0097: C2's and C3's nominal D1–D5 points differ by far more than C3's 0.6 warning threshold; every FX contact row and the palm/blade channels must come from the solved witnesses.
5. **The aura is lit darkness with negative space** — L03-0181, L03-0119, L03-0082, L03-0122, L03-0071: lit-only grey haze plus a near-black occluding layer, a depth stack with nothing near the mask, quiet before the ignition, never hiding the planting soles.

Also high value: L03-0112 (the push as one travelling front with local responses), L03-0139 and L03-0165 (the Force hold as active resistance), L03-0203 (the wrist channel and the over-the-shoulder wind-up as R6 redesigns), L03-0105 (idempotent insertions into the five scripts shared with Battle Beast 324).

**Every "Proposal for Cn" in this ledger:**

- L03-0012 — Proposal for C8: a QA-VIS still at 14.1167 judging the helmet silhouette with the opening catch ring on.
- L03-0028 — Proposal for C3: set `bolts[i].deflect = { blade = u }` from C2 §5.3's table so D1–D5 resolve on the real blade.
- L03-0077 — Proposal for C7: preload `VFX_trail_soft` inside the ≤ 1.00 s black hold; if it is not loaded by 4.30, show `bladeCore` only at 0.6× width.
- L03-0105 — Proposal for C7: guard each shared-script insertion by a marker search (insert only if absent) and record the post-write FNV.
- L03-0108 — Proposal for C4: at G1, render S04/S05 once with blade, strobes and bolts in neutral grey; fix shape before colour if the blade cannot be told from a strobe.
- L03-0122 — Proposal for C8: effects-on stills at footfalls 8.20, 8.95, 17.55, 18.30 proving the planting sole reads through `AURA_FEET`; else lower its birth-transparency floor in 0.02 steps.
- L03-0160 — Proposal for C7: a G1 writer inventory (joints, cape hinge, hilt weld, Animator) for both doubles and T1–T5 before the first harness run.
- L03-0178 — Proposal for C4/C7: set `CurveSize0 = CurveSize1 = 0` explicitly on every blade and bolt Beam.
- L03-0188 — Proposal for C8: a default-settings composite probe counting saturated-red luminance transitions per second over ≥ 25 % of the frame, fail above 3/s; C4 drops the stutter first, then widens phases.
- L03-0195 — Proposal for C4: make `CATCH_RING`'s layers camera-facing, or tilt their plane ≥ 30° toward the S08 lens, and confirm on the 14.1167 still.

## Open questions for the lead

1. **Edge-on catch ring (L03-0195).** `CATCH_RING` faces the opponent's torso; the S08 lens (yaw 94.4°) looks across that axis, so the 9-stud ring is seen nearly edge-on at the most important frame of the cut. *Default:* camera-facing ring layers (or a ≥ 30° tilt toward the lens) for `CATCH_RING` only; `CATCH_FLOOR` keeps its world orientation; judged on the 14.1167 still.
2. **Blade length (L03-0077).** C2 §4.1 sets 3.0·sV (and says C4 may not lengthen it); C4 §2.2 builds on 2.8·sV (v264). D1–D5, K-05 and the clearance table depend on it. *Default:* C2's 3.0 (C4 says C2 owns it); C4's widths and the S03 halo cap re-checked at 3.0.
3. **Deflection points and pose names (L03-0028).** C3 §4.1's nominal D points (e.g. D1 (−0.90, 2.00, 4.96)) are not C2 §5.3's (D1 (0.96, 3.32, 7.95)); every D will trip `C3-BOLT-WARN`. C3 also names D1/D4 LOW and D3 ACROSS, while C2 has D1 ACROSS, D3 BACK, D4 LOW. *Default:* C2's poses and blade points govern; C3 binds with `{ blade = u }` and re-solves fire times and outgoing directions to its fixed impact points.
4. **Composite strobe flashing (L03-0188).** The default-settings strobe programme has no photosensitivity check; only ReducedFlashes calms it. *Default:* add the composite probe; if it fails, remove the 2-frame stutter before touching periods, phases or the misses.
5. **Catch ring across the helmet (L03-0012).** On screen the palm is 0.2 from the helmet, so the opening 9-stud ring passes behind the mask. *Default:* keep (it is dark, ≥ 0.86); reject only if the 14.1167 still reads as a halo on the helmet, then start the ring at 0.6 of its size.
6. **Holds at 30 Hz (L03-0057).** The 3- and 4-frame holds may show as one or two frames on a 30 Hz client. *Default:* accept (locked, brief §8.2); QA-FPS-01 reports the worst phase offset; the latch guarantees one drawn flash frame.
7. **The one flipbook (L03-0006, L03-0048).** `VFX_smoke_flip4x4` has not been cell-inspected against this hall's backgrounds. *Default:* inspect first/peak/last cells at G1; on failure swap `dustFront` to `VFX_smoke_puff`.
8. **Bolt speed (L03-0114).** C4 §6.2 describes a nominal 80 studs/s; C3 §4.1 sets 96 incoming and 122 deflected (D3 solved at 120). *Default:* C3's values (C4 defers to C3); the 2.4-stud bolt length still reads as a dash at 1.6–2.0 studs/frame.
9. **Forge version record (L03-0009).** *Default:* log the visible Forge version and local package hash in 06 Build log before any PRESET preview; if Forge cannot be operated, type C4's values directly.
10. **Stale locomotion wording in vault notes (L03-0177).** Several directed-production notes still say "preserve Loco190". *Default:* Movement pack 322 (owner 2026-10-21) governs; this ledger does not edit notes, so flag it for the vault-maintenance pass.
