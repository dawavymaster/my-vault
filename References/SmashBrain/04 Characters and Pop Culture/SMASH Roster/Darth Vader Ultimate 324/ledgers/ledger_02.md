---
title: "Darth Vader Ultimate 324 — Ledger 02 (Atlas cinematography, motion, contact, performance)"
tags: [darth-vader, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 02 — Cinematic VFX Atlas: cinematography, motion, contact, performance (batch B02)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_02.txt) · precedents [323 ledger 02](../../Spider-Man%20Ultimate%20323/ledgers/ledger_02.md), [Battle Beast 324 ledger 02](../../Battle%20Beast%20Ultimate%20324/ledgers/ledger_02.md)

One entry per path in `ledger_batches/batch_02.txt` (167 paths), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Shot, beat, contact, effect, module and QA ids are the master brief's (§5–§10) plus the C8 probe ids (QA-VIS-01…04, QA-ACC-01…08, QA-NET-01/02, QA-DMG-01, QA-CAM-12, QA-VFX-09/10). Times are real t unless marked τ; frame numbers are real t × 60 (4.30 = 258, 10.55 = 633, 11.80 = 708, 14.05 = 843, 14.65 = 879, 19.30 = 1158, 22.80 = 1368). Every note was opened for this ledger; gists are written fresh, and the Battle Beast 324 ledger was used only to confirm gists. "Proposal for Cn" marks a change the brief and chapters have not made (reconciliation decides, brief §11). An entry claims viewing only where its How line says "viewed frames"; all other entries rely on the note's own written observations.

**Counts:** 167 entries (= 167 lines in `batch_02.txt`) · APPLIED 110 · CONSTRAINT 2 · REFERENCE 16 · SUPERSEDED 0 · NOT-APPLICABLE 39 (NA-RECORD 20, NA-OTHER-HERO 15, NA-BLENDER 2, NA-MESH-VFX 1, NA-DUPLICATE 1).

## 01 Cutscenes\Cinematic Atlas\Action cinematography studies

### L02-0001 · B2–B7, the blade, the left hand
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - choreographing a carried objective across combat and defense.md`
- **Gist:** A carried object is a second continuity track; author every ownership change (carried, released, grounded, retrieved) with a visible cause and a fixed place.
- **Verdict:** APPLIED
- **Applies to:** B2–B7; the welded hilt and the `blade` track; V_PIN, V_PUSH, V_CATCH, V_WINDUP; C2 (blade track, two-handed grip); VaderChoreography324, VaderFX324
- **How:** Viewed frame `00326.000s.jpg`: the defender's occupied free hand stays legible while her blade meets the armoured fighter's. Our second track is the hilt and blade: off (0–4.30), ignited one-handed (4.30), low and trailing, deflecting, held across at the catch, two-handed from 18.45, stroke, one-handed low, retracted 22.80. The left hand is free only because the blade stays one-handed through the pin, push and catch; C2's blade table must list each state with its hand and never let the left hand touch the hilt before 18.45 or leave it before 19.80.
- **Check:** QA-ANI-12 (blade rows), QA-VIS-02

### L02-0002 · S06, S07, B4, K-03, K-04, FX-PIN, FX-PUSH
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - connecting a hand gesture to an environmental threat.md`
- **Gist:** A small gesture causing a large environmental result reads as a chain: gesture, environment with a scale reference, first movement, affected person, then dust.
- **Verdict:** APPLIED
- **Applies to:** B4; S06, S07; K-03, K-04; V_PIN, V_PUSH; FX-PIN, FX-PUSH; C1, C3, C4
- **How:** Viewed frames `00348.750s.jpg`, `00349.250s.jpg`, `00351.000s.jpg`: a raised clawed hand in front of the masked Sith, then a low view behind his shoulder looking up at ceiling machinery with the raised hand still at the frame edge, then fragments moving. That is S06's composition: keep his raised left hand in frame from 10.30 to 10.55 while the lens tilts up, so T3's lift (first clear movement) and the pin against the ribs and dead panels (scale reference) read before the ceiling dust. The push repeats the chain: palm 11.80 → wave → T4/T5 → walls 12.05/12.10. Review both with dust and ripples off.
- **Check:** QA-VIS-01, QA-ANI-18, QA-CAM-05

### L02-0003 · B7, S11, S12
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - ending an action passage with a readable change of power.md`
- **Gist:** End on a visibly changed relationship of bodies and space, built as wide plus close frames, briefly alive, then return control promptly.
- **Verdict:** APPLIED
- **Applies to:** B7; S11, S12; V_FINAL, TG_COLLAPSED; K-12; VaderDirector324 (end cover); C1, C8
- **How:** Viewed frames `00356.500s.jpg` (wide: the armoured figure standing at right, the beaten defender under broken stone at left) and `00357.750s.jpg` (close on her face below the slab). Our answer to "who won" is S12: Vader standing at VS, the opponent down at his feet, the defenders down at the sides; the close half of the pair is S03's mask, already seen. Small life keeps the hold active (breaths 20.60/22.40, head lower then rise 21.40, the opponent's one weak breath ≥ 21.0); exit is the 24.30 cover and restore under black. Test the S12 still alone ("what is the situation?") and after S11 ("was it caused?").
- **Check:** QA-VIS-01, QA-LIF-02, QA-ANI-05 (K-12)

### L02-0004 · D1–D5, K-02, S04, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - making an aerial exchange resolve into readable contact beats.md`
- **Gist:** Stage each contact as approach, guard, local contact cue and a distinct continuation; vary the consequences in pose and position instead of repeating identical flashes.
- **Verdict:** APPLIED
- **Applies to:** D1–D5; K-02; S04, S05; V_DEFLECT_HIGH/LOW/ACROSS; FX-DEFLECT, FX-IMPACT-WALL; C2, C3 (bolt table), C4
- **How:** Viewed frames `00330.875s.jpg` (a localized warm yellow-orange spark spray at the crossed blades while the attacker's body keeps rotating) and `00331.875s.jpg` (bodies separated, residual sparks above). Each deflection gets its own consequence in the bolt table: D1 into the left wall, D2 into the ceiling, D3 rebounding into C2 so T2 drops (K-02), D4/D5 away along different exits; the sparks are local to the blade point and orange-yellow, never a full flash. His walk continues through every contact, so the torso path stays distinct from the blade path.
- **Check:** QA-VFX-10, QA-VFX-07, QA-ANI-14, QA-VIS-02

### L02-0005 · S04, S05, S08, the three reds
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - separating weapon ownership from weapon color.md`
- **Gist:** When bright shapes outnumber actors, ownership must come from hands, attachment and staging, not colour; test with flat silhouettes and with bloom and colour removed.
- **Verdict:** APPLIED
- **Applies to:** S04, S05, S08; FX-BLADE, FX-BOLT, strobes E1–E8; V_CATCH; C1, C4
- **How:** Viewed frame `00326.000s.jpg`: a low red blade and a high green blade on one heavy body covering two regions. This cut has three reds (blade, strobes, bolts), so ownership comes from attachment: the blade from the hilt in his right hand, bolts from muzzle witnesses, strobes from wall lamps. Bolts must differ in shape (short travelling streaks) and hue (hot orange-red) from the static pale-cored blade. At the catch the two tools have two jobs (blade held across = near threat, palm = the stop). Review greyscale, bloom-off stills at 7.30, 7.90 and 14.05 and name each red line's owner.
- **Check:** QA-VIS-02, QA-CAM-10, QA-VFX-04

### L02-0006 · S08, K-01, the cape
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - using a rotating view without losing the duel behind a cape.md`
- **Gist:** A cape or large body crossing a rotating view is an occluder needing an exit plan; keep one cue visible, reveal on new information.
- **Verdict:** APPLIED
- **Applies to:** S08 (orbit 12.60–14.10, clock real); K-01; V_CATCH, TG_LEAP_STRIKE; C1, C8
- **How:** Viewed frame `00329.125s.jpg`: the dark cape fills the centre and suppresses the smaller fighter's torso while only blade tips stay readable. In S08 Vader's own cape (and a caped opponent's) is the occluder on the −x orbit; the cue kept visible throughout is the opponent's torso and the blade, and the palm must be clear by 13.70. Check the orbit twice: a static lens at the 14.05 key with the same bodies, then the authored arc; a loss only in the moving version is an arc problem. Proposal for C8: run the cape-occlusion strip on frames 756–843 with a caped target.
- **Check:** QA-CAM-10, QA-CAM-05, QA-VIS-03

### L02-0007 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\INDEX.md`
- **Gist:** Index of the six Disorder duel studies with the sampling record: 126 unique stills from a saved 4K official source, 17 contact sheets.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the six studies are ledgered as L02-0001…0006.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Camera and motion lab

### L02-0008 · K-05, K-01
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\A contact coordinate does not certify a convincing performance.md`
- **Gist:** A hand reaching its witness on the right frame proves one spatial fact; weight, support, acceleration and intent need separate checks.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-01; V_WINDUP, V_STROKE_END, V_CATCH, TG_STRUCK, TG_CAUGHT; C2, C3, C8
- **How:** Passing K-05's 0.2 tolerance is not the stroke: it also needs the held wind-up (18.45–19.18), hips and chest leading the arms, knees bending into V_STROKE_END, and the opponent's reaction starting at or after 19.30. K-01 has no contact at all, so its performance is entirely effort: a braced stance, the palm at shoulder height, the strain tremor ≤ 2°. The K-05 witness lives in the opponent's local Torso frame ((0, 0.4, −0.5)·s), rebuilt every frame; contact, penetration (≤ 0.25, never exiting) and support are reported separately.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-18, QA-ANI-09

### L02-0009 · K-07
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\ARDY motion demos and a Roblox retargeting acceptance plan.md`
- **Gist:** Sampled demos of an AI motion generator plus an acceptance plan: keep raw output, map skeletons explicitly, judge support and path separately.
- **Verdict:** REFERENCE
- **Applies to:** K-07, K-11; C8 (plant probes)
- **How:** No generated motion is used (key poses and read-only clip data only). One rule carries into C8: foot drift is measured only inside declared support intervals (each Vader step plant of ≥ 3 frames, each trooper plant), and swing feet are exempt.
- **Check:** QA-ANI-05

### L02-0010 · C8 controls
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\An AI blocking brief needs an executable evidence contract.md`
- **Gist:** An AI animation brief needs a narrow claim, reopenable deliverables, a negative control with a predicted difference, and failed hypotheses kept on record.
- **Verdict:** APPLIED
- **Applies to:** C8 (controls, evidence pack); 06 Build log; VaderUltPreview324, QA324V
- **How:** Each harness probe states its narrow claim and carries a known-bad control that must fail: a blade pushed 0.4 into the opponent fails QA-ANI-12's blade row; a bolt passing 0.3 from the blade at D2 fails the bolt-intercept probe; S08 clocked on τ fails QA-CAM-12. Numeric and visual verdicts stay separate in the report, and a rejected diagnosis stays in the build log.
- **Check:** QA-ANI-12, QA-VFX-10, QA-CAM-12

### L02-0011 · QA-VIS slates
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Camera markers can invalidate a render comparison.md`
- **Gist:** A filename or script can claim one camera while the renderer used another; record the evaluated camera and check one predicted difference before judging.
- **Verdict:** APPLIED
- **Applies to:** C8 (stills, slates); VaderUltPreview324
- **How:** Every still is taken after the harness evaluates `C.Camera(τ, t)`, and its slate records the evaluated `Camera.CFrame` and FOV, not only the shot name. The predicted-difference check before judging a lateral still: Vader is screen-left of the defenders and the lens x is negative. Proposal for C8: add a hash of the evaluated CFrame to each slate.
- **Check:** QA-VIS-02, QA-CAM-01, QA-CAM-06

### L02-0012 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\INDEX.md`
- **Gist:** Index of six primitive camera and contact studies plus one ARDY source study, with the artifact package.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; each study has its own entry (L02-0008…0011, L02-0013…0015).
- **Check:** —

### L02-0013 · all cuts, axis shots
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Screen-order checks need a shot-intent review.md`
- **Gist:** A left-right order sign is a narrow diagnostic; judge each cut against one written sentence of shot intent and the paired outgoing and incoming frames.
- **Verdict:** APPLIED
- **Applies to:** S01–S12 (cuts 0.30, 3.30, 4.90, 6.40, 8.50, 10.20, 11.40, 12.60, 14.10, 15.60, 18.40, 20.20); C1 (screen-direction map)
- **How:** QA-CAM-06's sign test is necessary, not sufficient. The axis shots (S01, S02, S10a, S12) are judged by intent, not sign; the axis-to-lateral cuts (6.40→8.50 S04→S05, 15.60 S09→S10a) get a paired-frame sheet marking Vader, the opponent, the blade and the landmark carrying geography (the door spill or an emergency lamp). Each shot's intent sentence comes from the brief's shot list.
- **Check:** QA-CAM-06, QA-CAM-01, QA-VIS-01

### L02-0014 · S12, B7, end
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Three shots need a usable ending.md`
- **Gist:** An ending must resolve the shot's question, not reset; define visual and ownership end conditions separately, with a support story for the recovery.
- **Verdict:** APPLIED
- **Applies to:** B7; S11, S12; V_STROKE_END, V_FINAL, TG_COLLAPSED; VaderDirector324 (restore, lease); C2, C3, C7
- **How:** Visual end: Vader standing, the opponent down, blade off at 22.95, the last strobe at 23.60, then black. Ownership end: release `CameraLease324` only if held, destroy only what we created, restore under black at 24.60. Support stories: his recovery after the stroke (19.37–19.80) absorbs through bent knees with the tip near the floor, and the opponent's collapse (19.37–20.10) goes knees, hip, torso in order; neither is a long eased tail with sliding feet.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05, QA-ANI-05

### L02-0015 · S03, S06, S07, S08
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Visible centers can hide partially occluded bodies.md`
- **Gist:** One unblocked centre ray proves little; check bounds, intent-chosen landmark rays and the actual render, and report near-zero margins as margins.
- **Verdict:** APPLIED
- **Applies to:** QA-CAM-05 landmark list; S03, S06, S07, S08; C1 (backdrop audit), C8
- **How:** Landmark rays go to the left palm, the blade mid segment, the helmet, the opponent's torso and striking fist, not torso centres; named tight spots are ribs every 4 studs, the bulkhead at z 17.2 beside the S06/S07 lenses, crates C1/C2 hiding T1/T2, and his cape in S08. In this dark hall a third failure exists: a body geometrically visible but lost against black, so each landmark also needs a backdrop entry (door spill, strobe or blade light) in C1's backdrop audit.
- **Check:** QA-CAM-05, QA-CAM-10, QA-VIS-02

## 01 Cutscenes\Cinematic Atlas\Character motion evidence

### L02-0016 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\INDEX.md`
- **Gist:** Index of the Omni-Man frame studies and the unresolved Larfleeze motion gap, with sampling scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0017…0019.
- **Check:** —

### L02-0017 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Larfleeze reference gap and version-safe next study.md`
- **Gist:** Larfleeze motion footage could not be verified; the note records the gap, keeps adaptation versions apart and proposes a paper pose test.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Another candidate's evidence gap; no staging, saber or Force idea transfers.
- **Check:** —

### L02-0018 · B3, B5, Vader's economy
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Omni-Man animated performance from inspected frames.md`
- **Gist:** In sampled Invincible frames the attacker spends far more silhouette change than the composed heavyweight, and a shared wide restores the space between close views.
- **Verdict:** APPLIED
- **Applies to:** B3–B6; V_WALK_LOW, V_DEFLECT_*, V_CATCH; TG_CHARGE, TG_LEAP_STRIKE; S05, S08, S09; C2, C3
- **How:** The note's contrast is our status rule: the defenders and the opponent spend large silhouettes (the leap's cocked arm and trailing legs), while Vader spends little (deflections wrist-led with the elbow near the body, torso and helmet stable, the catch a single palm). The shared wide that re-places both bodies is S09 after S08's orbit. We take none of the source's graphic injury.
- **Check:** QA-VIS-01, QA-ANI-17

### L02-0019 · S03, S06–S09, layers
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Omni-Man cinematic production brief from animation.md`
- **Gist:** Brief for a controlled-interception cinematic: recognition before acceleration, body-scale action before world-scale consequence, one job per effect layer, a usable ending.
- **Verdict:** APPLIED
- **Applies to:** B2–B7; S03 (head turn 5.60), S06–S09; FX-IGNITE, FX-DEFLECT, FX-AURA-HAZE, FX-CATCH, FX-STROKE; VaderDirector324 fallback; C4
- **How:** Recognition before action: the head turn at 5.60 precedes the fire and the walk. Body before world: each Force pose reads before its ripple or ring (V_CATCH at 14.05, then FX-CATCH). Layer jobs: FX-IGNITE marks the reveal, FX-DEFLECT the contacts, FX-AURA-HAZE the presence, FX-STROKE the result, residue clears. The reduced tier keeps direction and contact; a failed or interrupted run plays the brief §9.7 minimal version, never a full victory.
- **Check:** QA-VIS-01, QA-ACC-06, QA-LIF-06

## 01 Cutscenes\Cinematic Atlas\Character performance studies

### L02-0020 · FX-BOLT, FX-DEFLECT, B4
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Gambit and Wolverine - readable handoffs and transferred effect ownership.md`
- **Gist:** A two-performer handoff reads when the setup relationship precedes the effect change; a direction streak and a result explosion do different jobs.
- **Verdict:** REFERENCE
- **Applies to:** FX-BOLT, FX-DEFLECT, FX-IMPACT-WALL; B4 (the Force link to T3); C4
- **How:** Informs C4's layering: the bolt streak carries direction, FX-DEFLECT marks the result at the blade, and the outgoing bolt starts at the deflection point as a new streak, never one continuous glow from muzzle to wall. For the pin, the setup relationship (raised palm, T3 in the same frame) precedes T3's lift, so no visible beam is needed to transfer ownership.
- **Check:** QA-VFX-10, QA-VIS-01

### L02-0021 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\INDEX.md`
- **Gist:** Index of the Moon Knight, Storm and Gambit/Wolverine performance studies, with the shared-source accounting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0020, L02-0022 and L02-0023.
- **Check:** —

### L02-0022 · the cape, FX-AURA-HAZE, B4, B5
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Moon Knight - cape silhouette and delegated supernatural scale.md`
- **Gist:** A caped fighter stays readable when body, cape and the largest effect take separate roles; review with particles hidden, then with the cape hidden.
- **Verdict:** APPLIED
- **Applies to:** Vader's cape; FX-AURA-HAZE; V_PIN, V_PUSH, V_CATCH; S06, S07, S08; C2, C4, C8
- **How:** Body, cape and aura are three roles: the body performs, the cape is a secondary shape, the haze is presence. The largest consequence is delegated away from him (T3 on the ceiling, T4/T5 down the hall), never a large aura on his body. Three-pass review for S06–S08: haze hidden (does the gesture still point at its target?), cape hidden (does the torso still act?), both restored (neither covers the left palm at 10.55, 11.80 or 14.05).
- **Check:** QA-VFX-08, QA-CAM-05, QA-VIS-03

### L02-0023 · B1, B2, S01–S03, FX-AURA-FLICKER
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Storm - environmental anticipation and composed authority.md`
- **Gist:** Power reads first through an affected environment and a partial reveal; a calm central body against a violent environment; the face close-up after the event.
- **Verdict:** APPLIED
- **Applies to:** B1–B3; S01, S02, S03, S05; panelsDie1…5, strobesOn, breath1; FX-AURA-FLICKER; C1, C4, C5
- **How:** The environment announces him before he is seen: panels die toward the lens (1.10–2.70), strobes start (2.50), breath (2.80); then a partial reveal (silhouette by blade light at 4.30); then the mask close-up in S03 after that event. During B3 his body stays composed (steps every 0.75 s) while bolts, sparks and failing strobes are the violence around him. Each effect keeps one direction.
- **Check:** QA-VIS-01, QA-CAM-11, QA-VFX-08

## 01 Cutscenes\Cinematic Atlas\Character scale and control studies

### L02-0024 · S07, FX-PUSH, K-04
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Doctor Strange from finger gesture to room-scale spectacle.md`
- **Gist:** A spell grows from a specific hand operation to room scale while known architecture stays visible, then clears back to the readable battlefield.
- **Verdict:** APPLIED
- **Applies to:** B4; S07; V_PUSH; FX-PUSH; K-04; C1, C4
- **How:** The push starts at a body-scale origin (the left palm at 11.80) and only then becomes the hall-scale wave travelling +z past known ribs, lamps and the bulkhead; T4 and T5 hit the walls (12.05/12.10) as the wave passes. By 12.25 the wave and the Blur/ColorCorrection pulse have cleared enough that the opponent's charge reads in S07's background. The note's near-white frame is not taken.
- **Check:** QA-VFX-02, QA-VFX-06, QA-VIS-01

### L02-0025 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\INDEX.md`
- **Gist:** Index of the Doctor Strange, Magik and spatial-magic studies, with exclusions and the open Larfleeze route.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0024, L02-0026 and L02-0027.
- **Check:** —

### L02-0026 · FX-IGNITE, trail policy
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Magik portals sword direction and transformation contrast.md`
- **Gist:** Portals need readable thresholds; a bright event should separate two readable poses; a transformation keeps identity through a stable landmark; trails need a discontinuity policy.
- **Verdict:** REFERENCE
- **Applies to:** FX-IGNITE; V_DARK_STAND → V_IGNITE; S02, S03; SaberTrailPolicy133; C4
- **How:** The ignition is our transformation: dark silhouette to red-lit lord, bridged by the stable helmet shape, with the 0.18 s emitter flare separating the two poses rather than replacing the body. The trail-discontinuity question is answered by policy: no Trails at all.
- **Check:** QA-CAM-11, QA-VFX-01

### L02-0027 · global, Force effects, lifecycle
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Spatial magic without hidden control denial.md`
- **Gist:** Write each effect's spatial promise before drawing it; stage a target only after the game accepts the state; define success, miss, interruption and target-loss outcomes.
- **Verdict:** CONSTRAINT
- **Applies to:** global; FX-PIN, FX-PUSH, FX-CATCH, FX-HOLD; VaderDirector324 (payload, fallback, restore); UltimateService101 (unchanged); brief §1.2-12; C7, C8
- **How:** The Force pin, push, catch and hold act only on doubles and extras inside the accepted G payload; the real players and bystanders are never moved. Promises: FX-PIN marks T3 and the ceiling, FX-PUSH travels +z and ends, FX-CATCH bursts outward from the palm, FX-HOLD surrounds the opponent and ends at the 14.65 throw; nothing persists as a cage. Outcomes are authored: success, interrupt at any t, setup error to the §9.7 fallback, missing assets to stand-ins. K-01 deals nothing; one damage at 19.30.
- **Check:** QA-LIF-03, QA-LIF-06, QA-NET-01, QA-DMG-01

## 04 Characters and Pop Culture\Cinematic Atlas\Character signature studies

### L02-0028 · blade vs Force, 18.45 grip
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Dante - weapon handling and personality between impacts.md`
- **Gist:** Tools give hands specific behaviour; each tool changes the action shape (long blade arc versus compact point), and transitions between tools must be authored.
- **Verdict:** APPLIED
- **Applies to:** V_DEFLECT_*, V_PIN, V_PUSH, V_CATCH, V_WINDUP; FX-DEFLECT, FX-PIN, FX-PUSH, FX-CATCH; C2, C4
- **How:** The blade draws long-axis shapes (deflections, the stroke); the Force palm draws compact points (pin, push, catch), and the effects follow the tool: compact flares at the blade point, ripples born at the palm. The transitions are authored: palm gestures only while the blade is held low-guard, and the one-hand to two-hand change at 18.45 (left hand travels to the hilt below the right) and back after 19.80, never a pop.
- **Check:** QA-ANI-12, QA-ANI-16, QA-VFX-10

### L02-0029 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\INDEX.md`
- **Gist:** Index of the Dante, Larfleeze cover and collector-versus-improviser studies, with evidence counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting only (L02-0028, L02-0030, L02-0031).
- **Check:** —

### L02-0030 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Larfleeze - verified cover silhouette and possessive performance proposal.md`
- **Gist:** Two inspected Larfleeze covers give a face, hand and crest vocabulary for a candidate silhouette sheet; motion remains unverified.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A candidate's static art and possessive pose proposals; nothing transfers to the corridor, the blade or the Force.
- **Check:** —

### L02-0031 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Signature decisions - collector versus improviser.md`
- **Gist:** Contrasts a collector and an improviser through their object relationships, with ownership, miss, interruption and cleanup exercises for each.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Candidate design verbs for Larfleeze and Dante; its cancellation checklist is carried for this cut by L02-0027.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Character staging references

### L02-0032 · S02, S03, the hilt
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Gambit cards and staff across presentation and gameplay.md`
- **Gist:** A small prop needs different carriers at different scales; the brightest screen occupation is an event that must give the body back quickly.
- **Verdict:** REFERENCE
- **Applies to:** S02, S03; the hilt; FX-IGNITE; C1, C4
- **How:** The hilt is a small prop: at S02's distance (about 22 studs, long lens) it is unreadable, so the ignition reads through the blade's growth and the light on the silhouette; S03's close lens is where hand and hilt are taught. The ignition flare is an event that gives the silhouette back within its 0.18 s growth.
- **Check:** QA-CAM-11, QA-VIS-01

### L02-0033 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\INDEX.md`
- **Gist:** Index of the Gambit and Robbie Reyes staging studies and the prop-led briefs, with attribution exclusions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0032, L02-0034 and L02-0035.
- **Check:** —

### L02-0034 · S08, S09, the Force link
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Robbie Reyes chain and Penance Stare staging.md`
- **Gist:** A chain reads by its curve and active end, not equal flame; a symbolic stage change must then return the real arena and result.
- **Verdict:** REFERENCE
- **Applies to:** S08, S09; FX-PIN, FX-CATCH, FX-HOLD; C1, C4
- **How:** S08's slow motion is our symbolic stage change (time, not scenery); S09 must return real speed and readable corridor geography at 14.10. The Force has no visible connector between palm and target, so negative space and gesture carry the link instead of a glowing chain. The note's white frame is not taken.
- **Check:** QA-VIS-01, QA-VFX-06

### L02-0035 · the hilt and blade, lifecycle
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Two prop-led cinematic briefs for an arena fighter.md`
- **Gist:** Two original prop briefs: a prop-ownership timeline, controlled duplicates, success and miss endings, and a final state matching the server result.
- **Verdict:** APPLIED
- **Applies to:** the hilt (`Vader324Assets`), the blade (FX-BLADE); `CinematicActors104` (310 weapon filter); VaderDirector324 (dress, restore); C7, C8
- **How:** Exactly one saber is visible on Vader's double at every frame: the costume `VaderSaber/Blade` is hidden by the 310 filter and only our welded hilt plus Beam blade show. The opponent's final state (collapsed) matches the single server damage at 19.30; hilt and blade are ours and destroyed at restore. Proposal for C8: a probe that counts visible blade-like parts on Vader's double each sampled frame (must be one hilt, zero costume blades).
- **Check:** QA-LIF-02, QA-VFX-05, QA-DMG-01

## 01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies

### L02-0036 · K-05, K-01, K-03
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - a caring touch with a separate recipient performance.md`
- **Gist:** In a two-person contact both sides perform; the touching surface meets a named surface while the recipient's head stays free to respond.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-01, K-03; TG_STRUCK, TG_CAUGHT, TR_PINNED; C3
- **How:** Receivers are performers, not dummies: at K-05 the guard gives and the head reacts on its own curve after 19.30; in the K-01 hold the opponent's head and chest strain against the stop (back-arched TG_CAUGHT) while the root is frozen at KC; pinned T3's head and limbs hang and stir within the declared noise while the back stays on the ceiling. No receiver part is parented to the blade or the palm.
- **Check:** QA-ANI-18, QA-ANI-12, QA-ANI-17

### L02-0037 · B1, B5, the opponent's decision
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - changing from observer to participant through the whole body.md`
- **Gist:** A reaction is an action transition: hold a readable baseline, break it with the whole body, and give the arrival a concrete task.
- **Verdict:** APPLIED
- **Applies to:** B1–B5; TG_GUARD, TG_CHARGE, TG_LEAP_STRIKE; K-08, K-09; S01, S07, S08; C3
- **How:** The opponent's baseline is the guard at the door (0.30–12.25: weight shifts and scanning within 2°), broken twice: the half-step recoil at 4.40 and the flinch at the D3 rebound (8.05). The decision to fight at 12.25 must break the baseline with chest and shoulders leading before the first stride, and the arrival has a concrete task: the leap strike aimed at Vader's head and chest.
- **Check:** QA-VIS-01, QA-ANI-18, QA-ANI-05

### L02-0038 · S12, look constraints
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - keeping aftermath active through searching attention.md`
- **Gist:** Keep an aftermath active by giving the performer something to find out; map each look target and end once the information is clear.
- **Verdict:** APPLIED
- **Applies to:** B7; S12; V_FINAL; `look` constraints in actors.vader; C2
- **How:** Attention map for the final image: from 20.20 the helmet lowers to the beaten opponent (confirming the result), then rises toward the lens at 21.40 (the next defender is the viewer). The blade stays low at his right and does not follow the head; no root turn between targets. The scene ends on the retraction and the last strobe, with no extra scanning. The note's warning applies: the darkness is ours, but his silhouette must stay readable against the strobing haze.
- **Check:** QA-ANI-03, QA-ANI-16, QA-VIS-01

### L02-0039 · S10a, S12, masked appraisal
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - letting an expression change as consequences become visible.md`
- **Gist:** An expression should change as the consequence becomes visible; with limited faces, carry the change through head, shoulders and hands, shown with its context.
- **Verdict:** APPLIED
- **Applies to:** S10a, S12; TG_KNEEL_RISE, TG_GUARD_LOW; V_FINAL; C2, C3
- **How:** Neither face can act (a mask, any target), so appraisals are body-borne. In S10a the opponent, rising to a knee (16.20–16.90), sees Vader walk out of the haze: head lifts to him, shoulders tighten, the guard comes up at 18.60 (fear turned into last resistance). In S12 Vader's appraisal is the head lowering to the beaten body, with the fallen opponent kept in frame as context.
- **Check:** QA-VIS-01, QA-ANI-18

### L02-0040 · B4, T3 release
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - playful power through fingers eyes and an ordinary object.md`
- **Gist:** Telekinetic control reads through one specific manipulation, gaze and an object; the object is set down when attention moves away.
- **Verdict:** APPLIED
- **Applies to:** B4; V_PIN; T3 (TR_PINNED, drop 12.20); K-03; S06, S07; C2, C3
- **How:** The pin is one specific manipulation: helmet and raised palm on T3 while T3 rises and holds. The release follows attention: when Vader turns to T4/T5 for the push (11.55–11.80) and then to the charge, his left arm lowers and T3 drops (12.20) at least 2 frames after the arm starts down; T3 never stays up after the hand has left the gesture. R6 hands have no fingers, so arm angle and palm orientation carry the control.
- **Check:** QA-ANI-18, QA-ANI-14

### L02-0041 · S01, TG0
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - turning reassurance into protective interposition.md`
- **Gist:** A body becomes protective when it moves between the protected subject and the threat while both stay visible.
- **Verdict:** REFERENCE
- **Applies to:** S01; TG0; TG_GUARD; C1, C3
- **How:** The opponent at TG0 stands between the dark hall and the door: S01's lens behind them should keep both their shoulder line and the door-crack spill visible, so they read as the last line of defence rather than a figure in front of a wall.
- **Check:** QA-VIS-01

### L02-0042 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\INDEX.md`
- **Gist:** Index of six Betrayed acting studies with source identity, sampled positions and the application boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0036…0041.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies

### L02-0043 · K-06, K-10, B6
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - connecting a grounded recovery to the next attack.md`
- **Gist:** A low recovery reads when the support order is authored and the held weapon keeps clearance as the body rises into the next action.
- **Verdict:** APPLIED
- **Applies to:** B6, B7; K-06, K-10; TG_DOWN, TG_KNEEL_RISE, TG_GUARD_LOW; C3
- **How:** After the throw the opponent's recovery is an ordered change of support: back and hip land at TL (15.00) with the declared 1.0 skid, rest at 15.35, then hand to deck, knee, foot (16.20–16.90), then the guard rises (18.60) out of the kneel, so the recovery prepares the last defence. A costume weapon keeps clearance through the rise. Check from the shot camera and a side camera with dust off: no hovering palm, no knee through the deck.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-08, QA-ANI-13

### L02-0044 · FX-IGNITE, FX-PUSH, FX-CATCH
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - handing an effect from the shoulder to the weapon.md`
- **Gist:** An effect needs a readable owner before it grows: a surface cue on the body, a first shape outside it, then the form travelling alone.
- **Verdict:** APPLIED
- **Applies to:** FX-IGNITE, FX-PUSH, FX-CATCH; C4
- **How:** Three checkpoints per row. Ignition: emitter spark at the hilt (4.30) → blade growing over 0.18 s → red light landing on mask and haze. Push: a dark ripple on the palm (11.75) → the wave leaving it (11.80) → travelling +z alone. Catch: ring born at the palm (14.05) → expanding outward alone. No flash replaces the ownership cue.
- **Check:** QA-VFX-10, QA-CAM-11, QA-VIS-01

### L02-0045 · K-01 hold, S12
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - keeping a held result alive without inventing another attack.md`
- **Gist:** A held result stays alive through subordinate secondary motion, not a new attack; choose the shortest readable hold and test with secondary motion off.
- **Verdict:** APPLIED
- **Applies to:** K-01 hold (14.10–14.65); S09, S12; FX-HOLD, FX-AURA-HAZE; C2, C3, C4
- **How:** The suspension is kept alive by the declared strain tremor (≤ 2°), the palm's effort tremor and FX-HOLD's low shimmer, never by a new strike; S12 by the two breaths, the head rise, haze and strobes. Both are reviewed with secondary motion off (the composition must still read) and on (cape and haze never cross the palm or the opponent's face).
- **Check:** QA-ANI-17, QA-ANI-19, QA-VIS-03

### L02-0046 · K-01, S08, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - making a fast approach end in a readable threat stop.md`
- **Gist:** A fast approach should end at a defined stop with a visible safe distance and ordered receiver response, then a wide result showing both bodies.
- **Verdict:** APPLIED
- **Applies to:** K-01; KC; TG_LEAP_STRIKE, TG_CAUGHT; S08, S09; C1, C3
- **How:** Viewed frames `dragon-close-threat/00338.500s.jpg` (a blade held at a throat, the receiver's face turned up) and `00339.250s.jpg` (the wide: both bodies, receiver low, weapon on the floor). K-01 is our threat stop: the leap ends at KC with the fist ≥ 1.0 from the blade and ≥ 2.0 from the palm (the visible safe distance); the extremities overshoot within the declared 2-frame snap, then the torso arches. S09 at 14.10 is the wide result, both full bodies before the flick.
- **Check:** QA-ANI-10, QA-CAM-10, QA-VIS-02

### L02-0047 · S04, S07, S08, destination
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - revealing a large attack without reversing its destination.md`
- **Gist:** Reveal a large incoming threat destination-first so each cut keeps who it is coming for: preparation, first independent form, wide threat, receiving view.
- **Verdict:** APPLIED
- **Applies to:** S04, S07, S08; the bolts; the charge; cuts 6.40, 11.40, 12.60; C1
- **How:** Every threat here has one destination, Vader: S04's bolts leave the lens toward him; the charge starts in S07's background (12.25) moving right → left toward him; S08 keeps the leaping opponent upper right coming at him. The cut pairs at 11.40 and 12.60 are reviewed side by side for "where from, where to".
- **Check:** QA-CAM-06, QA-CAM-10

### L02-0048 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\INDEX.md`
- **Gist:** Index of eight contact and continuity studies from three short intervals of two saved official sources, with decoded-frame verification.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0043…0047 and L02-0049…0051.
- **Check:** —

### L02-0049 · S07→S08
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - handing attention between airborne partners before a target contact.md`
- **Gist:** Two moving actors need distinct jobs; hand attention from a last shared image to an isolated one keeping the focal actor's pose and direction.
- **Verdict:** APPLIED
- **Applies to:** S07, S08 (cut 12.60); TG_CHARGE, TG_LEAP_STRIKE; C1
- **How:** S07's last frames are the shared image (Vader in the foreground after the push, the opponent charging in the background, right → left); S08 opens on the opponent already in the leap, same direction, larger. Jobs stay distinct: the opponent carries the attack, Vader the stop.
- **Check:** QA-CAM-06, QA-VIS-01

### L02-0050 · K-05, S11
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - keeping an armored target readable through contact and separation.md`
- **Gist:** Arrival, established contact and departure are separate readable images with named surfaces, no floating approach and no sticky attachment after separation.
- **Verdict:** APPLIED
- **Applies to:** K-05; S11; V_STROKE_END, TG_STRUCK; FX-STROKE; C3, C4
- **How:** Arrival: the blade's mid segment reaches the guard at 19.30. Established: the 4-frame hold with sparks localized at that point. Departure: the blade continues down to V_STROKE_END (tip near the deck) without dragging the opponent, who collapses on their own path (19.37–20.10). Bulky or armoured targets keep the witness on the guard or armour front face, never inside it.
- **Check:** QA-ANI-10, QA-ANI-12, QA-VFX-07

### L02-0051 · leap apex, T3 lift
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - preserving the floor relationship through a low rescue transition.md`
- **Gist:** A route under an overhead obstruction needs its swept clearance and support phases solved on a locked side camera before dramatic framing.
- **Verdict:** REFERENCE
- **Applies to:** the leap (apex ≈ 4.5), T3's lift to y 14, crossbeams y 13.25; C3, C8
- **How:** Informs two sweeps in C3: the leap arc at large target scales and T3's lift between crossbeams, both checked first on a locked side camera, then in the S06/S08 lenses.
- **Check:** QA-ANI-13

## 01 Cutscenes\Cinematic Atlas\Cutscene direction

### L02-0052 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A Larfleeze candidate cinematic organized around possession.md`
- **Gist:** Proposes possession (notice, claim, guard, retain) as Larfleeze's cinematic premise, distinct from Green Lantern's constructs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A candidate's premise; the general premise-as-verb method is carried by L02-0064.
- **Check:** —

### L02-0053 · grade, S01–S12
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A color crescendo that leaves room for the final image.md`
- **Gist:** Plan colour as a sequence-level progression tied to visible sources, so the climax can still gain emphasis and the ending stays consequential.
- **Verdict:** APPLIED
- **Applies to:** C4 (grade, light programme); S01–S12; FX-BLADE, strobes, FX-STROKE flash; GRADE-PRESSURE
- **How:** Colour strip: S01 cold white panels and door spill (the only white light the cut has) → panels die → black with strobe edges (S02) → the first saturated red is the blade at 4.30 → strobes and orange bolts (S04–S05) → dark low-alpha Force (S06–S07) → red light sliding over the face (S08) → the warm-red flash at 19.30 as the warmest event → S12 strobes only → black. Strobe amplitude stays below the blade so the blade is the brightest red in every shot. Proposal for C4: check this strip at thumbnail size and in greyscale.
- **Check:** QA-VFX-02, QA-VFX-06, QA-CAM-11, QA-LIF-02

### L02-0054 · C8 review
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A directors review that produces specific revisions.md`
- **Gist:** Replace "make it more epic" with layered review: find the earliest failure, record evidence, the desired behaviour, the smallest change and its regression risk.
- **Verdict:** APPLIED
- **Applies to:** C8 (QA-VIS passes, defect log); 06 Build log; brief §9.9
- **How:** Review order equals build order: mannequin camera pass (geography, the −x law), bodies with effects off (B5–B7 first), then VFX, light, aura and audio, then the owner's Play recording. Each defect row records first visible frame, the must-read line it threatens, the layer, the smallest change and its risk; items are marked observed, inferred or not checked.
- **Check:** QA-VIS-01, QA-VIS-04

### L02-0055 · K-05, B7
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A fast final punch that still reads as the culmination.md`
- **Gist:** Keep the decisive hit fast; make it the culmination through prepared attention, a distinct function and an unmistakable consequence, not by slowing it.
- **Verdict:** APPLIED
- **Applies to:** B6, B7; K-05; S10, S11; V_WINDUP; FX-STROKE; C2, C5
- **How:** The stroke stays 7 frames (19.18–19.30); the only slow motion ended at 13.90. Culmination comes from preparation (the inevitable walk in S10, the held two-handed wind-up 18.45–19.18, the hush with beds silent in [19.18, 19.30)), a distinct function (two-handed overhead, unlike every one-handed deflection) and the consequence (sparks, collapse, then the blade going out). The 4-frame hold is presentation; damage stays at 19.30.
- **Check:** QA-ANI-09, QA-AUD-03, QA-DMG-01

### L02-0056 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A giant construct dragon must perform the finale.md`
- **Gist:** The Green Lantern finale's construct dragon must perform the decisive action, announced by features and staged with scale anchors.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's approved finale; no construct appears in this cut.
- **Check:** —

### L02-0057 · global, determinism
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A novelty budget for repeated casts.md`
- **Gist:** A repeatedly cast ultimate rests on lasting satisfactions and spends novelty on one or two deliberate changes; variation stays bounded and reproducible.
- **Verdict:** APPLIED
- **Applies to:** global; B2, B3, B5, B7; VaderData324; strobe and blade-flicker programmes; C4, C8
- **How:** Stable signature beats: the ignition in the dark, the walk through fire, the catch, the stroke and the darkness. The one deliberate novelty is the slow-motion catch. The "irregular" strobe failures and the blade's 7–11 Hz flicker are seeded, so every cast is identical; only the target's costume and scale vary. Proposal for C8: add a three-casts-in-a-row viewing to the owner's Play checklist.
- **Check:** QA-LIF-04, QA-FPS-03

### L02-0058 · value windows in the dark
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A readable value window inside dense energy spectacle.md`
- **Gist:** Reserve a local light-dark window around the decisive body or contact per beat, and find the closing layer by hiding layers one at a time.
- **Verdict:** APPLIED
- **Applies to:** S02, S04, S06, S08, S11, S12; FX-AURA-HAZE, strobes, FX-BOLT; C4 (readability audit), C1
- **How:** Windows per beat: S02 the blade and silhouette against black; S04 the bolt paths and the far deflection flares; S06 T3's silhouette against the remaining ceiling light; S08 the palm and the opponent's face crossed by red light; S11 the guard at the contact; S12 his silhouette against the strobing haze. The haze is the likeliest layer to close them. Proposal for C4: add these six masks to the readability audit, checked in greyscale at 4:3 by hiding one layer at a time.
- **Check:** QA-CAM-10, QA-VFX-06, QA-VIS-01

### L02-0059 · §8.3 contract
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A shared beat contract for camera animation audio and VFX.md`
- **Gist:** Before polishing, write one beat contract (meaning, owner, participants, evidence per event) so camera, animation, audio and effects agree and damage stays with the game.
- **Verdict:** APPLIED
- **Applies to:** brief §8.3; C7 (real ↔ τ table); C5 cue table; VaderDirector324; UltimateService101
- **How:** The §8.3 table is the contract and C7's conversion table gives every event its real t and τ. Per deflection, the bolt meets the blade, FX-DEFLECT fires and the deflection cue plays on the same frame (6.95, 7.30, 7.90, 9.15, 9.55), with the S04/S05 lens already framing the blade. Breath and strobes run on real t, bodies on τ. Everything is sampled from t, so no delayed callback survives an interrupt; damage stays at 19.30 on the server.
- **Check:** QA-FPS-02, QA-AUD-04, QA-LIF-03, QA-CON-02

### L02-0060 · setups and payoffs
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A visual setup that earns its later payoff.md`
- **Gist:** A payoff is earned when an earlier noticeable detail gains a new function; keep a visual similarity between the appearances and a truthful fallback.
- **Verdict:** APPLIED
- **Applies to:** S01, S02, S04, S06, S07, S12; crates C1/C2; panels; the door; C1, C4
- **How:** Setups planted in S01: the crates (D3 rebounds into C2 at 8.05), the ceiling panels (T3 pinned against the dead ones), the door spill (the charge starts there and S12 looks back from there), the first breath (the last breath in the dark at 22.40). The ignition is paid off by the retraction at 22.80. If `Vader324Assets` is missing, the part-built hall keeps every place, so no payoff points at nothing.
- **Check:** QA-VIS-01, QA-LIF-06

### L02-0061 · density
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Action density is different from cutting faster.md`
- **Gist:** Action density is the count of meaningful changes the viewer can follow, not edits per second; draw cut and event timelines separately, look for gaps.
- **Verdict:** APPLIED
- **Applies to:** brief §5, §8.3; S01–S12; C1
- **How:** Twelve cuts in 25 s, with events every 0.25–0.75 s through B3–B7. The two low-density stretches are deliberate and carried: B1 by the panels dying every 0.40 s and the breath, S12 by the breaths, the head rise, the retraction and the last strobe. Retell test after one viewing: lights die, ignition, fire turned aside, pin, push, catch, throw, walk, stroke, darkness.
- **Check:** QA-VIS-01, QA-CAM-01

### L02-0062 · K-01, the throw
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Aerial exchanges need a shared body-space contract.md`
- **Gist:** Mid-air exchanges need one explicit shared action frame with separation, facing and contact surfaces at each phase, plus a gravity reference.
- **Verdict:** APPLIED
- **Applies to:** K-01; the leap and the throw; hall space H; C3, C7
- **How:** Both bodies are authored in H: the ballistic leap from (0.4, 0, 33.5) at 12.75 ends at KC at 14.05; separation and facing are fixed at take-off, stop and release; there is no contact surface (palm ≥ 2.0 from the fist). The opponent's velocity changes only at the stop and after the palm's flick (14.65), never before it. Deck plates and ceiling ribs stay in S08/S09 as the gravity reference; scales 0.8–2.0 move KC by C3's rule.
- **Check:** QA-ANI-10, QA-ANI-14, QA-ANI-18

### L02-0063 · seven actors
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\An attention schedule for three or more active characters.md`
- **Gist:** Give each beat one primary actor, a supporting action and a background state; separate many actors with timing offsets and space before colour.
- **Verdict:** APPLIED
- **Applies to:** B1–B7; T1–T5, the opponent, Vader; C1, C3
- **How:** Seven actors make this a real schedule: B1 primary the defenders and the opponent aiming, support the dying lights; B2 Vader; B3 Vader's deflections, support the staggered fire, T2's drop as the one background event; B4 the gesture and T3, then T4/T5; B5 the leap meeting the palm; B6 the thrown opponent, then Vader; B7 the stroke. Fire cadence is staggered per trooper, never a volley in lockstep.
- **Check:** QA-VIS-01, QA-ANI-18

### L02-0064 · premise
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\An ultimate premise expressed as a dramatic verb.md`
- **Gist:** Express an ultimate as one sentence (actor, verb, obstacle, decisive change) and a verb chain that survives effects removal and storyboard shuffling.
- **Verdict:** APPLIED
- **Applies to:** global; brief §3.1–3.2; B0–B7
- **How:** Premise: Darth Vader walks through the last defenders' resistance and ends it without ever hurrying. Verb chain: withhold (B1) → reveal (B2) → advance (B3) → overpower (B4) → stop (B5) → discard (B6) → finish and vanish (B7). Shuffle test on S01–S12 cards; a silent effects-off viewing must yield "nothing they did slowed him".
- **Check:** QA-VIS-01

### L02-0065 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Battery charging as visible causality rather than a pause.md`
- **Gist:** The Green Lantern battery charge must show a source, an accumulating path and a release into the final construct, not a glow pause.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's battery finale; the "a hold must keep the story moving" point is carried by L02-0045 and L02-0112.
- **Check:** —

### L02-0066 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Believable Corps arrivals instead of instant formation snaps.md`
- **Gist:** Green Lantern Corps members must travel into formation along readable paths with deceleration and settling, not snap into place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Ensemble arrivals for Green Lantern; our defenders are in place from the first frame and never arrive.
- **Check:** —

### L02-0067 · shake
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Camera shock that follows force instead of random noise.md`
- **Gist:** Camera response should follow a specific force (direction, onset, settle) over a base path that reads without shake, with no default roll.
- **Verdict:** APPLIED
- **Applies to:** C1 (impulses, CAM-PRESSURE); S07, S08, S09, S11; VaderDirector324
- **How:** Impulses follow forces: the push (11.80) along +z, the catch (14.05) a small outward pulse from the palm, the flick (14.65) an FOV punch, the landing (15.00) down, the stroke (19.30) down along the blade path. S01–S03 and S10 carry no shake: their pressure is path (push-ins, the 0.15° drift, the breath dolly), never handheld wobble. Roll stays 0, and each impulse settles before the next cut.
- **Check:** QA-CAM-08, QA-CAM-07, QA-ACC-03

### L02-0068 · interrupts
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Cancellation must preserve what actually happened in the story.md`
- **Gist:** A cancelled cinematic recovers to the last true state, keeps presentation apart from outcome, and never restores over a newer sequence.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (interrupt, lease, fallback); C7, C8
- **How:** At the brief's interrupt times: 2.0 and 4.31 restore with nothing implied; 13.2 (inside the slow) and 14.07 (inside the hold) restore without showing a throw or a stroke; after 19.30 the server's single damage stands and restore does not undo it. The minimal fallback still lands the stroke at 19.30 on the same clock. Restore touches the camera only while `CameraLease324` is ours; nothing is queued.
- **Check:** QA-LIF-03, QA-LIF-05, QA-DMG-01

### L02-0069 · S11, K-05, deflection stills
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Compose the impact in screen space before adding shock.md`
- **Gist:** Compose each impact as approach vector, contact location, receiving mass and exit direction in screen space, then add effects and shake around it.
- **Verdict:** APPLIED
- **Applies to:** S11; K-05; S04, S05 (deflections); FX-STROKE; C1, C8
- **How:** S11 is composed first: both full bodies, the blade arriving overhead and down onto the raised guard, the contact kept off the door spill's brightest band, the collapse exiting low. Review frames 1157, 1158, 1162 and 1164 as silhouettes, then with the base camera, then with full effects and shake. The same order applies to each deflection still in S04/S05: blade, bolt and outgoing direction before any flare.
- **Check:** QA-CAM-05, QA-VIS-02, QA-VFX-06

### L02-0070 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Construct choreography as a sentence of useful transformations.md`
- **Gist:** Green Lantern construct sequences should read as a sentence of useful transformations, each form keeping a feature of the last.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Construct grammar for Green Lantern; Vader builds nothing.
- **Check:** —

### L02-0071 · cut purposes
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Cut when the action changes the viewers question.md`
- **Gist:** Cut when the next shot answers or changes the viewer's question; keep a cut-purpose ledger and test the edit without music.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; C1 (cut audit)
- **How:** Cut-purpose ledger: 3.30 "what is in the dark?"; 4.90 "what is it?" (the mask); 6.40 "what will they do?" (fire); 8.50 "can they stop him?"; 10.20 and 11.40 "what else can he do?" (pin, push); 12.60 "can the last fighter reach him?"; 14.10 "what now?"; 15.60 "will he stop?"; 18.40 the stroke; 20.20 the result. The first review is picture-only; breath and hum are added afterwards, because this cut relies on sound before image.
- **Check:** QA-VIS-01, QA-CAM-01

### L02-0072 · S12 vs the clash frame
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Design the ending image before the middle spectacle.md`
- **Gist:** Design the final relationship image first, plan the arrival into it, and make sure no stronger image earlier steals the culmination.
- **Verdict:** APPLIED
- **Applies to:** B7; S12; S08 clash frame; S11; C1, C8
- **How:** S12 is fixed by the brief: low and wide from near the door, his silhouette over the fallen opponent in strobing red haze, blade low, then retraction and darkness. The risk is the S08 clash frame, deliberately the iconic image. Proposal for C8: run an unlabelled silhouette strip (S02 ignition, S08 clash, S11 stroke, S12) in the QA-VIS pass; reviewers should name S11 as the culmination and S12 as the result, while S08 may stay the most memorable image.
- **Check:** QA-VIS-01, QA-VIS-04

### L02-0073 · τ vs real cues
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Diagnose cue offsets by finding the first disagreement.md`
- **Gist:** When a beat feels late, find the first track diverging from the beat contract instead of shifting all cues; separate start time from perceived emphasis.
- **Verdict:** APPLIED
- **Applies to:** C8 (event-sync table, defect log); C5; QA324V
- **How:** The risks here are the clock split (bodies and τ-tagged particles on τ; audio, strobes and flashes on real t) and the saber approximation built from bank sounds whose transient may peak late inside the asset. For a late-feeling deflection or catch, compare body frame, effect frame and sound frame in QA-FPS-02's table first, then measure where the bank sound's peak sits before moving its start.
- **Check:** QA-FPS-02, QA-AUD-04, QA-LIF-04

### L02-0074 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Earth-to-run transitions with a continuous Flash trail.md`
- **Gist:** The Flash's Earth-view trail must hand over to his sprint with matching tangent, direction and gait phase.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A Flash-specific scale transition; the general motion-match rule is carried by L02-0081.
- **Check:** —

### L02-0075 · Force consequences
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Environmental consequences that explain force and scale.md`
- **Gist:** Let the environment explain force with a hierarchy (primary at the contact, secondary spreading, distant for scale), staggered and directed away from the cause.
- **Verdict:** APPLIED
- **Applies to:** FX-PIN, FX-PUSH, FX-STROKE, FX-PANELS; K-03, K-04; C4
- **How:** Pin: primary at T3's back on the ceiling (ripple, dust), secondary a ceiling panel flickering out, distant a lamp stuttering. Push: primary the wave at the palm, secondary T4/T5 into the walls (12.05/12.10) and deck dust swept +z, distant the strobes stuttering. Stroke: sparks at the guard, then deck sparks, then embers. Everything moves away from its cause and exists only at O, removed at restore.
- **Check:** QA-VFX-10, QA-VFX-05, QA-VIS-01

### L02-0076 · escalation
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Escalation through changed problems rather than larger explosions.md`
- **Gist:** Escalate by changing the problem rather than enlarging the explosion; keep one familiar element per beat and a deliberate restraint before the peak.
- **Verdict:** APPLIED
- **Applies to:** B1–B7; C5 (hush), C4
- **How:** Problem chain: they cannot see him (B1–B2) → their fire cannot stop him (B3) → their numbers cannot (B4) → their best fighter cannot reach him (B5) → they cannot rise (B6) → it ends (B7). The familiar element in every beat is the walk with the breath. Restraints before the peaks: the 1.0 s of black and breath before the ignition, the slow motion before the catch, the hush and the held wind-up before the stroke.
- **Check:** QA-AUD-03, QA-VIS-01

### L02-0077 · the leap
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Flight choreography built from destinations and decisions.md`
- **Gist:** Flight needs a destination, an obstacle and visible decision points; the camera relation (lead, follow, observe) is chosen per decision, with depth layers for orientation.
- **Verdict:** REFERENCE
- **Applies to:** the leap (12.75–14.05); S07, S08; C1, C3
- **How:** The opponent's leap has a destination (Vader), a decision point seen in S07's background (the charge at 12.25, take-off at 12.75) and an observing camera (S08's orbit); ribs and lamps give the corridor its depth layers.
- **Check:** QA-CAM-06

### L02-0078 · tone
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Humor and surprise without deflating the decisive hit.md`
- **Gist:** Place humour where it does not weaken the decisive contact; protect the contact interval and keep the hero's established tone.
- **Verdict:** REFERENCE
- **Applies to:** B5, B7; C2, C3, C5
- **How:** Confirms a tone decision: no comic beat, no exaggerated recoil and no comic treatment (brief §1.2-8). The protected intervals are 13.70–14.65 and 18.45–20.10.
- **Check:** QA-VIS-01

### L02-0079 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\INDEX.md`
- **Gist:** Index of the cutscene-direction atlas grouped by premise, transitions, ensemble, constructs, synchronization and recovery, with evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; every listed note has its own entry (L02-0052…0092).
- **Check:** —

### L02-0080 · late start, bystanders
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Late observers should see the current beat rather than replay history.md`
- **Gist:** A late observer should see the current beat, not a replay of one-time startup cues; observers keep their own control and camera.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324 (participants only), VaderFX324 (stateless sampling); C5; C8 QA-NET
- **How:** Only participants run the director; bystanders keep their camera and movement. A late start enters at `C.Shot(t)` and `C.Tau(t)`: at 4.31 the blade is already lit with no ignition replay; at 13.2 the orbit and slow motion are in progress; the panels already dead stay dead; no burst, cue or caption older than 0.25 s plays.
- **Check:** QA-NET-01, QA-NET-02, QA-AUD-04

### L02-0081 · cuts 11.40, 14.10, 15.60
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Match cuts that preserve motion instead of only shape.md`
- **Gist:** A match cut should carry two or three motion properties (screen position, direction, apparent speed, scale change), checked on a short silent loop.
- **Verdict:** APPLIED
- **Applies to:** S06→S07 (11.40), S08→S09 (14.10), S09→S10a (15.60); C1
- **How:** 11.40: T3 pinned high stays high in S07's frame and Vader keeps his +z direction. 14.10: the suspended opponent stays upper right and the palm keeps its direction from the same −x side, closer. 15.60: the opponent skids +z out of S09, and S10a picks them up on the axis looking −z, a declared neutral shot motivated by the new question. Each cut gets a loop of the last and first 0.25 s as grey silhouettes with the tracked torso's screen path marked.
- **Check:** QA-CAM-06, QA-CAM-01, QA-VIS-01

### L02-0082 · aspects
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Mobile shot variants that preserve the same dramatic information.md`
- **Gist:** Narrow viewports need the same dramatic information, not just a wider zoom; list indispensable elements per shot and compare captures at each supported shape.
- **Verdict:** APPLIED
- **Applies to:** C1 (aspect lines); S02, S06, S08, S11, S12; letterbox; QA-ACC-07
- **How:** Indispensable per shot: S02 the ignition point in the centre third; S06 the raised hand and T3; S08 the palm, the helmet, the opponent's torso and the blade between; S11 the guard at the contact; S12 his silhouette and the fallen opponent. These rows are captured at 16:9, 4:3, 21:9 and 19.5:9 inside the 10 % letterbox and above the subtitle band.
- **Check:** QA-ACC-07, QA-CAM-05, QA-CAM-10, QA-CAM-11

### L02-0083 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Mogo must cause an observable change in the scene.md`
- **Gist:** Mogo's beat in the Green Lantern cut must show source, path and result, feeding the finale rather than replacing it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's Mogo beat; the source-path-result rule is carried for our effects by L02-0044.
- **Check:** —

### L02-0084 · haze and cape as occluders
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Occlusion wipes that belong to the choreography.md`
- **Gist:** An occluder crossing the frame must have a source, path and depth; it must not hide relocations, invalid contact or missing animation.
- **Verdict:** REFERENCE
- **Applies to:** S08, S10b; FX-AURA-HAZE; the cape; C1, C4
- **How:** The cut uses hard cuts, no wipes. Two near-occluders have a source in frame and must hide nothing: the haze Vader walks out of in S10 (its source is his body and the floor mist) and his cape crossing S08's orbit.
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0085 · Vader's choices
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Power choices that reveal character without inventing canon.md`
- **Gist:** Choose how a power is used to reveal the character; label interpretation as proposal and name the equally effective option the hero did not take.
- **Verdict:** APPLIED
- **Applies to:** B3–B7; brief §3.2, §7.4; C2, C6
- **How:** His choices: he never runs or dodges; he turns bolts aside with economy, not flourish; he uses the Force with small gestures (pin, push, a raised palm); he stops the last fighter without touching them; he ends it with one stroke. Unchosen options, named in C6 as our interpretation: the choke (his X, used in v120), a saber throw (his C), a flurry. Silhouette test against Maul's and Grievous's saber staging: unhurried economy must make him unmistakable.
- **Check:** QA-VIS-01

### L02-0086 · the opponent as participant
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Preserving the opponent as a believable participant.md`
- **Gist:** Give the opponent an intelligible response to each beat, never reacting before its cause, with proportion-specific staging and a truthful fallback if the target disappears.
- **Verdict:** APPLIED
- **Applies to:** B1–B7; TG_* poses; C3; VaderDirector324 fallback
- **How:** Receiver column: guards the door → recoils at the ignition (4.40) → flinches at the D3 rebound (8.05) → chooses to charge (12.25) → commits the leap (12.75) → strains in the hold → is thrown (14.65) → tries to rise (16.20) → raises a guard (18.60) → takes the stroke (19.30) → lies beaten, one weak breath (≥ 21.0). Every reaction starts at or after its cause; scales 0.8–2.0 are solved by C3; a vanished target routes to the §9.7 fallback.
- **Check:** QA-ANI-18, QA-ANI-10, QA-LIF-03

### L02-0087 · reaction beats
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Reaction shots that change the meaning of the next action.md`
- **Gist:** A reaction earns screen time only when it changes the next beat's meaning; embed it in wider shots and never before its cause.
- **Verdict:** APPLIED
- **Applies to:** S03 (head turn 5.60), S10a (kneel-rise 16.20); C1, C2, C3
- **How:** Two true reaction beats: Vader's head turn toward the defenders at 5.60, which turns S04's fire into a response to his attention, and the opponent rising to a knee in S10a, which turns the walk into the approach to a last stand. No reaction close-up follows any hit; the masked Vader and any helmeted target react with head and shoulders.
- **Check:** QA-ANI-18, QA-VIS-01

### L02-0088 · return
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Return to gameplay with an orientation the player can use.md`
- **Gist:** The release is part of the direction: end on an orienting image, release only the cinematic's own contribution, resolve the current subject.
- **Verdict:** APPLIED
- **Applies to:** B7; S12; VaderDirector324 (restore under black at 24.60, lease); C7
- **How:** The cut ends in black by design, so orientation comes from the gameplay camera after the fade-up (24.60–25.00). Under black the director removes only what it created (grade, DOF, letterbox, Lighting/Atmosphere snapshot restored, the hall left parked or destroyed), releases `CameraLease324` if still held and sets `CameraSubject` to the player's current Humanoid, which may have respawned, instead of reapplying a CFrame saved at 0.00.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05

### L02-0089 · reveal ladder
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Reveal a power through consequences before full exposure.md`
- **Gist:** Reveal a large presence through a ladder of clues (seen, inferred, unknown), each adding a new fact without a separate pause.
- **Verdict:** APPLIED
- **Applies to:** B1, B2; S01, S02, S03; panelsDie1…5, breath1, ignite, headTurn; C1, C4, C5
- **How:** Reveal ladder: the lights die toward the lens (something is coming down the hall), the breath at 2.80 (it is him), the ignition at 4.30 (identity and weapon), the mask lit from below in S03 (full exposure), the head turn at 5.60 (intent). Each rung arrives inside action; the only held mystery is the 1.0 s of black and breath before the ignition.
- **Check:** QA-VIS-01, QA-CAM-11

### L02-0090 · status track
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Status changes that make a powerful hero interesting.md`
- **Gist:** Track the audience's belief about who controls the situation; show status changes through posture and camera relation, not random stumbles.
- **Verdict:** APPLIED
- **Applies to:** B1–B7; S01, S03, S06, S08, S10b, S12; C1 (lens heights), C2, C3
- **How:** Status track: the defenders believe they hold the door (lit, aiming, B1); the dark takes that away; the ignition makes the dark his; their fire changes nothing; at B5 the opponent seizes the initiative with the leap, and the palm reverses it in an instant; after the throw they can only try to rise. Low lenses on Vader (S03, S06, S10b) and the lens above the beaten opponent carry it; Vader never stumbles or hurries.
- **Check:** QA-VIS-01

### L02-0091 · duration
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Structuring a forty-second ultimate without forty seconds of waiting.md`
- **Gist:** A requested duration is a constraint, not a reason to stretch actions; allocate time to discoveries and consequences; add a missing chapter, never padding.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (25.00 s, locked); B0–B7; C1, C5
- **How:** The brief's 25.00 s follows the content: withholding and reveal 4.0, fire 3.8, Force 2.4, clash 3.0, throw and walk 4.4, stroke 1.8, final image and return 5.7. Nothing is slowed except the one deliberate window before K-01. The owner's 2026-10-16 queue line asked ~40 s for a list that names Darth Vader; that conflict goes to open question 1.
- **Check:** QA-CON-01, QA-VIS-01

### L02-0092 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Web-swing staging starts with an anchor the viewer can infer.md`
- **Gist:** A web swing reads when line, anchor and body arc agree, with load and release events and a fallback if the anchor is missing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Spider-Man web staging; this cut has no tethers.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Cutscene motion studies

### L02-0093 · D1–D5, K-02, K-05
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - distinguishing near overlap from confirmed projectile contact.md`
- **Gist:** Screen overlap is not contact; audit projectile centre, target envelope and the authoritative result separately, and put the brightest accent where the contact really is.
- **Verdict:** APPLIED
- **Applies to:** D1–D5, K-02, K-05; FX-DEFLECT, FX-STROKE; C3 (bolt table), C8
- **How:** A bolt crossing the blade on screen is not a deflection: the bolt-intercept probe measures in 3D that the bolt centre passes within 0.15 of the blade segment (hilt + 0.6 … tip) on the deflection frame, and the outgoing bolt starts there. The D3 rebound's spark origin sits on C2's surface within 0.1. FX-DEFLECT and FX-STROKE origins sit on the 3D contact points and render in front of the bodies from the shot lens.
- **Check:** QA-VFX-10, QA-ANI-10, QA-DMG-01

### L02-0094 · B4 overlap
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - overlapping a new hand accent with an outgoing orb aftermath.md`
- **Gist:** Overlapping beats stay organised when the outgoing result stays local to its contact and the next action starts from a separate, readable body centre.
- **Verdict:** APPLIED
- **Applies to:** B4; K-03, K-04; FX-PIN, FX-PUSH; S07; C4
- **How:** The pin is still holding (10.55–12.20) when the push begins (11.55): T3's ripple stays local on the ceiling and does not follow the palm, while the push starts at the palm, a separate centre, aimed at T4/T5. Vader's cape and the haze must not hide the left arm during 11.55–11.80. Review an animation-only pass of frames 693–733 first, then with effects.
- **Check:** QA-VFX-10, QA-VIS-02

### L02-0095 · muzzles, rebounds, the wave
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - separating a projectile from its launching pose.md`
- **Gist:** A projectile reads as emitted when early proximity shows ownership and growing space shows travel, with no positional jump at the handoff.
- **Verdict:** APPLIED
- **Applies to:** FX-MUZZLE, FX-BOLT, FX-DEFLECT, FX-PUSH; bolt table; C3, C4
- **How:** Each bolt is born at its trooper's muzzle witness under FX-MUZZLE and then travels on its own straight τ line; each deflected bolt is reborn at the deflection point with its new direction; the push wave leaves the palm's evaluated position at 11.80. In every case the effect's centre is continuous across the switch from attached to independent, checked from the shot lens and a side camera.
- **Check:** QA-VFX-10, QA-FPS-01

### L02-0096 · residue rule
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - transferring attention from the vertical column to the hands.md`
- **Gist:** Attention can move to the next action while a low, dim residue of the previous event remains; reduced height and brightness mark it as aftermath.
- **Verdict:** APPLIED
- **Applies to:** FX-IGNITE, FX-PUSH, FX-CATCH, FX-STROKE; C4 (phases)
- **How:** Residue rule for C4: the ignition flare settles to a faint glow at the emitter before the head turn (5.60); the push leaves low deck dust while attention moves to the charge; the catch ring is gone and only FX-HOLD's dimmer shimmer remains during the hold; the stroke leaves low embers into S12. Residue is never as bright or as tall as the next event.
- **Check:** QA-VIS-01, QA-VFX-04

### L02-0097 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\INDEX.md`
- **Gist:** Index of sixteen motion studies over four dense intervals (Dr. Fate, Still Here, The Hex, The Call) with exact seek positions and limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and sampling record; the studies are L02-0093…0096 and L02-0098…0109.
- **Check:** —

### L02-0098 · the pin, the catch dust
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - a hand gesture can own an effect that starts at the ground.md`
- **Gist:** A gesture can own an effect whose visible origin is elsewhere; intent, origin and affected region are separate things to stage.
- **Verdict:** APPLIED
- **Applies to:** S06, S08; V_PIN, V_CATCH; FX-PIN, FX-CATCH; C1, C4
- **How:** The Force has no beam, so its staging is exactly this split: intent at Vader's raised palm, origin and effect at T3's body and the ceiling (pin), at the deck under the suspended opponent where dust lifts (catch). S06's lens behind his shoulder looking up holds both hand and ceiling in one frame, so no connecting line is needed; if review cannot link them, improve the pose or framing, not the particle count.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0099 · receiver cuts
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - locating the encounter across the receiver cut.md`
- **Gist:** On a cut to the receiver, show the body and target region first, then the incoming connection, then the local result.
- **Verdict:** APPLIED
- **Applies to:** S05, S09, S10a, S11; C1
- **How:** S05 opens with the blade already framed before D4/D5 arrive right → left; S09 opens at 14.10 on the suspended body before the flick; S10a opens at 15.60 on the opponent at TL before Vader walks into frame; S11 opens at 18.40 with both full bodies and the guard before the stroke. No shot introduces its receiver on the contact frame.
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0100 · K-05, S08 face
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - preserving the receiving pose while purple detail changes scale.md`
- **Gist:** Keep an effect's densest detail local and off the face so the receiver's pose, a costume accent and the contact region stay separable.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-01; FX-STROKE, FX-HOLD; S08, S11; C4
- **How:** FX-STROKE's sparks spray from the guard contact along the blade direction, down and away, keeping the opponent's head readable at frames 1158–1164; FX-HOLD's shimmer wraps the limbs and torso, never the face, so the red light crossing the face in S08 reads. Review with the face masked, then the contact masked; the target's own costume accents stay visible beside the sparks.
- **Check:** QA-VFX-06, QA-VFX-07, QA-VIS-02

### L02-0101 · FX-PUSH rings edge-on
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - tracking the open curve before the ribbon straightens.md`
- **Gist:** A travelling ribbon reads through a succession of distinct screen silhouettes with internal gaps; test it from a fixed camera and edge-on before adding detail.
- **Verdict:** REFERENCE
- **Applies to:** FX-PUSH, FX-CATCH; S07, S08; C4
- **How:** The edge-on warning matters here: rings travelling +z face the lens in an axis view but collapse to thin lines from S07's lateral −x lens, and the catch ring faces +z/−z while S08 orbits. Proposal for C4: build FX-PUSH from volume-like distortion puffs (or ring sprites oriented toward each shot's lens) and check FX-PUSH from S07 and FX-CATCH from S08's 14.05 key.
- **Check:** QA-VIS-01, QA-VFX-10

### L02-0102 · leap and throw silhouettes
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - aligning the recovered body with the flight envelope.md`
- **Gist:** In flight, pose and energy envelope agree on direction; the brightest part never hides the lead anatomy, and a fixed camera still reads motion.
- **Verdict:** APPLIED
- **Applies to:** TG_LEAP_STRIKE, TG_THROWN; the leap, the throw; S08, S09; C3
- **How:** With no trails, the pose alone carries direction: TG_LEAP_STRIKE leads with the head and the cocked striking arm along the leap (−z), legs trailing; TG_THROWN leads with the back and hips along +z. Test each in a fixed side view with no effects; the slow-motion orbit must not be the only thing making the leap feel fast.
- **Check:** QA-ANI-14, QA-VIS-01

### L02-0103 · S02 ignition location
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - maintaining a launch location before the large flare.md`
- **Gist:** Before a flare grows, give the event a location and scale reference in a view where a compact cue precedes expansion.
- **Verdict:** APPLIED
- **Applies to:** S02; ignite (4.30); V0; FX-IGNITE; C1, C4
- **How:** S02 establishes where the ignition will happen before it does: strobe edges catch the ribs and the silhouette standing at V0 far down the hall, at the frame's centre third. The emitter spark (compact cue) precedes the 0.18 s blade growth, and the red light then expands onto the walls around that point, never filling the frame before the location reads.
- **Check:** QA-CAM-11, QA-VIS-01

### L02-0104 · no smear
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - treating the bright smear as a bounded readability gap.md`
- **Gist:** A brief bright abstraction may keep direction while losing anatomy; it must be bounded, restore a recognizable pose immediately and never hide a meaningful contact.
- **Verdict:** REFERENCE
- **Applies to:** flashes at 14.05 (dark pulse) and 19.30 (warm red); S08; C4
- **How:** Confirms our stance: no abstracting smear. The 14.05 pulse is dark, the 19.30 flash is warm red at transparency ≥ 0.75, and the slow motion keeps full anatomy, so both bodies stay recognizable through K-01 and K-05.
- **Check:** QA-VFX-02, QA-VFX-06

### L02-0105 · S03 mask lenses
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - using eye exposure without flooding the close-up.md`
- **Gist:** A small bright cue at the eyes can signal intent in a close-up if it stays bounded by readable facial landmarks.
- **Verdict:** REFERENCE
- **Applies to:** S03; the helmet; FX-AURA-RIM; C1, C4
- **How:** Informs S03: the mask's lenses and grille may catch the blade's red light from below as a bounded reflection, but nothing on him emits (characters must not glow, no Highlight), and the helmet's ridge and lens shapes stay readable rather than merging into one red glow.
- **Check:** QA-VIS-01

### L02-0106 · Force phase changes
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - coordinating finger closure with the energy phase change.md`
- **Gist:** Tie an energy phase change to the performer's strongest silhouette change so the release looks chosen, not timer-driven.
- **Verdict:** APPLIED
- **Applies to:** V_PIN (10.55), V_PUSH (11.80), V_CATCH (14.05), V_FLICK (14.65); FX-PIN, FX-PUSH, FX-CATCH, FX-THROW; C2, C4
- **How:** R6 hands have no fingers, so the strongest silhouette change is the arm: the palm reaching its peak at 10.55 (T3 hits the ceiling), the thrust's full extension at 11.80 (wave), the palm arriving forward at 14.05 (ring), the palm turning at 14.65 (throw). C4 tests each effect 2 frames before, on and after the peak and keeps the one that reads as his decision; the troopers and the opponent respond ≥ 2 frames after the peak.
- **Check:** QA-ANI-18, QA-VIS-01

### L02-0107 · the push spread
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - distributing a response without losing the foreground gesture.md`
- **Gist:** A distributed response reads when each local reaction belongs to an object at its own depth while the foreground gesture stays compact and unblocked.
- **Verdict:** APPLIED
- **Applies to:** S07; V_PUSH; T4, T5; K-04; FX-PUSH; C1, C4
- **How:** The push's spread is local reactions at their own depths and times (T4 at 12.05, T5 at 12.10, dust along the deck, a strobe stutter), not one screen overlay, while Vader's palm stays a compact unblocked shape in S07's foreground. The nearest reaction never covers the palm, and distant ones are not brightened to compensate.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0108 · decay order at the end
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - ending the hand glow before all aftermath disappears.md`
- **Gist:** End the primary glow first, let restrained local residue finish without implying a hazard, and never revive an old glow on interruption.
- **Verdict:** APPLIED
- **Applies to:** B7; deactivate (22.80–22.95); FX-DEACTIVATE, FX-AURA-HAZE, FX-FINAL; VaderFX324 teardown; C4
- **How:** Decay order: the blade and its PointLight end first (22.80–22.95), the haze thins as residue, the strobes carry to the last pulse (23.60), then darkness and the cover at 24.30. An interrupt at 23.0 restores without relighting the blade, and no late update re-emits anything.
- **Check:** QA-VFX-08, QA-LIF-03, QA-VFX-05

### L02-0109 · V_CATCH palm
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - rotating from a reaching hand into a readable palm.md`
- **Gist:** A spell hand becomes readable as a surface (palm angle, separation from the body) before the energy fills its centre.
- **Verdict:** APPLIED
- **Applies to:** V_CATCH, V_PIN; S08 clash frame; FX-CATCH; C1, C2
- **How:** During 13.70–14.05 the left palm turns from a rising reach into a flat surface facing the opponent, seen three-quarter from S08's 14.05 key, never edge-on; the forearm stays clear of the helmet and the blade. FX-CATCH fills that surface only after it reads. The same check applies to V_PIN's upturned palm from S06's low lens.
- **Check:** QA-CAM-10, QA-VIS-02

## 01 Cutscenes\Cinematic Atlas\Cutscene performance exercises

### L02-0110 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - choreograph ensemble arrivals with a shared destination.md`
- **Gist:** Exercise comparing synchronized and staggered arrivals of three stand-ins toward one destination, with trail decay and settlement checks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Corps arrivals for Green Lantern; our defenders never arrive, and their staggered timing is carried by L02-0063 and L02-0142.
- **Check:** —

### L02-0111 · bolts, charge, walk
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - distinguish speed through spacing instead of camera noise.md`
- **Gist:** Show speed through position spacing on a readable route between known points, with equal-time diagnostic markers, rather than shake, cuts or longer trails.
- **Verdict:** APPLIED
- **Applies to:** the bolts, the charge, the leap, Vader's walk; C3, C4, C8
- **How:** Speed comes from spacing: bolts travel at a constant speed from the bolt table with a fixed visible streak length, the charge covers its two strides fast, and Vader's walk keeps an even 0.75 s step, so the contrast between their speeds and his is the point. Proposal for C8: add equal-τ dot plots of the bolts, the charge and the walk to the evidence pack.
- **Check:** QA-ANI-14, QA-FPS-01

### L02-0112 · held poses
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - make a held pose progress without idle ornament.md`
- **Gist:** A hold should progress through one deliberate adjustment toward its point of attention, not continuous ornament, random breathing or camera drift.
- **Verdict:** APPLIED
- **Applies to:** V_DARK_STAND (0.30–4.30), S03 head turn, K-01 hold; C2, C5
- **How:** Each hold has one deliberate change: in the dark stand, the ignition; in S03, the head turn at 5.60; in the K-01 hold, the palm's turn into the flick. The breathing is not random ornament: it runs on C5's fixed rhythm (in 1.2 s, out 1.6 s) and is the aura's content. Review each hold without effects and confirm the recognition and commitment moments can be named.
- **Check:** QA-VIS-01, QA-ANI-19

### L02-0113 · FX-STROKE decay
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - make the last bright frame leave a readable result.md`
- **Gist:** Split a climax effect into core, outer shape and residue and order their clearing so the result pose and location read through the decay.
- **Verdict:** APPLIED
- **Applies to:** K-05; S11, S12; FX-STROKE; C4
- **How:** FX-STROKE clears its core first (flare gone by about 19.45), then the spark spray falls out, then the low embers remain, so the opponent's collapse reads from 19.37 and Vader's V_STROKE_END from 19.40. Checkpoints logged per capture: opponent clear, Vader clear, S12 lens settled at 20.20; tested against the dark hall and against the door spill behind.
- **Check:** QA-VFX-02, QA-VIS-02

### L02-0114 · FX-PUSH handoff
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - preserve a hand silhouette while energy changes ownership.md`
- **Gist:** Exercise for showing when hand-owned energy becomes independent: a hand-following phase, a release at the evaluated origin, and a visible diagnostic marker.
- **Verdict:** APPLIED
- **Applies to:** V_PUSH; FX-PUSH; C4, C8
- **How:** FX-PUSH gets the two explicit phases: during the wind (11.55–11.80) a dark ripple follows the palm's transform; at 11.80 the wave starts at the palm's evaluated position and travels on its own. A diagnostic marker at the release point stays in the harness render. If the palm disappears under the ripple, the ripple's coverage is reduced, not the hand brightened.
- **Check:** QA-VFX-10, QA-VIS-02

### L02-0115 · rate map, retiming
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - preserve contact while compressing a cinematic beat.md`
- **Gist:** Shorten a beat by removing time from its least informative interval, keep the landmarks, and rebuild every derived cue from the new marks.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 (rate map), §8.3; C7 (conversion table); VaderData324 events
- **How:** The τ rate map is a monotonic piecewise mapping whose landmarks are locked (ignite 4.30, pin 10.55, push 11.80, catch 14.05, throw 14.65, stroke 19.30). If C2 or C3 move body data inside an F± window, every derived cue (FX rows, audio, strobes, shake) is regenerated from the event names in C7's table, never left at an old timestamp; each retime logs a before/after cue table.
- **Check:** QA-FPS-02, QA-CON-02, QA-AUD-04

### L02-0116 · the cape
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - separate cape follow-through from the performers decision.md`
- **Gist:** Key secondary appendages with one delay, one overshoot and a settle that strengthen the final silhouette; keep noise local and seeded.
- **Verdict:** APPLIED
- **Applies to:** Vader's cape; a caped opponent; V_GUARD_HIGH, V_FLICK, V_STROKE_END; C2, C3, C7
- **How:** If C7 finds the costume cape is a rigid accessory welded to the torso (the usual R6 case), no follow-through is possible and posing must keep it clear of the palm and blade. If it is jointed, it gets one delay, one overshoot and a settle after the turn to the charge (12.60), the flick (14.65) and the stroke (19.30), never crossing the palm or the blade. The haze carries trailing motion either way.
- **Check:** QA-ANI-16, QA-ANI-12, QA-VIS-03

### L02-0117 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - stage a dragon head turn before adding its luminous body.md`
- **Gist:** Exercise for the Green Lantern dragon: stage the head-neck turn and gaze toward a target with a human scale reference before adding glow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's dragon finale; no creature in this cut.
- **Check:** —

### L02-0118 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\INDEX.md`
- **Gist:** Index of eight proposed controlled performance exercises with comparisons, failure criteria and evidence to keep.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; each exercise has its own entry (L02-0110…0117).
- **Check:** —

## 02 R6 Animation\Cinematic Atlas\Dense motion bake lab

### L02-0119 · C8 thresholds
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\A bake tolerance must state what it accepts and what it does not.md`
- **Gist:** A tolerance must state what it accepts and rejects, keep raw values beside pass/fail, justify any loosening, and be proven by a negative control.
- **Verdict:** APPLIED
- **Applies to:** C8 (pass columns, controls); QA324V; 06 Build log
- **How:** Every QA324V probe reports its measured maximum and where it happened next to its threshold (K-07 plant drift against 0.05/frame and 0.10 total; K-05 penetration against 0.25; D1–D5 intercept against 0.15; dτ/dt against the rate map). A threshold changed after a run is logged with the measured value and the reason, and each probe has a negative control of known size (a 0.02 offset reads as about 0.02).
- **Check:** QA-ANI-05, QA-ANI-12, QA-FPS-02

### L02-0120 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Artifacts\README.md`
- **Gist:** Reproduction notes for the dense-bake Blender experiment: retained failures, the adjusted conversion bound, targeted verification and review scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Artifact README for an offline Blender experiment; its lessons are in L02-0119, L02-0121 and L02-0123…0127.
- **Check:** —

### L02-0121 · Phase C fix briefs
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Give an AI animation assistant a failure case before a quality adjective.md`
- **Gist:** Ask an AI animator to fix a named defect at a named frame, with preserved intent and evidence, forbidding camera, stretching or precision tricks.
- **Verdict:** APPLIED
- **Applies to:** C8 (defect log); 06 Build log; Phase C agents' fix requests
- **How:** Every Phase C fix request names the failing frame and probe (for example "frame 1158, τ 18.55: blade 0.31 inside the opponent's guard at scale 1.6, QA-ANI-12"), what must be preserved (19.30, VS, the S11 lens) and the evidence of the fix (the probe row plus a side-camera still). Forbidden: moving the lens, lengthening the blade, stretching R6 parts, loosening a tolerance or hiding it under the flash.
- **Check:** QA-ANI-12, QA-VIS-02

### L02-0122 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\INDEX.md`
- **Gist:** Index of seven dense-bake studies comparing four bake densities and two Euler-conversion methods, plus MaskedMimic source notes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; each study has its own entry (L02-0119, L02-0121, L02-0123…0127).
- **Check:** —

### L02-0123 · K-05, S03 blade clearance
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Judge bake error in both scene space and the shot camera.md`
- **Gist:** Report errors in scene units and projected through the actual shot camera; they answer different questions and their worst cases can differ.
- **Verdict:** APPLIED
- **Applies to:** K-05; S03, S05, S11; blade-vs-body clearance; C8
- **How:** QA-ANI-12 measures blade penetration and clearance in studs; C8 adds the projected gap in the shot camera on the same frame. They diverge most in close lenses: in S03 a blade tip passing 0.3 from the cape or helmet fills a large part of the frame, while a D1 miss of 0.1 in S04's long lens is invisible. Proposal for C8: report both numbers for K-05 (frame 1158) and for the blade-to-own-body minimum in S03 and S05.
- **Check:** QA-ANI-12, QA-CAM-05

### L02-0124 · scale ceiling
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\MaskedMimic - inspect constrained motion without confusing it with directed acting.md`
- **Gist:** Sampled demos of a constraint-driven physics controller; a reached target is input to acting, and a deliberately unreachable request is a useful test.
- **Verdict:** REFERENCE
- **Applies to:** K-05 at scales 2.3–2.65; C3, C8 (scale matrix)
- **How:** No generated motion is used. One check transfers: include deliberately unreachable cases. Targets above 2.0 are reported against K-05 rather than letting the solver stretch limbs, lengthen the blade or snap roots to fake contact.
- **Check:** QA-ANI-10, QA-ANI-01

### L02-0125 · slow window rotations
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\More animation keys can amplify a rotation discontinuity.md`
- **Gist:** Denser sampling can expose or amplify a rotation-representation flip between keys; fix representation continuity first, then densify; keep the failing time as a regression case.
- **Verdict:** APPLIED
- **Applies to:** B5 (12.85–13.90, rate 0.2); VaderChoreography324 pose interpolation; V_GUARD_HIGH, TG_LEAP_STRIKE; C7, C8
- **How:** The slow window is a dense-sampling case: at rate 0.2 each τ-frame is seen over five real frames, so a key pair interpolated the long way round shows as a slow visible twist of the guard or the cocked arm. The composer copy keeps 323's quaternion hemisphere check (flip q when dot < 0 before slerp) for authored poses and decoded clip keys; C8's τ-paced strip over 12.85–13.90 is the regression net, and the fast flick (14.65) and stroke get the same check.
- **Check:** QA-ANI-19, QA-ANI-16, QA-ANI-01

### L02-0126 · build order
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Plan an expressive reach after the contact math is stable.md`
- **Gist:** Once contact geometry is stable, give the action an intention (what is noticed, when the decision changes, what leads) before secondary motion.
- **Verdict:** APPLIED
- **Applies to:** brief §9.9 step 3; B5–B7; V_CATCH, V_WINDUP; C2, C3
- **How:** Order of work: K-01 and K-05 land at every scale with effects off first, then the acting pass. For the catch, helmet and chest square to the charge before the palm rises (13.70); for the stroke, hips and chest lead and the blade follows. The bake and interpolation checks are rerun after the acting pass, because new curves create new interpolation problems.
- **Check:** QA-ANI-09, QA-ANI-10, QA-ANI-16

### L02-0127 · regression list
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Random animation probes can miss a known brief failure.md`
- **Gist:** Random or regular probes can miss a narrow failure; combine broad sampling with event-driven probes and keep known failures as a permanent regression set.
- **Verdict:** APPLIED
- **Applies to:** C8 (sampling grids, regression list); QA324V
- **How:** Proposal for C8: a named regression list run every build: the ramp breakpoints (12.85, 13.00, 13.70, 13.90), both hold edges (14.05/14.10, 19.30/19.3667), the ignition (4.30), D1–D5, the pin, push and throw frames, the deactivation (22.80) and every cut frame, plus any time that ever failed. The random pass (QA-FPS-03) reports whether it visited the previous worst time.
- **Check:** QA-FPS-03, QA-ANI-01, QA-ANI-19

## 02 R6 Animation\Cinematic Atlas\Intent and performance lab

### L02-0128 · holds that must not read as freezes
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\A hesitation needs a visible change in commitment.md`
- **Gist:** A pause can read as doubt, waiting or missing animation; write rival readings and revise one cue so the change in commitment becomes spatially visible.
- **Verdict:** APPLIED
- **Applies to:** V_DARK_STAND; TG_GUARD, TG_CHARGE, TG_CAUGHT; C2, C3
- **How:** Three holds have rival readings to rule out. Vader in the dark (0.30–4.30): intended menace, rivals a stuck model (the breath layer answers it). The opponent at the door: intended fear, rival a frozen double (weight shifts and scanning); the commitment at 12.25 must show shoulders dropping forward before the stride. The K-01 hold: intended "stopped by his will", rival a freeze bug (the arched strain and tremor answer it). If review reads a freeze, change one cue and keep both versions.
- **Check:** QA-VIS-01, QA-ANI-17

### L02-0129 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Artifacts\README.md`
- **Gist:** Reproduction notes for the four saved intent-lab Blender scenes, with check counts and four preserved subframe join failures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Artifact README for an offline Blender experiment; its lessons are in L02-0128, L02-0130…0132 and L02-0134…0137.
- **Check:** —

### L02-0130 · K-03, K-04
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Contact validity does not prove an interaction performance.md`
- **Gist:** A surface witness proves a narrow contact relation; support, force cues and readable cause and consequence are separate acceptance questions.
- **Verdict:** APPLIED
- **Applies to:** K-03, K-04; TR_PINNED, TR_THROWN, TR_DOWN; C3
- **How:** The trooper contacts pass three separate questions: surfaces (T3's back within 0.1 of the ceiling with ≤ 0.05 penetration; T4/T5 ≤ 0.1 into the walls), support (T3's limbs hang under gravity while the back is held; T4/T5 crumple and slide down the wall to the deck), and force cue (ripple and dust at the ceiling, a dust burst at each wall hit). A pinned body that merely touches the ceiling with a standing pose fails the second question.
- **Check:** QA-ANI-12, QA-ANI-13, QA-VIS-02

### L02-0131 · three intentions
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Direct three intentions before polishing the same reach.md`
- **Gist:** Block the same event with three different intentions before polishing, keeping object, camera and start pose fixed, and label intentions as direction, not evidence.
- **Verdict:** APPLIED
- **Applies to:** S12 head rise (21.40); V_FINAL; C2
- **How:** Proposal for C2: block the final head rise three ways with S12's lens, timing and start pose fixed: rising to the lens (the viewer is next, the brief's choice), turning to the door (the objective beyond), staying on the beaten opponent (contempt). Keep the brief's version unless the blocking shows it reads as a pose for the camera rather than a threat.
- **Check:** QA-VIS-01

### L02-0132 · entry and exit contract
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Gate a cinematic handoff by evidence and control ownership.md`
- **Gist:** A cinematic needs entry and exit contracts (success, cancellation, interruption) for camera, motion and opponent state, with executed and planned checks labelled apart.
- **Verdict:** APPLIED
- **Applies to:** VaderDirector324; UltimateConfig101 (`Vader324` kill switch); UltimateClient101; C7, C8 (Play checklist, report)
- **How:** Entry: the server payload, participants only, `Vader324 ~= false`, readiness hold ≤ 1.00 s, stand-ins if assets are missing. Exit: success restores under black at 24.60; an interrupt restores at any t; a foreign lease leaves the camera alone; kill switch false plays v264 exactly as before. The report's TESTED line separates static, Edit and Play evidence; nothing Edit-only is reported as Play-verified.
- **Check:** QA-LIF-01, QA-LIF-03, QA-LIF-05, QA-LIF-07

### L02-0133 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\INDEX.md`
- **Gist:** Index of eight intent-and-performance studies built on executed Blender blocking with one controlled revision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0128, L02-0130…0132 and L02-0134…0137.
- **Check:** —

### L02-0134 · harness measures what renders
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Inspect the saved performance between its authored poses.md`
- **Gist:** Check what the saved animation actually evaluates to between authored poses, in a fresh process, rather than rereading the intended targets.
- **Verdict:** APPLIED
- **Applies to:** QA324V probes; VaderUltPreview324; the welded hilt and Beam blade; C8
- **How:** QA324V measures the doubles' real part CFrames after the composer applies the Motor6D poses, at off-grid times as well as grid times, never the spec's target values. Two things here can drift between samples: the hilt weld and the blade Beams' attachments (the blade line is evaluated from the hilt every frame and must coincide with it), and FX carriers following bodies (FX-HOLD on the opponent). Both get subframe checks inside the slow window.
- **Check:** QA-ANI-12, QA-FPS-03, QA-VFX-10

### L02-0135 · after each decision
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Preserve the body after a cinematic decision.md`
- **Gist:** After the climax the body keeps explaining the decision; endpoints follow the next story beat, and aftermath effects reinforce rather than contradict it.
- **Verdict:** APPLIED
- **Applies to:** V_PUSH, V_FLICK, V_STROKE_END, V_FINAL; TG_COLLAPSED; C2, C3
- **How:** No beat returns to a shared neutral idle: after the push the palm lowers to his side as he steps on; after the flick he turns back to his walk; after the stroke he holds V_STROKE_END, recovers by 19.80 with the tip low, and settles into V_FINAL facing the beaten body. The opponent's endpoint is TG_COLLAPSED with one weak breath, never a reset. The haze keeps drifting away from the bodies, never back toward them.
- **Check:** QA-VIS-01, QA-ANI-14

### L02-0136 · Phase C briefs, competing reads
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Prompt an AI animator with causes and competing reads.md`
- **Gist:** Brief an AI animator with the event, intention, stimulus, camera and the competing readings, and require three evidence classes in the handoff.
- **Verdict:** APPLIED
- **Applies to:** Phase C animation briefs (C2, C3 owners); 06 Build log; C8 report
- **How:** Each Phase C brief names the event and its rivals. The walk: intended "unhurried inevitability", rival "sluggish". The deflections: intended "economy", rivals "luck" and "the bolt passed through". K-01: intended "stopped by will", rivals "a freeze" and "they missed". The stroke: intended "the end", rival "another swing". Handoffs separate authoring checks, saved-artifact probe results and what a reviewer saw, and state their boundary (offline, Edit, Play).
- **Check:** QA-VIS-01, QA-VIS-02

### L02-0137 · helmet gaze
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Separate authored gaze from audience attention.md`
- **Gist:** An aimed head is not audience attention; judge gaze through the shot camera, give it a visible cause, and use head and torso.
- **Verdict:** APPLIED
- **Applies to:** headTurn (5.60), headRise (21.40); `look` constraints; S03, S12; C1, C2
- **How:** Vader's helmet has no visible eyes, so gaze is the helmet's facing plus chest orientation, judged in the delivery lens. The 5.60 turn must be large enough to read in S03's close lens and have its cause known (the defenders, established in S01); the 21.40 rise reads as looking at the lens only if the chin lifts and the chest squares with it.
- **Check:** QA-VIS-01, QA-CAM-05

## 01 Cutscenes\Cinematic Atlas\Performance cinematography studies

### L02-0138 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\INDEX.md`
- **Gist:** Index of six Sacrifice performance studies with source identity, sampled positions and the application boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0139…0144.
- **Check:** —

### L02-0139 · two-handed grip
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - making a helping grip readable before the body rises.md`
- **Gist:** Define a grip's geometry (hand, surface, elbow, distance) before the body moves; check closure, hold and separation from a side view.
- **Verdict:** APPLIED
- **Applies to:** V_WINDUP, V_STROKE_END; the left-hand `hand` constraint on the hilt (18.45–19.80); C2
- **How:** The two-handed grip is declared as geometry: the left hand closes on the hilt directly below the right, elbows outside the blade line, as the blade rises overhead. Side-camera checks at closure (18.45–18.55), during the hold through the stroke (19.18–19.37) and at separation (after 19.80), where the left hand leaves without passing through the hilt or the right forearm.
- **Check:** QA-ANI-12, QA-VIS-02

### L02-0140 · rhymes
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - repeating a hand gesture with a changed outcome.md`
- **Gist:** A gesture repeated later with one preserved feature and one changed feature lets the second image report what happened.
- **Verdict:** APPLIED
- **Applies to:** ignite ↔ deactivate; V_PIN ↔ V_CATCH ↔ V_FLICK; S01 ↔ S12; C1, C2
- **How:** Three rhymes: the ignition (4.30) returns as the retraction (22.80), same blade, now ending; the raised palm returns three times with changed outcomes (lifting T3, stopping the opponent, throwing them); S01's low view from the door looking −z returns in S12 from nearly the same spot, now with him standing where the defenders aimed. Proposal for C1: keep S12's lens on the same side and close to S01's height so the rhyme reads.
- **Check:** QA-VIS-01

### L02-0141 · masked performance
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - sharing performance between a masked face and a mechanical hand.md`
- **Gist:** When a face is masked, list the channels still available (head angle, chin, shoulders, a hand) and let one deliberate hand change carry the thought.
- **Verdict:** APPLIED
- **Applies to:** S03, S08; the helmet; V_IGNITE, V_CATCH; C1, C2
- **How:** Vader's channels are helmet angle, chin, shoulder line and the gloved left hand. S03 shares the frame between the hilt hand below and the mask above, tilting from blade to mask; S08 puts the raised palm in the foreground with the opponent beyond. The deliberate hand change carries the thought (the palm rising), and nothing ever covers the helmet's shape at the important moment. Proposal for C1: in S03, let the DOF focus travel from the hilt to the mask with the tilt.
- **Check:** QA-VIS-01, QA-CAM-10

### L02-0142 · staggered reactions
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - staggering attention between characters inside one composition.md`
- **Gist:** Characters sharing a frame should not react in synchrony; order their attention changes by priority and reveal what they look at.
- **Verdict:** APPLIED
- **Applies to:** T1–T5, the opponent; S01, S02, S04, S07; C3
- **How:** The defenders never move in lockstep: at the panel deaths and the breath (S01) their heads turn one after another toward the dark; at the ignition the opponent recoils (4.40) while the troopers hold aim; firing starts staggered from 6.45; T4 and T5 hit the walls 3 frames apart. Each reaction points at something the viewer has seen (the far end of the hall, the blade).
- **Check:** QA-ANI-18, QA-VIS-03

### L02-0143 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - turning a reaction into an act of physical support.md`
- **Gist:** A reaction becomes consequential when it turns into a specific supporting action (a hand behind a falling head), authored as one two-actor spatial problem.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A supporting catch between allies; this cut has no act of support, and its two-actor contact rules are carried by L02-0036 and L02-0062.
- **Check:** —

### L02-0144 · S12 space
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - using empty space and a closer view to make aftermath readable.md`
- **Gist:** A wide aftermath with purposeful empty space restores orientation; a closer view earns its place only by adding new information; resting bodies must not drift.
- **Verdict:** APPLIED
- **Applies to:** B7; S12; K-12; TG_COLLAPSED; FX-FINAL; C1, C3
- **How:** S12 is the wide with purposeful empty space: the dark hall behind him, the two bodies dominant, sparse haze motes rather than a cloud. No close-up follows (the mask was S03). The opponent's resting height is constant from 20.10 to 25.00 apart from the one breath. At phone scale the fallen body must separate from the deck, which needs a strobe or door-spill rim on it.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VIS-01

## 02 R6 Animation\Cinematic Atlas\Procedural motion lab

### L02-0145 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\A geometry-only correction opens dark gaps between energy strands.md`
- **Gist:** A controlled Blender correction offsets two satellite mesh ribbons to open dark gaps between three energy strands, holding timing and widths fixed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX. Mesh-ribbon construction is not used (owner rule 2026-10-17, brief §1.2-4); the negative-space idea for strands is carried by L02-0101.
- **Check:** —

### L02-0146 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\A rendered ribbon is evidence of construction rather than production readiness.md`
- **Gist:** An offline rendered ribbon proves only that a script built it; art direction, authoring, runtime representation and performance are separate decisions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. An offline Blender mesh-ribbon experiment; our effects are non-mesh emitters typed into VaderFX324, and the honesty rule is carried by L02-0132.
- **Check:** —

### L02-0147 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\An isolated Blender experiment that produces inspectable evidence.md`
- **Gist:** Records a headless Blender run that built and rendered three timing variants of a procedural ribbon, with a fresh-process reconstruction check.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. Offline Blender fixture for a mesh ribbon; no Blender interchange is planned for this cut.
- **Check:** —

### L02-0148 · bolt endings
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Clean endings can pass while contact storytelling remains incomplete.md`
- **Gist:** An effect can end cleanly and still lack an arrival; author contact separately from disappearance and check both the empty ending and the visible arrival.
- **Verdict:** APPLIED
- **Applies to:** FX-BOLT, FX-DEFLECT, FX-IMPACT-WALL; bolt table (`endτ`, end point); VaderFX324 teardown; C3, C4
- **How:** No bolt may simply fade mid-air: every row in the bolt table ends in an authored arrival, either a deflection (FX-DEFLECT at the blade) or an impact on a wall, the ceiling or C2 (FX-IMPACT-WALL scorch and sparks at the end point). Each row also has a clean-ending check: zero emission and no carriers after its stop time and after Destroy. Frame-rate agreement is checked at shared absolute times (30/60/144 Hz).
- **Check:** QA-VFX-10, QA-VFX-05, QA-VFX-03

### L02-0149 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\INDEX.md`
- **Gist:** Index of the procedural ribbon lab: three timing variants, one fresh-process repeat and a two-frame geometry correction, with artifacts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation for an offline Blender lab; its studies are L02-0145…0148, L02-0150 and L02-0151.
- **Check:** —

### L02-0150 · stable ids and seeds
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Stable ribbon identities survive insertion and fresh-process reconstruction.md`
- **Gist:** Key procedural variation to named identities plus a versioned seed, so adding one element does not reshape the others, and keep endpoints exact.
- **Verdict:** APPLIED
- **Applies to:** bolt table ids; lamps E1–E8; panel banks; T1–T5; blade flicker; VaderData324; C3, C4
- **How:** Every procedural variation is keyed to a named id and a fixed spec seed, never list order: each bolt (b01…), each lamp's strobe irregularity (E1–E8), each panel bank's death flicker, the blade's ±12 % 7–11 Hz flicker. C4 can then add a bolt or a lamp failure without changing the others. Bolt endpoints equal their muzzle and end points exactly; two runs give identical frames.
- **Check:** QA-LIF-04, QA-FPS-03

### L02-0151 · spatial speed
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Timing variants reveal the difference between parameter speed and spatial speed.md`
- **Gist:** Even progression along a path parameter is not constant spatial speed on a curve; measure distance per second and choose the speed law deliberately.
- **Verdict:** APPLIED
- **Applies to:** S08 orbit; CAM-PRESSURE push-ins; T3's lift arc; the leap; C1, C3
- **How:** Speeds are judged in studs or degrees per real second, not eased parameter: S08's orbit is measured as azimuth rate about the pair (≥ 10°/s in 12.85–13.90) and lens speed in studs/frame; the CAM-PRESSURE push-ins are specified in studs/s; T3's eased lift to the ceiling is checked as distance per frame so it does not spike near the top.
- **Check:** QA-CAM-03, QA-CAM-12, QA-ANI-14

## 01 Cutscenes\Cinematic Atlas\Showcase staging studies

### L02-0152 · threat in the close frame
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - placing a weapon and a face in the same dramatic question.md`
- **Gist:** A face close-up stays connected to the action when a piece of the threat shares the frame and the eyeline points at something authored.
- **Verdict:** APPLIED
- **Applies to:** S03, S08, S10a; C1
- **How:** Every close view of a face carries part of the threat: S03 frames the mask with the blade below it; the S08 clash frame holds the opponent's face with the red blade diagonal and the palm in front; S10a frames the rising opponent's shoulder with Vader approaching beyond. The eyelines point at authored targets (the defenders; Vader).
- **Check:** QA-CAM-10, QA-VIS-01

### L02-0153 · first clear image after a peak
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - restoring the duel after the spectacle occupies the screen.md`
- **Gist:** Design the first clear image after a spectacle: where both actors ended, who holds attention, and one consequence that points back at the action.
- **Verdict:** APPLIED
- **Applies to:** S09 (after K-01), S12 (after K-05); C1, C8
- **How:** After the catch, S09's first frames (14.10) show both bodies, the opponent suspended, the palm still raised, the dust settling below them. After the stroke, S12's first frames (20.20) show him standing, the opponent down, embers dying. Interrupts just after each peak (14.07 and 19.31, both in the brief) restore cleanly.
- **Check:** QA-VIS-01, QA-LIF-03

### L02-0154 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - separating several energy creatures inside one contested frame.md`
- **Gist:** Several bright forms in one frame need distinct roles, readable continuity and a deliberate occlusion allocation, checked in greyscale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. For this cut the problem is several red lights in one frame (blade, strobes, bolts), and its role and greyscale checks are carried by L02-0005 and L02-0058.
- **Check:** —

### L02-0155 · corridor anchors
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - using architecture to survive an enormous change of effect scale.md`
- **Gist:** Pick three recurring architectural anchors (floor, far side, vertical scale) that survive every change of camera size.
- **Verdict:** APPLIED
- **Applies to:** S01–S12; the hall (deck, door, ribs, lamps E1–E8, bulkhead); C1 (backdrop audit)
- **How:** Anchors: floor = the deck plates along the corridor axis; far side = the door and its cold spill at +z (or the black dark end at −z); vertical = ribs every 4 studs and the red lamps. S04, S07, S08 and S12 each keep at least two of the three. Overhead test after the edit: a reviewer places V0, VA, KC, TL, VS, the crates and the troopers on a plan.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0156 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\INDEX.md`
- **Gist:** Index of eight showcase staging studies from the Spider-Man 2 reveal and the Dragons short, with sources, hashes and timestamps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and source accounting; the studies are L02-0152…0155 and L02-0157…0160.
- **Check:** —

### L02-0157 · FX-STROKE phases
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - giving a blue electrical burst a readable aftermath.md`
- **Gist:** An energy burst reads as localized charge, a bounded peak and a clear aftermath; the brightest strands stay off the torso.
- **Verdict:** APPLIED
- **Applies to:** K-05; FX-STROKE, FX-IGNITE; S11, S12; C4
- **How:** FX-STROKE takes the three phases without an obscuring peak: the blade's brightening during the wind-up (localized), the contact flare and spark spray at 19.30 (bounded, sparks running along the blade direction and off both torsos), then a clear hall by 20.20. The note's advice to build electricity as 3D mesh forms is superseded by the owner's non-mesh rule (2026-10-17).
- **Check:** QA-VFX-01, QA-VFX-06, QA-VIS-02

### L02-0158 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - making a swing route legible against bridges and water.md`
- **Gist:** A swing route reads when line, anchor and body are authored together against broad, stable depth references such as water and bridge spans.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Web-swing route staging; the corridor's depth anchors are carried by L02-0155.
- **Check:** —

### L02-0159 · narrow-corridor geography
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - preserving combat geography inside a narrow yard.md`
- **Gist:** In tight spaces keep a quiet surface behind the attacking limb, use contrasting planes for orientation, and shift the camera toward open space.
- **Verdict:** APPLIED
- **Applies to:** S05, S06, S07, S09, S11; the camera-safe volume (x ±7.4); C1
- **How:** The corridor is our narrow yard: behind each attacking limb a quiet surface (a dark wall panel behind the blade, the black dark end behind the palm, the door spill only behind silhouettes); contrasting planes orient the viewer (lit door end versus dark end); lateral lenses sit on the −x half inside x ≥ −7.4 and lean toward the corridor's length, not into a wall. If a limb merges with a rib or wall, change pose or lens before widening the FOV.
- **Check:** QA-CAM-04, QA-CAM-05, QA-VIS-01

### L02-0160 · S06 overhead body
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - staging a rescue beneath a looming overhead mass.md`
- **Gist:** A figure under an overhead mass reads when the gap, the support and the bodies stay separate at the decisive moment.
- **Verdict:** REFERENCE
- **Applies to:** S06; T3 pinned; Vader walking beneath (10.95); C1
- **How:** Reversed roles: here the overhead body is the victim, but the same composition rule informs S06: the gap between Vader's helmet and pinned T3 stays visible as he walks beneath, and T3's silhouette stays against the ceiling's remaining light.
- **Check:** QA-CAM-05

## 02 R6 Animation\Cinematic Atlas\Support and contact lab

### L02-0161 · plants
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\A planted foot is a spatial condition before it is a performance.md`
- **Gist:** A plant is first a spatial fact (surface, space, interval) measured on the real sole, then a performance; locked feet can create new defects.
- **Verdict:** APPLIED
- **Applies to:** K-07…K-12; `plant` constraints; C2, C3, C8
- **How:** Each plant row names the sole surface, the space (H, deck y 0) and the τ interval. Vader's step plants (≥ 3 frames each) hold through the deflections, which are arm layers over the walk, so the body moves over its support and the feet are not locked through a pose that over-bends the knees. QA-ANI-07 measures the real sole height, so a centred witness cannot hide a hovering foot.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-08

### L02-0162 · controls
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\A useful animation control must fail for the intended reason.md`
- **Gist:** A deliberate control must fail with a predicted, measurable symptom for the reason under test; accidental failures are recorded separately.
- **Verdict:** APPLIED
- **Applies to:** C8 (known-good and known-bad controls); QA324V
- **How:** Each known-bad control states its expected symptom and size: a step plant carried with the root fails QA-ANI-05 by the root's travel; a blade pushed through the guard fails QA-ANI-12 by the overshoot; a bolt offset from the blade fails the intercept probe by its offset; a τ-clocked S08 fails QA-CAM-12 because the orbit slows with the bodies; a red spark on a body fails QA-VFX-07. A control failing for another reason invalidates the probe until explained.
- **Check:** QA-ANI-05, QA-ANI-12, QA-CAM-12, QA-VFX-07

### L02-0163 · plants and the rate map
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\AI contact labels need a separate acceptance boundary.md`
- **Gist:** Machine-predicted contact labels need their own acceptance step, separate from geometric cleanup and performance review, and must be re-derived after retiming.
- **Verdict:** REFERENCE
- **Applies to:** K-07…K-12 intervals; C3, C8
- **How:** Our intervals are authored, but the retiming warning applies: no plant falls inside the slow window (Vader's steps stop at 10.95 and resume at 15.30; the charge plants end at take-off 12.75), so per-real-frame tolerances hold. If any plant moves into 12.85–13.90, its tolerance is re-derived per τ-frame.
- **Check:** QA-ANI-05, QA-ANI-19

### L02-0164 · surface witnesses
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Contact witnesses belong on surfaces rather than object centers.md`
- **Gist:** Put contact witnesses on the touching surfaces, in the receiver's local frame, and make flash, debris and camera emphasis refer to that same point.
- **Verdict:** APPLIED
- **Applies to:** K-02, K-03, K-04, K-05, D1–D5; FX-DEFLECT, FX-STROKE, FX-IMPACT-WALL; C3, C8
- **How:** Witnesses are surfaces: the blade as a capsule of its visual core width along hilt + 0.6 … tip (D1–D5, K-05); the opponent's guard and Torso front face in their local frame ((0, 0.4, −0.5)·s, rebuilt each frame); T3's back face against the ceiling underside y 14; T4/T5's shoulders against the wall faces x ±8; C2's top edge for K-02. FX origins reuse these points, so effect and contact cannot disagree.
- **Check:** QA-ANI-10, QA-ANI-12, QA-VFX-10

### L02-0165 · fixed reach, fixed blade
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Fixed-length reach makes impossible targets visible.md`
- **Gist:** With fixed limb lengths an impossible target stays visibly unreached; respond with staging and report the requested point, achieved point, error and freedoms used.
- **Verdict:** CONSTRAINT
- **Applies to:** K-05, VS; the blade length; target scales 0.8–2.65; C2, C3, C7
- **How:** R6 limbs never stretch and the blade length never changes per target. When a scale makes K-05 hard to reach, the fix is staging: C2/C3 move VS or the opponent's rest point, and the record states which freedom moved and by how much. Each scale row reports the requested witness, the achieved blade point and the gap; scales above 2.0 may stay reported failures rather than be hidden by the flash.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-01

### L02-0166 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\INDEX.md`
- **Gist:** Index of six support-and-contact studies from a fixed-length IK experiment with planted and following foot variants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0161…0165 and L02-0167.
- **Check:** —

### L02-0167 · subframe agreement
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Integer-frame agreement can hide a subframe bake mismatch.md`
- **Gist:** Two representations that agree on every integer frame can diverge between them; declare the evaluation domain and probe fractional times.
- **Verdict:** APPLIED
- **Applies to:** B5 (12.85–13.90), the K-01 hold; VaderChoreography324 (bodies), VaderFX324 (blade, FX-HOLD carriers); C7, C8
- **How:** In the slow window every rendered frame is a fractional τ, so the composer's bodies and the effects that follow them must agree between τ keys, not only on the grid. Proposal for C8: in QA-FPS-01's irregular pattern, check that the blade's Beam endpoints stay within 0.05 of the hilt axis and FX-HOLD's carriers within 0.05 of the opponent's torso during 12.85–14.65.
- **Check:** QA-FPS-01, QA-FPS-03, QA-ANI-19

## Verdict counts

| Verdict | Count | Reason codes |
|---|---|---|
| APPLIED | 110 | — |
| CONSTRAINT | 2 | L02-0027 (Force effects never control real players or bystanders; outcomes authored), L02-0165 (fixed limb and blade length) |
| REFERENCE | 16 | — |
| SUPERSEDED | 0 | — |
| NOT-APPLICABLE | 39 | NA-RECORD 20, NA-OTHER-HERO 15, NA-BLENDER 2, NA-MESH-VFX 1, NA-DUPLICATE 1 |
| **Total** | **167** | entries L02-0001…L02-0167; paths identical to `batch_02.txt` in order (checked by diff) |

No note is superseded as a whole. Superseded parts are recorded inside entries: L02-0024 and L02-0034 (near-white or white full frames, against the never-white rule), L02-0157 (electricity built as 3D mesh forms, against the 2026-10-17 non-mesh rule); L02-0145 is NA-MESH-VFX for the same reason. Compared with Battle Beast 324's B02, several notes changed verdict for this cut: the Force, telekinesis, palm, corridor, overhead-body, masked-face and interposition notes (L02-0040, L02-0041, L02-0098, L02-0105, L02-0109, L02-0114, L02-0130, L02-0159, L02-0160) moved from NOT-APPLICABLE or REFERENCE to APPLIED or REFERENCE.

**Media actually viewed for this ledger:** `Action cinematography studies/Frames/00326.000s.jpg`, `00329.125s.jpg`, `00330.875s.jpg`, `00331.875s.jpg`, `00348.750s.jpg`, `00349.250s.jpg`, `00351.000s.jpg`, `00356.500s.jpg`, `00357.750s.jpg` (the Disorder duel, gesture-to-ceiling and ending samples; L02-0001…0006) and `Cutscene contact and continuity studies/Frames/dragon-close-threat/00338.500s.jpg`, `00339.250s.jpg` (L02-0046). Observations that bear on this cut: the Disorder contact sparks are warm yellow-orange and localized (supports QA-VFX-07's orange-yellow spark rule); the 349.250 frame is a low over-the-shoulder up-angle at the ceiling with the raised hand at the frame edge, the composition the brief gives S06; the cape at 329.125 suppresses the opponent's torso while blade tips remain readable. Every other entry relies on its note's written observations.

## Most consequential entries (for reconciliation)

- **L02-0002, L02-0098, L02-0106:** the Force grammar: gesture → environment with scale reference → first movement → affected body → dust; intent at the palm and effect at the target with no beam; each Force effect fires on the arm's strongest silhouette change, receivers ≥ 2 frames later.
- **L02-0046, L02-0062, L02-0109:** K-01 as a readable threat stop: a visible safe distance, no velocity change before the stop or the flick, a palm that reads as a surface from the 14.05 orbit key, then S09's wide result.
- **L02-0005, L02-0058, L02-0015:** three reds and a dark hall: ownership by attachment and shape, per-beat value windows, and a backdrop entry for every landmark because geometric visibility is not readability in the dark.
- **L02-0027, L02-0165 (CONSTRAINT):** Force effects act only on doubles and extras inside the accepted payload, with authored outcomes; limbs and the blade never stretch to meet a target.
- **L02-0006, L02-0022, L02-0116:** Vader's cape (and caped targets) as an occluder in the S08 orbit and around the palm; rigid-accessory reality decides whether it can have follow-through.
- **L02-0101:** FX-PUSH and FX-CATCH rings risk going edge-on in S07's lateral lens and S08's orbit.

## Proposals made in this ledger

- L02-0006 — Proposal for C8: a cape-occlusion strip over frames 756–843 with a caped target.
- L02-0011 — Proposal for C8: an evaluated-CFrame hash on every still's slate.
- L02-0035 — Proposal for C8: a probe counting visible saber parts on Vader's double (one hilt, no costume blade).
- L02-0053 — Proposal for C4: the colour strip checked at thumbnail size and in greyscale.
- L02-0057 — Proposal for C8: a three-casts-in-a-row viewing in the owner's Play checklist.
- L02-0058 — Proposal for C4: six per-beat value-window masks in the readability audit (greyscale, 4:3, one layer hidden at a time).
- L02-0072 — Proposal for C8: an unlabelled silhouette strip (S02, S08, S11, S12) in the QA-VIS pass.
- L02-0101 — Proposal for C4: FX-PUSH as volume-like distortion puffs (or lens-oriented ring sprites), checked from S07 and FX-CATCH from S08's 14.05 key.
- L02-0111 — Proposal for C8: equal-τ dot plots of the bolts, the charge and the walk in the evidence pack.
- L02-0123 — Proposal for C8: report world and projected numbers for K-05 and for the blade-to-own-body minimum in S03 and S05.
- L02-0127 — Proposal for C8: a named regression list run every build (ramp breakpoints, hold edges, ignition, D1–D5, pin/push/throw, 22.80, cut frames, past failures).
- L02-0131 — Proposal for C2: block the 21.40 head rise three ways (lens, door, opponent) before polishing.
- L02-0140 — Proposal for C1: keep S12's lens on S01's side and near its height so the bookend reads.
- L02-0141 — Proposal for C1: in S03, rack the DOF focus from the hilt to the mask with the tilt.
- L02-0167 — Proposal for C8: in QA-FPS-01's irregular pattern, blade Beam endpoints within 0.05 of the hilt axis and FX-HOLD carriers within 0.05 of the opponent's torso during 12.85–14.65.

## Open questions for the lead

1. **Duration against the owner's "~40 s" line (L02-0091).** Owner 2026-10-16 queued "Ant-Man → … → Darth Vader (~40 s each unless told otherwise)"; the brief locks 25.00 s under the 2026-10-19 rule "do not replace careful direction with longer duration". The research note says a requested duration is a constraint and that a short premise should bring a missing chapter rather than padding. *Default:* keep the locked 25.00 s and state the choice and its reason in the owner report.
2. **A red-bladed or caped opponent (L02-0005, L02-0006).** The target's costume is kept (brief §3.3), and the 310 filter hides only the caster's weapon, so a target with its own red saber puts two red blades in the clash frame; a large cape can cover the palm in the S08 orbit. *Default:* no recolouring or hiding of the target's costume; ownership by screen side and attachment; C8 adds a red-saber target and a caped target to the scale/costume matrix and reports the S08 occlusion.
3. **Is Vader's costume cape rigid (L02-0116)?** If it is a rigid accessory, no follow-through is possible and posing must clear the palm and blade. *Default:* C7 reports what the double's cape is in G1; C2's poses assume rigid until then.
4. **FX-PUSH and FX-CATCH readability from their lenses (L02-0101).** Rings travelling along +z are edge-on from S07's lateral −x lens. *Default:* adopt the proposal if C4's construction is ring-based; otherwise confirm with a still from each lens.
5. **The clash frame may out-rank the ending (L02-0072).** The brief makes 14.05 the iconic image; the stroke and the darkness must still read as the culmination. *Default:* keep the brief; run the silhouette strip, and if reviewers do not read S11/S12 as the end, strengthen the hush and the wind-up hold within their F± windows rather than weakening S08.
6. **Determinism of the "irregular" strobe and blade flicker (L02-0057, L02-0150).** *Default:* both are seeded from named ids and a fixed spec seed, so repeated casts are identical and QA-LIF-04 can compare counts frame for frame.
