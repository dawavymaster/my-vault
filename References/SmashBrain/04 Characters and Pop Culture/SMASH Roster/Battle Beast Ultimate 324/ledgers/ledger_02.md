---
title: "Battle Beast Ultimate 324 — Ledger 02 (Atlas cinematography, motion, contact, performance)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 02 — Cinematic VFX Atlas: cinematography, motion, contact, performance (batch B02)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_02.txt) · precedent [323 ledger 02](../../Spider-Man%20Ultimate%20323/ledgers/ledger_02.md)

One entry per path in `ledger_batches/batch_02.txt` (167 paths), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. Shot, beat, contact, effect, module and QA ids are the master brief's (§5–§10) and the chapters' (C1 lens keys, C4 effect rows, C8 probes). Times are real t unless marked τ. "Proposal for Cn" marks a change the brief and chapters have not made; reconciliation decides (brief §11). Gists are written fresh; the 323 ledger was consulted only to confirm gists. No entry claims viewing media unless its How line says "viewed frames"; otherwise it relies on the note's own written observations. Verdict counts and open questions for the lead are at the end.

**Counts:** 167 entries · APPLIED 102 · REFERENCE 18 · CONSTRAINT 0 · SUPERSEDED 0 · NOT-APPLICABLE 47 (NA-RECORD 20, NA-OTHER-HERO 19, NA-DUPLICATE 4, NA-BLENDER 2, NA-MESH-VFX 2).

## 01 Cutscenes\Cinematic Atlas\Action cinematography studies

### L02-0001 · B1, K-01, S01, S03, S07, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - choreographing a carried objective across combat and defense.md`
- **Gist:** A carried object is its own continuity track; author every ownership change (carried, released, grounded, left) with a visible cause and a fixed place.
- **Verdict:** APPLIED
- **Applies to:** B1, K-01, S01, S03, S07, S08a, S09; the mace; C2 §6, C4 §5.7, C7 §2.9; BeastChoreography324, BeastDirector324
- **How:** The mace is this cut's objective. Its ledger: welded to the fist (0.30–1.43) → driven into the sand as the third contact (1.43, K-01) → grip held by the hand constraint → fist opens at 1.80 and the mace is anchored at its release CFrame → standing prop in S03, S07, S08a and S09. Review frames 84–111 in a prop-only grey pass to catch the fist passing through the handle at release.
- **Check:** QA-ANI-05 (mace head row), QA-LIF-02, QA-VIS-02

### L02-0002 · B3, B5, B6, S03, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - connecting a hand gesture to an environmental threat.md`
- **Gist:** A small action causing a big environmental event reads as a chain: cause, environment with a scale reference, first clear movement, affected person, then dust.
- **Verdict:** APPLIED
- **Applies to:** B3, B5, B6; S03, S06; FX-LAUNCH, FX-BOOM, FX-PILLAR, FX-CRASH; C1, C4
- **How:** Two chains. The crouch-load and launch (6.20) tear rocks out of the sand beside his feet in S03. The K-06 blow (9.30) → dome over known ground in S06 → the PillarCrack splits → the foe lands at X (10.20) → crater. S06's high lens keeps the columns and the gate as scale references. In the effects-off pass the rock heave, column split and the foe's streak must tell the chain before any dust.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0003 · B8, B9, S08b, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - ending an action passage with a readable change of power.md`
- **Gist:** End on a visibly changed relationship of bodies and space, built as paired wide and close frames, then hand control back promptly.
- **Verdict:** APPLIED
- **Applies to:** B8, B9; S08a, S08b, S09; C1 §4.5, C8 §7.2
- **How:** The answered question is "who won": a standing winner on the rim, the rival low in the crater. The wide (S09, 14.60–18.00) and the close (S08b roar) are fixed before the middle is polished; each still must read alone and after its approach. Small life (breathing, mane, the foe's stir at 15.50) keeps the hold active. Exit is the 17.50 cover with restore under black; crater, rocks and mace are removed, never left as collision.
- **Check:** QA-VIS-01, QA-LIF-02, QA-VFX-05

### L02-0004 · K-05, K-06, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - making an aerial exchange resolve into readable contact beats.md`
- **Gist:** Stage each aerial contact as approach, guard, contact and a distinct continuation; vary consequences in pose and position instead of repeating identical flashes.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; S05; B5; FX-CLASH, FX-BOOM; C2 §4.5, C3 §2.5–2.7, C4 §4.8–4.9
- **How:** K-05 (9.00) redirects: the foe's arm is driven back and wide and the guard opens. K-06 (9.30) resolves: the foe is launched down along −z at about 50°. The two stacks escalate (FX-CLASH smaller than FX-BOOM) and the haymaker keeps rotating past contact. S05 holds to 9.55 so the foe's new position reads before the cut. Effects-off reviewers must say how the second hit differs from the first.
- **Check:** QA-ANI-10, QA-ANI-18, QA-VFX-02, QA-VIS-02

### L02-0005 · S02–S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - separating weapon ownership from weapon color.md`
- **Gist:** When bright shapes outnumber actors, ownership must come from hands, attachment and staging, not colour; test with flat silhouettes and colourless passes.
- **Verdict:** APPLIED
- **Applies to:** S02–S05; K-05, K-06; FX-CLASH, FX-DIVE; C1 §2, C4 §3.3
- **How:** The target can be any hero, even a Battle Beast bot, so the two bodies are told apart by screen side (him lower left, the foe upper right), the warm key on him and the sun rim on the foe, never by costume colour. Each burst must sit on its owner's contact (FX-CLASH at the fist midpoint, FX-DIVE on the foe). Review grey-silhouette stills at frames 495, 540 and 558 and name each fist's owner.
- **Check:** QA-CAM-06, QA-VFX-08, QA-VIS-02

### L02-0006 · S04, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\Disorder - using a rotating view without losing the duel behind a cape.md`
- **Gist:** A cape or large limb crossing the view is an occluder that needs an exit plan; keep one cue visible and reveal on new information.
- **Verdict:** APPLIED
- **Applies to:** S04 (40.7° arc), S05; TG_DIVE; the mane; C1 §4.3, C8 §7.3
- **How:** In the S04 orbit a caped foe (Thragg, Superman) or the mane can hide a lead fist. Decide which cue stays visible (both lead fists) and check the arc twice: a static lens at the 6.60 key, then the authored arc with identical bodies; a loss that appears only in the moving version is an arc problem. C8's caped-target worst case over frames 420–504 covers it.
- **Check:** QA-CAM-05, QA-CAM-10, QA-VIS-03

### L02-0007 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Action cinematography studies\INDEX.md`
- **Gist:** Index of six Disorder duel studies with the sampling record (126 unique stills, 17 contact sheets, saved 4K source).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting only; its six studies are ledgered individually (L02-0001…0006).
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Camera and motion lab

### L02-0008 · K-05, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\A contact coordinate does not certify a convincing performance.md`
- **Gist:** A hand reaching its witness at the right frame proves one spatial fact; weight, support, acceleration and intent need separate checks.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; BB_RISE_PUNCH, BB_HAYMAKER; C2 §4.5, C3 §4, C8 §5.6
- **How:** Passing QA-ANI-10 (fists within 0.2) is not the performance. The haymaker must also show at least 0.15 s τ of draw-back, chest and pelvis turning before the wrist, and the foe's reaction starting at or after τ 7.3375. The K-06 witness lives in the foe's local Torso space ((0, 0.4, −0.5)·s), rebuilt every frame. Report contact, penetration and support separately; never let the warm flash hide a failed one.
- **Check:** QA-ANI-09, QA-ANI-10, QA-ANI-12, QA-ANI-18

### L02-0009 · K-03
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\ARDY motion demos and a Roblox retargeting acceptance plan.md`
- **Gist:** Sampled demos of an AI motion generator plus an acceptance plan: keep raw output, map skeletons explicitly, judge contact and path separately.
- **Verdict:** REFERENCE
- **Applies to:** C8 §3.3 (plants); K-03
- **How:** No generated motion is used; bodies come from key poses and the LocoPack322/MovePack323 clips. One rule carries into C8: foot drift is measured only inside declared support intervals (each K-03 sprint plant of at least 3 frames), and swing feet are exempt. QA-ANI-05 is already written that way.
- **Check:** QA-ANI-05

### L02-0010 · C8
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\An AI blocking brief needs an executable evidence contract.md`
- **Gist:** An AI animation brief needs a narrow claim, reopenable deliverables, a negative control with a predicted difference, and failed hypotheses kept on record.
- **Verdict:** APPLIED
- **Applies to:** C8 §6 (controls), §9 (evidence pack); 06 Build log; BeastUltPreview324, QA324
- **How:** Each harness probe states its narrow claim and carries a known-bad control that must fail (a world-space plant for QA-ANI-05, a fist 0.5 off for QA-ANI-10, a τ-clocked S04 for QA-CAM-11). Numeric and visual verdicts stay separate in the report. A rejected diagnosis stays in the build log and is never rewritten as "fixed".
- **Check:** QA-ANI-05, QA-ANI-10, QA-CAM-11

### L02-0011 · QA-VIS
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Camera markers can invalidate a render comparison.md`
- **Gist:** A filename or script can claim one camera while the renderer used another; record the evaluated camera and check one predicted difference first.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.1 (slates, diagnostic side camera), §7.3; BeastUltPreview324
- **How:** Every still is captured after the harness evaluates `C.Camera(τ, t)`, and its slate records the evaluated `Camera.CFrame` and FOV, not only the shot name. Before judging the side-camera contact stills, check the predicted difference: from the +x side camera Battle Beast is screen left at K-05. Proposal for C8: add an evaluated-CFrame hash to the slate.
- **Check:** QA-VIS-02, QA-CAM-01

### L02-0012 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\INDEX.md`
- **Gist:** Index of six primitive camera and contact studies plus one ARDY source study, with the artifact package links.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; each study has its own entry (L02-0008…0015).
- **Check:** —

### L02-0013 · S01–S09 (cuts)
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Screen-order checks need a shot-intent review.md`
- **Gist:** A left-right order sign is a narrow diagnostic; judge each cut against one written sentence of shot intent and the paired outgoing and incoming frames.
- **Verdict:** APPLIED
- **Applies to:** S01–S09; C1 §2.1–2.4 (law, neutral shots, cut audit); QA-CAM-06
- **How:** QA-CAM-06's sign test (lens x_A ≥ −0.5 from 2.60 to 9.55; Battle Beast's screen velocity ≥ 0, the foe's ≤ 0) is necessary, not sufficient. Each shot's C1 "Information" line is its intent sentence, and every cut (2.60, 4.40, 6.60, 8.75, 9.55, 10.55, 11.75, 13.05, 14.60) gets a paired-frame sheet marking both torsos, the lead fist and the landmark that carries geography. S01, S08a and S08b are declared neutral and judged by intent, not sign.
- **Check:** QA-CAM-06, QA-CAM-01, QA-VIS-01

### L02-0014 · S07, S09, return
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Three shots need a usable ending.md`
- **Gist:** An ending must resolve the shot's question, not reset; define visual and ownership end conditions separately, with a support story for the recovery.
- **Verdict:** APPLIED
- **Applies to:** B7, B9; S07, S09; K-08; BeastDirector324 (restore, lease); C1 §4.5, C7 §5.6
- **How:** Visual end: S09 leaves the winner on the rim and the foe in the crater, effects thinned, the lens still moving under black (17.80–18.00). Ownership end: release `CameraLease324`, destroy only what we created, restore the camera from the current subject. Support story: the K-08 landing absorbs through tucked thighs and a planted palm (sink 2–4 frames, then rise 11.20), not a long eased tail with sliding feet.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05, QA-ANI-05

### L02-0015 · S04, S05, S08a
- **Path:** `01 Cutscenes\Cinematic Atlas\Camera and motion lab\Visible centers can hide partially occluded bodies.md`
- **Gist:** One unblocked centre ray proves little; check bounds, intent-chosen landmark rays and the actual render, and report near-zero margins honestly.
- **Verdict:** APPLIED
- **Applies to:** S04, S05, S08a; QA-CAM-05 witness list; C1 §3.11, C8 §5
- **How:** QA-CAM-05 rays go to intent landmarks (both lead fists, the foe's chest, the soles, the mace head), not torso centres. Known tight spots get named rows: S04's lens 3.18 from the E-toppled capital (rays to both fists at frames 486–504), S08a's NW column within 0.01 of his edge at 12.2, S05's flash (transparency ≥ 0.75) over the K-05 fists. A near-zero margin is reported as a margin, not as clipping.
- **Check:** QA-CAM-05, QA-CAM-10, QA-VIS-02

## 01 Cutscenes\Cinematic Atlas\Character motion evidence

### L02-0016 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\INDEX.md`
- **Gist:** Index of the Omni-Man frame studies and the open Larfleeze gap, with the sampling scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the M2 frames it points to are used through L02-0018 and L02-0019.
- **Check:** —

### L02-0017 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Larfleeze reference gap and version-safe next study.md`
- **Gist:** Larfleeze motion footage could not be verified; the note records the gap, keeps adaptations separate and proposes a paper pose test.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Another candidate's evidence gap; no staging, flight or clash idea transfers to this cut.
- **Check:** —

### L02-0018 · S02, S03, S05, FX-CLASH
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Omni-Man animated performance from inspected frames.md`
- **Gist:** Sampled Invincible vs Omni-Man frames: the attacker spends more silhouette than the composed receiver, separation changes carry the flight, rings punctuate after the pose.
- **Verdict:** APPLIED
- **Applies to:** M2; S02, S03, S04, S05; TG_APEX, TG_DIVE; FX-CLASH, FX-BOOM; C3 §2.2, C4 §4.8, C6 §3
- **How:** Viewed frames `R7N_dKZyetI-flight-1.jpg` and `-flight-2.jpg` (270.00–278.50): a distant figure grows (271.00) into a two-body meeting against warm cloud (272.00), a thin pale ring behind the punch (274.00), a dark-rimmed ring in cloud (276.00). So: the foe grows from small to large across S03; FX-CLASH is a thin ring with a darker rim after the pose reads; the cape trails as authored direction in TG_DIVE. The frames show blood; we take none.
- **Check:** QA-VFX-07, QA-VIS-02, QA-CAM-05

### L02-0019 · S02, S03, S06, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Character motion evidence\Omni-Man cinematic production brief from animation.md`
- **Gist:** Brief for a controlled-interception cinematic: recognition before acceleration, one shared wide carrying the scale change, body first then world consequence, a usable ending.
- **Verdict:** APPLIED
- **Applies to:** B2, B3, B6, B9; S02, S03, S06, S09; FX-DIVE, FX-BOOM, FX-SETTLE; C3 §2.3, C4 §1.6
- **How:** S02: the foe's head turns toward Battle Beast (2.60–3.00) before the tip-over, so the dive is chosen. S03 is the single wide that shows the gap closing on K. K-06's body pose reads before FX-BOOM's dome (dome rolls from 9.55 in S06). Layer jobs: FX-DIVE marks departure, the flash marks arrival, the dome sells scale, FX-SETTLE residue clears. The warm palette belongs to the environment, never repainting the foe's costume. The reduced tier keeps direction and contact.
- **Check:** QA-VIS-01, QA-ACC-06, QA-VFX-08

## 01 Cutscenes\Cinematic Atlas\Character performance studies

### L02-0020 · S02, S05, FX-DIVE
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Gambit and Wolverine - readable handoffs and transferred effect ownership.md`
- **Gist:** A two-performer handoff reads when the setup relationship precedes the effect change; a direction streak and a result explosion do different jobs.
- **Verdict:** REFERENCE
- **Applies to:** FX-DIVE, FX-CLASH, FX-BOOM; C4 §4.6–4.9
- **How:** No team-up here, but the layering rule informs C4: FX-DIVE's sheared-air streaks carry the dive direction and end at K-05 (τ 7.0875); FX-BOOM marks the result. They stay separate shapes, never one continuous glowing trail from the apex to the crater. Review a reduced-brightness S05 still where the direction cue survives as geometry.
- **Check:** QA-VIS-01

### L02-0021 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\INDEX.md`
- **Gist:** Index of the Moon Knight, Storm and Gambit/Wolverine performance studies, with sampling scope and ownership exclusions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the three studies are L02-0020, L02-0022 and L02-0023.
- **Check:** —

### L02-0022 · S02, S04, TG_DIVE, mane
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Moon Knight - cape silhouette and delegated supernatural scale.md`
- **Gist:** A caped fighter stays readable when body, cape and the largest effect take separate visual roles; review with particles hidden, then with the cape hidden.
- **Verdict:** REFERENCE
- **Applies to:** S02, S04, S09; TG_DIVE, TG_DOWN; Battle Beast's mane; C2 §7, C3 §1.1, C8 §7.3
- **How:** Informs the costume worst case: a caped foe's cape and Battle Beast's mane are secondary layers with a settling deadline, never covering the lead forearm. For S02 and S04 run the three-pass review the note describes (particles hidden: does the dive still point at K? cape hidden: does the torso still act?), then both restored.
- **Check:** QA-VIS-03, QA-CAM-05

### L02-0023 · S01, S02, S06, S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Character performance studies\Storm - environmental anticipation and composed authority.md`
- **Gist:** Power reads through affected terrain before a full reveal, a calm central body against a violent environment, and a facial close-up only after the big event.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B6, B8; S01, S02, S06, S08b; TG_APEX; FX-SUN, FX-BOOM, FX-ROAR; C1, C3 §2.3
- **How:** S01 reveals Battle Beast as a silhouette over the wall before any close view. S02 keeps the foe composed at the apex (breathing only, a chosen head turn) while the sun flare carries the scale. S06 gives the boom to the environment (dome, column dust) with small bodies. His frontal close-up comes only in S08b, after the result, as the consolidating character moment. Every effect has one direction (sky-to-ground for the crash, outward along the ground for the roar).
- **Check:** QA-VIS-01, QA-CAM-05

## 01 Cutscenes\Cinematic Atlas\Character scale and control studies

### L02-0024 · S06, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Doctor Strange from finger gesture to room-scale spectacle.md`
- **Gist:** A spell grows from a specific hand operation to room scale while known architecture stays visible; the effect then clears back to the readable battlefield.
- **Verdict:** APPLIED
- **Applies to:** B5, B6; S05, S06; FX-CLASH, FX-BOOM, FX-PILLAR; C4 §4.9, §1.6
- **How:** The boom starts at a body-scale origin (the fist on the chest at K-06) and only then becomes the arena-scale dome in S06, rolling over the columns, the gate and the PillarCrack the viewer already knows from S03; by 10.55 the dust has thinned enough for the crater and the foe at X to read. The note's near-white full frame is not taken (owner rule: no white, flash transparency ≥ 0.75).
- **Check:** QA-VFX-02, QA-VFX-06, QA-VIS-01

### L02-0025 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\INDEX.md`
- **Gist:** Index of the Doctor Strange, Magik and spatial-magic studies, with exclusions and a still-open Larfleeze route.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; its studies are ledgered as L02-0024, L02-0026 and L02-0027.
- **Check:** —

### L02-0026 · K-06, FX-DIVE
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Magik portals sword direction and transformation contrast.md`
- **Gist:** Portals need readable thresholds; a bright event should separate two readable poses, and trails need a policy at discontinuous movement.
- **Verdict:** REFERENCE
- **Applies to:** K-06; TG_HIT; FX-DIVE, FX-BOOM; BeastFX324; C4 §4.6, §5
- **How:** Two transferable points for C4: the K-06 flash sits between two readable foe poses (TG_HIT at 9.30, the launch pose after 9.3667) and never replaces the body for more than its two frames; any Trail on the foe (FX-DIVE) clears its history when the double is re-placed at bind or by the scale shift, so no streak draws across space. Torn rocks and slabs stay `CanCollide = false`.
- **Check:** QA-VFX-02, QA-VIS-02

### L02-0027 · global, lifecycle
- **Path:** `01 Cutscenes\Cinematic Atlas\Character scale and control studies\Spatial magic without hidden control denial.md`
- **Gist:** Write each effect's spatial promise before drawing it; stage a target only after the game accepts the state, and define success, miss, interruption and target-loss outcomes.
- **Verdict:** APPLIED
- **Applies to:** global; BeastDirector324 (payload, fallback, restore); UltimateService101 (unchanged); C7 §5.2, §5.7; C8 §3.2
- **How:** The cut is the approved G ultimate: the director runs only from the server payload `{caster, target, id}` after acceptance and moves doubles, never the real players. Outcomes are all authored: success (full run), interruption (restore at any t, QA-LIF-03), target loss or setup error (the brief §9.7 minimal fallback on the same clock), missing assets (stand-ins). Post effects and Lighting end with the sequence. No dome or ring is shaped like a cage around the real target.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-06, QA-NET-01

## 04 Characters and Pop Culture\Cinematic Atlas\Character signature studies

### L02-0028 · B1, K-05, K-06
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Dante - weapon handling and personality between impacts.md`
- **Gist:** Tools give hands specific behaviour; each tool changes the action shape (long blade arc versus compact limb point), and transitions between tools must be authored.
- **Verdict:** REFERENCE
- **Applies to:** B1 (mace release), B5; FX-LAND1, FX-CLASH, FX-BOOM; C2 §6, C4 §4.8–4.9
- **How:** Dante is another candidate, but the grammar transfers: while he holds the mace, the landing reads as a long-axis plant; once he is bare-fisted, the hit effects are compact points at the fist (FX-CLASH at the knuckle midpoint, FX-BOOM on the chest), not sweeping arcs. The mace-to-fist change is authored once (1.75–1.85: grip held, fingers open, hand withdraws), never a pop.
- **Check:** QA-VFX-08, QA-ANI-16

### L02-0029 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\INDEX.md`
- **Gist:** Index of the Dante, Larfleeze cover and collector-versus-improviser studies, with evidence counts and exclusions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting only (L02-0028, L02-0030, L02-0031).
- **Check:** —

### L02-0030 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Larfleeze - verified cover silhouette and possessive performance proposal.md`
- **Gist:** Two inspected Larfleeze covers give a face, hand and crest vocabulary for a candidate silhouette sheet; motion remains unverified.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A candidate's static art and greed-themed pose proposals; no flight, clash or impact staging transfers.
- **Check:** —

### L02-0031 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character signature studies\Signature decisions - collector versus improviser.md`
- **Gist:** Contrasts a collector and an improviser through their object relationships, with ownership, miss, interruption and cleanup exercises for each.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Candidate design verbs for Larfleeze and Dante; its cancellation checklist is already carried by L02-0027 for this cut.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Character staging references

### L02-0032 · FX-BOOM, S05, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Gambit cards and staff across presentation and gameplay.md`
- **Gist:** A small prop needs different carriers at different scales; the brightest screen occupation is an event that must give the body back quickly.
- **Verdict:** REFERENCE
- **Applies to:** S05, S06; FX-CLASH, FX-BOOM; C4 §1.6, §6
- **How:** Informs C4's phase shape: FX-BOOM's peak is the 9.30 event, and by 9.50 (end of S05) the foe's falling body must read clearly again; the dome reads as its own shape in S06, not a constant saturated cloud. It also warns reviewers not to borrow editorial wipes as effects: we have none, only the two latched flashes.
- **Check:** QA-VFX-02, QA-VIS-01

### L02-0033 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\INDEX.md`
- **Gist:** Index of the Gambit and Robbie Reyes staging studies and the prop-led briefs, with attribution exclusions and the open Larfleeze gap.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; its studies are L02-0032, L02-0034 and L02-0035.
- **Check:** —

### L02-0034 · S06, S07
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Robbie Reyes chain and Penance Stare staging.md`
- **Gist:** A chain reads by its curve and active end, not equal flame; a symbolic peak must then return the real arena and result.
- **Verdict:** REFERENCE
- **Applies to:** S06, S07; FX-BOOM, FX-CRASH; C4 §1.6, §6
- **How:** Another hero's kit; one transferable point: the return after the peak is a designed beat. After the 9.30 boom the arena, the crater at X and both bodies must be legible by the S07 cut (10.55). The source's full white frame is not taken (owner rule; flash transparency ≥ 0.75; zebra ≤ 0.5 %).
- **Check:** QA-VFX-06, QA-VIS-01

### L02-0035 · B1, the mace
- **Path:** `01 Cutscenes\Cinematic Atlas\Character staging references\Two prop-led cinematic briefs for an arena fighter.md`
- **Gist:** Two original prop briefs: a prop-ownership timeline, controlled duplicates, success and miss endings, and a final state matching the server's result.
- **Verdict:** APPLIED
- **Applies to:** B1, B9; K-01; the mace; BeastDirector324 (dress, restore), BeastStage324; C2 §6.2, C7 §2.9, §5.4
- **How:** The mace detach happens on the double only: the detached mace parts are ours, anchored at the 1.80 release CFrame, and destroyed at restore; the real caster's mace never leaves `MaceGrip135F`. No second mace may exist while the double still shows one (one visible mace at every frame). The foe's final state (crater, lying) matches the single server damage at 9.30. Fallback: mace hidden for the whole scene and a palm landing.
- **Check:** QA-LIF-02, QA-VFX-05, QA-DMG-01

## 01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies

### L02-0036 · K-05, K-06, B9
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - a caring touch with a separate recipient performance.md`
- **Gist:** In a two-person contact both sides perform; the touching surface must meet a named surface while the recipient's head stays free to respond.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06, B9; TG_RECOIL, TG_HIT, TG_DOWN; C3 §2.6–2.8, §4
- **How:** The foe is a performer, not a target dummy: at K-05 the guard opens and the head reacts on its own curve; at K-06 the chest caves while the head whips on a separate layer. The fist is never parented to the chest; contact is two named surfaces (knuckle face to Torso front face) judged from the shot camera and C8's +x side camera. In S09 the foe's weak head lift at 15.50 is his own answer.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-18

### L02-0037 · B1, B2, S01, S02
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - changing from observer to participant through the whole body.md`
- **Gist:** A reaction is an action transition: hold a readable baseline, then break it with the whole body, and give the arrival a concrete task.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B8; S01, S02, S08a; BB_LOOKUP, TG_APEX, TG_DIVE; C2 §4.2, C3 §2.3
- **How:** Two decisions: Battle Beast's head snap at 2.25 is the end of rising and the start of hunting (chest and shoulders follow the head, not the head alone); the foe's apex hold (2.60–3.00, arms loose, chin down) is the baseline that the tip-over (3.00–3.40) breaks with the whole torso before the dive commits. On the rim the arrival task is concrete: look down at the foe (13.05) before the inhale.
- **Check:** QA-VIS-01, QA-ANI-03

### L02-0038 · B8, B9, S08a, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - keeping aftermath active through searching attention.md`
- **Gist:** Keep an aftermath active by giving the performer something to find out; map each look target and keep the ending brief once its information is clear.
- **Verdict:** APPLIED
- **Applies to:** B8, B9; S08a, S08b, S09; `look` constraints in actors.beast; C2 §4.7–4.8
- **How:** Attention map: rim walk (11.95–12.95) eyes on the foe at X; inhale (13.05) still on him; roar (13.30) to the sky; S09 a slow head turn toward the sun (−x), capped at 35° so the face stays three-quarter in C1's lens. The look constraint drives head and neck only, so the shoulders stay square to the crater; no root snaps between targets. The cut ends at 18.00 with no extra scanning.
- **Check:** QA-ANI-03, QA-ANI-16, QA-VIS-01

### L02-0039 · B8, S08a, S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - letting an expression change as consequences become visible.md`
- **Gist:** An expression should change as the consequence becomes visible; with limited faces, carry the change through head angle, shoulders and hands, shown with its context.
- **Verdict:** APPLIED
- **Applies to:** B8; S08a, S08b; BB_ROAR, BB_STAND_RIM; C2 §4.7
- **How:** R6 faces cannot act, so his appraisal is body-borne: on the rim the head tilts down to the foe with shoulders dropping slightly and fists loosening (respect), then the chest lifts, head back and fists clench for the roar (triumph). S08a keeps the beaten foe in the lower-right foreground so the appraisal has its context before the frontal S08b roar.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0040 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - playful power through fingers eyes and an ordinary object.md`
- **Gist:** A child's fine finger work and steady gaze make a hovering toy read as personal power; the object is set down when attention moves.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A finger-precision manipulation beat for construct or telekinetic heroes; Battle Beast has block R6 hands and no manipulation power in this cut.
- **Check:** —

### L02-0041 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\Betrayed - turning reassurance into protective interposition.md`
- **Gist:** A touch turns into protection when the body moves between the protected person and the threat while keeping both visible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Protective interposition needs an ally or protected subject; this cut has only two rivals and no rescue beat.
- **Check:** —

### L02-0042 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cinematic acting and aftermath studies\INDEX.md`
- **Gist:** Index of six Betrayed acting studies with source identity, 199 sampled positions and the application boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the six studies are L02-0036…0041.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies

### L02-0043 · K-01, K-02a, K-08, B1, B7
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - connecting a grounded recovery to the next attack.md`
- **Gist:** A low recovery reads when the support order is authored and the held object keeps clearance as the body rises into the next action.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-02a, K-08; B1, B7; BB_FERAL_LAND; the mace; C2 §4.1–4.2, §4.6
- **How:** Both landings are ordered support changes, not a root lifted into a stance. K-01 (1.43): soles plus the mace head → rise (1.75) with the fist still on the grip → release (1.80) → soles only (K-02a). K-08 (10.70): soles plus palm_R → sink 2–4 frames → palm lifts → rise 11.20–11.75. Check each from the shot camera and C8's side camera with dust off; no hovering palm, no knee through the sand.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-08, QA-ANI-13

### L02-0044 · FX-ROAR, FX-CLASH, FX-LAUNCH
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - handing an effect from the shoulder to the weapon.md`
- **Gist:** An effect needs a readable owner before it grows: surface cue on the body, first shape outside the body, then the released form travelling alone.
- **Verdict:** APPLIED
- **Applies to:** FX-ROAR, FX-CLASH, FX-LAUNCH; C4 §4.5, §4.8, §4.12; BeastFX324
- **How:** Each effect gets three checkpoints in C4's rows. FX-ROAR: a breath puff at the mouth (13.30) → the ground ring born under his feet → the ring travelling outward alone (to 14.20), never stuck to the head. FX-CLASH: born at the knuckle midpoint at 9.00, then a free-travelling ring. FX-LAUNCH: sand bursts at his soles at 6.20 before rocks leave. No white flash replaces the ownership cue.
- **Check:** QA-VFX-08, QA-VFX-02, QA-VIS-01

### L02-0045 · S04, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - keeping a held result alive without inventing another attack.md`
- **Gist:** A held result stays alive through subordinate secondary motion, not a new attack; choose the shortest hold that reads and test it with secondary motion off.
- **Verdict:** APPLIED
- **Applies to:** S04 (8.10–8.40 splash hold), S09 (14.60–18.00); FX-SETTLE, FX-WIND; the mane; C1 §3, C2 §7
- **How:** The splash hold is kept alive by the bodies at rate 0.1, the mane and hanging rocks on τ; S09 by breathing, the mane in the wind, motes and the foe's 15.50 stir. Nothing new attacks in either hold. Review both with secondary motion disabled: the composition must still read; then restored, the mane must never cross his eyes or the foe's face.
- **Check:** QA-ANI-19, QA-VIS-03, QA-CAM-10

### L02-0046 · K-05, S04b, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - making a fast approach end in a readable threat stop.md`
- **Gist:** A fast approach should end at a defined stop with an ordered receiver response, and the close threat image needs a wide result showing both bodies.
- **Verdict:** APPLIED
- **Applies to:** K-05; S04b (optional), S05; TG_RECOIL; C1 §3 (S05), C3 §2.5–2.6
- **How:** K-05 is the stop: both fists meet at K on τ 7.0875 with no penetration beyond tolerance. The foe's response is ordered: the fist and forearm are driven back first, then shoulder, then torso, while the root keeps its path. If C1 keeps S04b (fists 0.5 apart), S05 must open on both full bodies (45 % and 30 % of picture height) before K-05 so the close image has a body relationship.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-18, QA-CAM-05

### L02-0047 · S02, S03, S04 (cuts 4.40, 6.60)
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Dragons - revealing a large attack without reversing its destination.md`
- **Gist:** Reveal a large incoming threat destination-first: preparation, first independent form, wide threat, receiving view, each cut keeping who it is coming for.
- **Verdict:** APPLIED
- **Applies to:** B2–B4; S02, S03, S04; K (the clash point); C1 §2.2 overhead map, §2.4 cut audit
- **How:** The foe's destination is K and, beyond it, Battle Beast. S02 ends with him passing the lens going right → left and down; S03 picks him up entering top right (5.60–5.70) on the line to K above Battle Beast; S04 keeps him upper right diving at K. The cut pairs 4.40 and 6.60 are reviewed side by side for "where from, where to". The sun core never swamps his contour (pale tawny core, no white).
- **Check:** QA-CAM-06, QA-CAM-10, QA-VFX-06

### L02-0048 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\INDEX.md`
- **Gist:** Index of eight contact and continuity studies from three short intervals of two saved official sources, with decoded-frame verification.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the studies are L02-0043…0047 and L02-0049…0051.
- **Check:** —

### L02-0049 · S01→S02, S03→S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - handing attention between airborne partners before a target contact.md`
- **Gist:** Two airborne actors need distinct jobs; hand attention from a last shared image to a first isolated image that keeps the focal actor's pose and direction.
- **Verdict:** APPLIED
- **Applies to:** B1–B4; S01, S02, S03, S04; BB_LOOKUP, BB_LOAD, BB_RISE_PUNCH; C1 §2.4
- **How:** Viewed frames `spider-rescue-impact/contact-3.jpg` (568.000–569.750): a wide with both small figures against the bridge (568.75), then the hero isolated against sky in a tucked rising pose (569.00) coiling up. Here: S03's last frames are the shared image (him at L in the load crouch, the foe on the same line above), and S04 opens with him rising into frame from below in the same direction. The S01→S02 handoff is his upward gaze at 2.25.
- **Check:** QA-CAM-06, QA-VIS-01

### L02-0050 · K-06, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - keeping an armored target readable through contact and separation.md`
- **Gist:** Make arrival, established contact and departure separate readable images; named contact surfaces, no floating approach, no sticky attachment after separation.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; B5; S05; TG_HIT; FX-BOOM; C3 §4.2, C8 §5.6
- **How:** Viewed frames `spider-rescue-impact/contact-4.jpg` (570.000–571.750): localized sparks at first contact (570.25), then the attacker's relation to the target held readable over about a second before he rises clear. Here: the fist arrives on the chest at 9.30, holds through the 4-frame stop (the established image), then leaves at 9.3667 as the foe launches; nothing drags Battle Beast with him. Bulky armoured targets keep the chest witness on the armour's front face.
- **Check:** QA-ANI-10, QA-ANI-12, QA-VIS-02

### L02-0051 · S03, K-08
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene contact and continuity studies\Spider-Man 2 - preserving the floor relationship through a low rescue transition.md`
- **Gist:** A low route under an overhead obstacle needs its swept clearance and support phases solved on a locked side camera before any dramatic framing.
- **Verdict:** REFERENCE
- **Applies to:** S03 (the run under the NW lintel), B7; K-08; C3 §6, C8 §5 (setGeo)
- **How:** Informs two checks. The sprint under the NW lintel (bottom ≈ 23.7, on x = 0) clears his head and mane with a wide margin even at sB 1.5, but QA-ANI-13 still sweeps it. The K-08 landing's support phases (soles and palm, then palm lifting) are judged first on C8's locked +x side camera, then in the S07 lens. Dust stays off for that pass.
- **Check:** QA-ANI-13, QA-ANI-07

## 01 Cutscenes\Cinematic Atlas\Cutscene direction

### L02-0052 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A Larfleeze candidate cinematic organized around possession.md`
- **Gist:** Proposes possession (notice, claim, guard, retain) as Larfleeze's cinematic premise, distinct from Green Lantern's disciplined constructs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A candidate's premise; the general "premise as a verb" method is carried by L02-0064.
- **Check:** —

### L02-0053 · S01–S09 grade
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A color crescendo that leaves room for the final image.md`
- **Gist:** Plan colour as a sequence-level progression so the climax can still gain emphasis; tie changes to visible sources and keep the ending consequential.
- **Verdict:** APPLIED
- **Applies to:** C4 §3.6 (per-shot grade, real-t keys), §3.2; S01–S09; FX-SUN, FX-BOOM
- **How:** Colour strip: S01 warm haze with a muted floor; S02 bright sky with the pale tawny sun core; S03 wide and slightly cooler in the shadows; S04 held, not the peak; the warmest, brightest event is 9.30 (FX-BOOM, flash ≤ (255, 232, 190)); S06–S08 dust-desaturated; S09 golden but calm, the sun behind him. Proposal for C4: check the strip at thumbnail size and in greyscale so S04 never reads as the climax. Every grade key restores under black at 17.80.
- **Check:** QA-VFX-02, QA-VFX-06, QA-LIF-02

### L02-0054 · C8 review
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A directors review that produces specific revisions.md`
- **Gist:** Replace "make it more epic" with layered review: find the earliest failure, record evidence, the desired behaviour, the smallest change and its regression risk.
- **Verdict:** APPLIED
- **Applies to:** C8 §7 (QA-VIS passes, per-shot sign-off, defect log); 06 Build log
- **How:** The review order is the build order: mannequin camera pass first (geography, screen direction), then bodies with effects off, then VFX, light and audio, then the full Play recording. Each C8 defect-log row already carries first visible frame, the threatened must-read line, layer, hypothesis and a one-variable retest; reviewers mark each must-read line observed, inferred or not checked.
- **Check:** QA-VIS-01, QA-VIS-04

### L02-0055 · K-06, B5
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A fast final punch that still reads as the culmination.md`
- **Gist:** Keep the decisive punch fast; make it the culmination through prepared attention, a distinct function and an unmistakable consequence, not by slowing it.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; B4, B5, B6; S04, S05, S06; FX-CLASH, FX-BOOM; C2 §4.5, C4 §4.9
- **How:** The owner's slow motion ends at 8.75, before either contact, so both hits land at full speed. K-06 differs from K-05 in function and path: a whipping haymaker through the opened guard into the chest, after K-05's fist-on-fist stop. FX-CLASH residue thins before 9.30 so the chest contact region is clear. The consequence (dome, cracked column, crater) is bigger and new. The 4-frame hold is cinematic only; server damage stays at 9.30.
- **Check:** QA-ANI-09, QA-ANI-10, QA-VFX-02, QA-DMG-01

### L02-0056 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A giant construct dragon must perform the finale.md`
- **Gist:** The Green Lantern finale's construct dragon must perform the decisive action, announced by features and staged with scale anchors and clearance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's approved dragon finale; this cut has no construct.
- **Check:** —

### L02-0057 · global
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A novelty budget for repeated casts.md`
- **Gist:** A repeatedly cast ultimate should rest on lasting satisfactions and spend novelty on one or two deliberate changes; any variation must stay bounded and reproducible.
- **Verdict:** APPLIED
- **Applies to:** global; B4 (the one slow motion), B5, B8; BeastData324; C8 §3.2
- **How:** Stable signature beats: the vault, the fist-on-fist clash, the decisive haymaker and the roar. The one deliberate novelty is the slow-motion splash. Nothing is random: the same spec gives identical frames on every cast; only the target's costume and scale vary, and the scale solver keeps K-05/K-06 on the same frames. Proposal for C8: one "three casts in a row" viewing in the owner Play checklist to catch waiting.
- **Check:** QA-LIF-04, QA-FPS-03

### L02-0058 · S04, S05, S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A readable value window inside dense energy spectacle.md`
- **Gist:** Reserve a local light-dark window around the decisive body or contact per beat, and find the layer that closes it by hiding layers singly.
- **Verdict:** APPLIED
- **Applies to:** S04, S05, S06, S08b; FX-SUN, FX-CLASH, FX-BOOM, FX-ROAR; C4 §6 (readability audit)
- **How:** Priority masks: S04 splash, the two dark silhouettes against the bright sky with the sun core in the gap, never behind a fist; K-05, the two fists; K-06, the fist on the chest and the foe's outline; S06, the foe's streak to X; S08b, his face clear of roar dust. Proposal for C4: add these five masks to the readability audit, checked in greyscale at 4:3 and by hiding one layer at a time.
- **Check:** QA-CAM-10, QA-VFX-06, QA-VIS-01

### L02-0059 · global, §8.3
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A shared beat contract for camera animation audio and VFX.md`
- **Gist:** Before polishing, write one beat contract (meaning, owner, participants, evidence per event) so camera, animation, audio and effects agree, and damage stays with the game.
- **Verdict:** APPLIED
- **Applies to:** brief §8.3 event table; C7 §6.4 (real ↔ τ table); C5 §7; BeastDirector324; UltimateService101
- **How:** The §8.3 table is the contract, and C7's conversion table gives every event its real t and τ. Damage stays at 9.30 on the server and no visual offset moves it. Per hit: the S05 lens frames the contact region from 8.75; the dive whoosh (C5) is separate from the 9.00/9.30 transients; FX-CLASH fires on τ 7.0875, not earlier. Everything is sampled from t, so nothing is a delayed callback that survives an interrupt.
- **Check:** QA-FPS-02, QA-AUD-04, QA-LIF-03, QA-CON-02

### L02-0060 · S01, S03, S06, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\A visual setup that earns its later payoff.md`
- **Gist:** A payoff is earned when an earlier, noticeable detail gains a new function; keep a visual similarity between the two appearances and a truthful fallback.
- **Verdict:** APPLIED
- **Applies to:** S01, S02, S03, S04, S06, S09; FX-PILLAR; the mace; FX-SUN; C1 §3, C4 §5.5
- **How:** Setups and payoffs: the PillarCrack at S03's right edge splits in S06; the floor seen in S03 gets the crater at X in S06; the mace planted in S01 stands in S07 and S09; the sun beside the foe in S02 sits between them in S04 and behind the winner in S09. If `Beast324Assets` is missing, stand-ins keep the same places, so no payoff points at nothing.
- **Check:** QA-VIS-01, QA-LIF-06

### L02-0061 · global timing
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Action density is different from cutting faster.md`
- **Gist:** Action density is the count of meaningful changes the viewer can follow, not edits per second; draw cut and event timelines separately and look for gaps.
- **Verdict:** APPLIED
- **Applies to:** brief §5, §8.3; S01–S09; C1
- **How:** Ten cuts in 18 s, with events every 0.3–0.8 s outside two deliberate stretches: the sprint (3.40–5.85, carried by the pull-back reveal and the foe entering top right at 5.60) and the S09 hold (carried by the 15.50 stir and the push-out). S04 is one shot of 2.15 s whose density comes from the arc arriving on the splash, not from cutting. Review: a viewer must retell the order (vault, dive, launch, clash, blow, crash, roar) after one viewing.
- **Check:** QA-VIS-01, QA-CAM-01

### L02-0062 · K-05, K-06, B4–B6
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Aerial exchanges need a shared body-space contract.md`
- **Gist:** Mid-air fighters need one explicit shared action frame with separation, facing and contact surfaces at start, contact and release, and a gravity reference.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; B4–B6; arena space A; C3 §4–5, C7 §2.4
- **How:** Both bodies are authored in the static arena frame A: the launch L → K and the dive Apex → K converge on K at τ 7.0875. Contact surfaces are fist face ↔ fist face, then fist ↔ chest front face; there is no attachment between the roots. The foe's velocity changes only after K-06 (launch about 45 studs/s at 50° down). C3's bind-time scale rule keeps the contacts at sF 0.8–2.0. Column tops and the floor stay in frame as the gravity reference in S04–S06.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-14, QA-ANI-18

### L02-0063 · B0–B9
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\An attention schedule for three or more active characters.md`
- **Gist:** Give each beat one primary actor, a supporting action and a background state; use timing offsets and space before colour to separate many actors.
- **Verdict:** REFERENCE
- **Applies to:** B1–B9; C1 §3
- **How:** Only two actors here, but the schedule still informs C1's review: primary actor per beat is B1 him, B2 the foe, B3 him launching with the foe as support, B4 both (the pair as one composition), B5 the contact, B6 the environment, B7–B9 him with the foe as background. No beat asks the viewer to follow both actors' separate decisions at once.
- **Check:** QA-VIS-01

### L02-0064 · global premise
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\An ultimate premise expressed as a dramatic verb.md`
- **Gist:** Express an ultimate as one sentence (actor, verb, obstacle, decisive change) and a verb chain that survives effects removal and storyboard shuffling.
- **Verdict:** APPLIED
- **Applies to:** global; brief §3.1–3.2; B1–B9
- **How:** Premise: Battle Beast answers a worthy rival's challenge head-on in the sky and proves himself the stronger with a second blow. Verb chain: hunt (B1) → challenge accepted (B2–B3) → meet (B4–K-05) → overpower (K-06) → claim (B8 roar) → stand (B9). Shuffle test on the S01–S09 cards: no other order is plausible. Silent effects-off viewing must yield "the lion beat the flier".
- **Check:** QA-VIS-01

### L02-0065 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Battery charging as visible causality rather than a pause.md`
- **Gist:** The Green Lantern battery charge must show a source, an accumulating path and a release into the final construct rather than a long glow pause.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's battery finale; the general "pause must keep story moving" point is carried for S04 by L02-0045 and L02-0061.
- **Check:** —

### L02-0066 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Believable Corps arrivals instead of instant formation snaps.md`
- **Gist:** Green Lantern Corps members must travel into formation along readable corridors with deceleration and settling, not snap to final positions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Supporting-ensemble arrivals for the Green Lantern finale; this cut has no supporting actors.
- **Check:** —

### L02-0067 · S01, S03, S05–S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Camera shock that follows force instead of random noise.md`
- **Gist:** Camera response should follow a specific force (direction, onset, settle) over a base path that reads without shake, with no default roll.
- **Verdict:** APPLIED
- **Applies to:** C1 §1.4 impulses; S01, S03, S05, S06, S07, S08a, S08b; BeastDirector324
- **How:** C1's impulses already follow force: 1.43 down (landing), 6.20 up (launch), 9.00 lateral along the fists (1, 0, 0), 9.30 along the blow (0.6, −0.8, 0), 10.20 down and smaller (crash at distance), 10.70 down, the footfalls (0.08–0.10), the roar toward the viewer (0, 0, 1). No roll, no shake in S02, S04 or S09. The 9.30 tail carries into S06 by cross-cut summation; check it settles before the 10.20 impulse.
- **Check:** QA-CAM-08, QA-CAM-07, QA-ACC-03

### L02-0068 · lifecycle, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Cancellation must preserve what actually happened in the story.md`
- **Gist:** A cancelled cinematic recovers to the last true state, keeps presentation apart from outcome, and never restores over a newer sequence.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (interrupt, lease, fallback); UltimateService101; C7 §5.3, §5.7; C8 §3.2
- **How:** Boundaries: before 9.30 an interrupt restores with no victory implied; after 9.30 the server's one damage event already stands and restore does not undo it. The minimal fallback still plays K-06 at 9.30 on the same clock. An interrupted director restores the camera only while it still holds `CameraLease324`; a foreign lease is left alone. No callbacks are queued, so nothing fires after restore.
- **Check:** QA-LIF-03, QA-LIF-05, QA-DMG-01

### L02-0069 · S05, K-05, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Compose the impact in screen space before adding shock.md`
- **Gist:** Compose each impact as approach vector, contact location, receiving mass and exit direction in screen space, then add effects and shake around that hierarchy.
- **Verdict:** APPLIED
- **Applies to:** S05; K-05, K-06; FX-CLASH, FX-BOOM; C1 §4.4, §3.11
- **How:** S05 is composed first: fists meet at frame centre on K (Battle Beast 45 %, the foe 30 % of picture height, both full bodies), the sun kept above the picture top so the flashes are the only bright events, the foe's exit screen right and down. The contact sheet is six frames: 539/540/543 and 557/558/562, reviewed silhouettes-only, then base camera, then full effects and shake.
- **Check:** QA-CAM-05, QA-VIS-02, QA-VFX-06

### L02-0070 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Construct choreography as a sentence of useful transformations.md`
- **Gist:** Green Lantern construct sequences should read as a sentence of useful transformations with retained features linking one form to the next.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Construct grammar for Green Lantern; Battle Beast makes no constructs.
- **Check:** —

### L02-0071 · cuts 2.60–14.60
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Cut when the action changes the viewers question.md`
- **Gist:** Cut when the next shot answers or changes the viewer's question; keep a cut-purpose ledger and test the edit without music.
- **Verdict:** APPLIED
- **Applies to:** S01–S09; C1 §2.4 cut audit
- **How:** Cut-purpose ledger: 2.60 "what is he looking at?" → the rival; 4.40 "is he coming?" → both on one line; 6.60 "what happens when they meet?" → the splash; 8.75 → the contact; 9.55 "how big was that?" → the dome; 10.55 "where is the winner?" → the landing; 11.75 "what will he do?" → the walk; 13.05 → the roar; 14.60 → the result. Each cut keeps a spatial anchor (sun side, columns). The first review is silent.
- **Check:** QA-VIS-01, QA-CAM-01

### L02-0072 · S09, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Design the ending image before the middle spectacle.md`
- **Gist:** Design the final relationship image first, plan the arrival into it, and make sure no stronger image earlier steals the culmination.
- **Verdict:** APPLIED
- **Applies to:** B9; S09 (C1 §4.5, the inverted splash diagonal); S04, S05, S08b
- **How:** S09 is fixed: winner standing centre-left on the rim, sun up-left behind him, rival low right in the crater, a slow push-out. Risk: the S04 splash is the strongest composition in the cut. Proposal for C1/C8: run the unlabelled silhouette-strip test (S04 splash, S05 K-06, S08b roar, S09) and confirm reviewers pick K-06 or the roar as culmination and S09 as the result; otherwise strengthen the roar's scale.
- **Check:** QA-VIS-01, QA-VIS-04

### L02-0073 · C8 timing
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Diagnose cue offsets by finding the first disagreement.md`
- **Gist:** When a beat feels late, find the first track that diverges from the beat contract instead of shifting every cue; separate start time from perceived emphasis.
- **Verdict:** APPLIED
- **Applies to:** C8 §5.3 (event-sync table), §7.4 defect log ("clock" layer); C5 §5; QA324
- **How:** The risk here is the clock split: bodies and τ-clocked particles on τ, audio and flashes on real t. For a late-feeling hit, compare the body frame, burst frame and sound frame of the same event in QA-FPS-02's event-sync table first; then re-run the frames at rate 1 (C8's clock-layer retest). Distinguish a transient that peaks late in its asset from a late start. Also test rapid recast.
- **Check:** QA-FPS-02, QA-AUD-04, QA-LIF-04

### L02-0074 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Earth-to-run transitions with a continuous Flash trail.md`
- **Gist:** The Flash's Earth-view trail must hand over to his in-game sprint with matching tangent, direction and gait phase, not a flash-covered cut.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A Flash-specific scale transition; the general motion-match rule is carried by L02-0081.
- **Check:** —

### L02-0075 · S03, S05, S06, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Environmental consequences that explain force and scale.md`
- **Gist:** Let the environment explain force with a hierarchy (primary at the contact, secondary spreading, distant for scale), staggered and directed away from the cause.
- **Verdict:** APPLIED
- **Applies to:** B3, B5, B6; FX-LAUNCH, FX-BOOM, FX-PILLAR, FX-CRASH; C4 §4.5, §4.9–4.10, §5
- **How:** K-06 hierarchy: primary at the chest (flare and double ring, 9.30); secondary 0.1–0.3 s later (the dome rolling out from K, sand peeling off the column tops in order of distance from K); distant last (dust over the far tiers, the PillarCrack split). Everything moves away from K, never toward it before the hit. All of it is presentation at O324, removed at restore; nothing touches the live arena.
- **Check:** QA-VFX-08, QA-VFX-05, QA-VIS-01

### L02-0076 · B1–B9 escalation
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Escalation through changed problems rather than larger explosions.md`
- **Gist:** Escalate by changing the problem rather than enlarging the explosion; keep one familiar element per beat and place a deliberate restraint before the peak.
- **Verdict:** APPLIED
- **Applies to:** B1–B9; K-05, K-06; S04; C5 §5.3 (dry beat), §1.2 (hush)
- **How:** Problem chain: B1 he wants a fight; B2 the rival chooses the moment; B3 distance closes on one point; B4 suspension; K-05 equal force, a stalemate; K-06 breaks it, the decisive change; B6–B9 consequence. The restraint before the peak is the slow motion and the hush (beds silent 9.18–9.30) so K-06 lands into quiet. The dome is bigger than the clash ring because the situation changed, not as a goal in itself.
- **Check:** QA-AUD-03, QA-VIS-01

### L02-0077 · B1, B2, S01, S02
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Flight choreography built from destinations and decisions.md`
- **Gist:** Flight needs a destination, an obstacle and visible decision points; camera relation (lead, follow, observe) is chosen per decision, with depth layers for orientation.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B3; S01, S02, S03; TG_APEX, TG_DIVE; C1 §3, C3 §2.2–2.3
- **How:** The foe's dive has a destination (Battle Beast below, then K), a decision point at the apex (head turn 2.60–3.00 = sees him; tip-over 3.00–3.40 = commits), and S02's camera observes then is outrun (lag 0.06 → 0.30) so the speed shows. His vault has a destination too (L1 inside the wall). Depth layers: columns near, arcade middle, mesas and cliffs far, all preloaded from `Beast324Assets` so the high shots never show void.
- **Check:** QA-CAM-06, QA-LIF-06, QA-VIS-01

### L02-0078 · B5, B8
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Humor and surprise without deflating the decisive hit.md`
- **Gist:** Place humour where it does not weaken the decisive contact; protect the contact interval and keep the hero's established tone.
- **Verdict:** REFERENCE
- **Applies to:** B5, B8; C2, C5
- **How:** Confirms a tone decision: this cut has no comic beat. Battle Beast's register is feral respect and triumph, so the protected interval 8.75–9.55 and the roar carry no gag, mugging or exaggerated recoil, and no comic treatment (brief §1.2-8).
- **Check:** QA-VIS-01

### L02-0079 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\INDEX.md`
- **Gist:** Index of the cutscene-direction atlas grouped by premise, transitions, ensemble, constructs, synchronization and recovery, with its evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; every listed note has its own entry (L02-0052…0092).
- **Check:** —

### L02-0080 · global, late start
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Late observers should see the current beat rather than replay history.md`
- **Gist:** A late observer should see the current beat, not a replay of one-time startup cues; observers keep their own control and camera.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (participants only), BeastFX324 (stateless sampling), C5 §10.4; C8 QA-NET
- **How:** Only participants run the director; bystanders keep their own camera and movement. A client that starts late enters at `C.Shot(t_first)` and `C.Tau(t_first)` and does not replay bursts, cues or captions more than 0.25 s old: a client joining at 9.2 sees the S05 lens and hears the 9.30 hit, not the 9.00 clash. Proposal for C8: add a late start at 8.0 (inside the slow window) to QA-NET-02.
- **Check:** QA-NET-01, QA-AUD-04

### L02-0081 · cuts 6.60, 8.75, 9.55
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Match cuts that preserve motion instead of only shape.md`
- **Gist:** A match cut should carry two or three motion properties (screen position, direction, apparent speed, scale change), checked on a short silent loop around the cut.
- **Verdict:** APPLIED
- **Applies to:** S03→S04 (6.60), S04→S05 (8.75), S05→S06 (9.55); C1 §2.4, §4.3
- **How:** 6.60: he leaves S03 upward toward K and enters S04 rising from below (direction kept, the slow ramp already running). 8.75: S04 ends on an "in" push and S05 starts on the pair from the same +x side (direction and scale kept). 9.55: the foe drops right-down at the end of S05 and S06 shows the same down-right diagonal to X. Each cut gets a loop of the last and first 0.25 s as grey silhouettes with the tracked torso's screen path marked.
- **Check:** QA-CAM-06, QA-CAM-01, QA-VIS-01

### L02-0082 · S01–S09, aspect
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Mobile shot variants that preserve the same dramatic information.md`
- **Gist:** Narrow viewports need the same dramatic information, not just a wider zoom; list indispensable elements per shot and compare captures at each supported shape.
- **Verdict:** APPLIED
- **Applies to:** C1 §1.6, §3 aspect lines; S02, S04, S05, S08a; QA-ACC-07
- **How:** Indispensable per shot: S02 the foe's torso and the sun core (inside at 4:3, u 0.19–0.69); S04 both torsos, both lead fists and the sun core; S05 both fists at K. C1 already records that the strict thirds of QA-CAM-10 hold at 16:9 and 4:3 but loosen to u 0.35/0.65 at 21:9 and 19.5:9 with the composition kept. The letterbox and the subtitle-safe band (y ≥ −0.65) apply at every shape.
- **Check:** QA-CAM-05, QA-CAM-10, QA-ACC-07

### L02-0083 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Mogo must cause an observable change in the scene.md`
- **Gist:** Mogo's beat in the Green Lantern cut must show source, path and result, feeding the dragon finale rather than replacing it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern's Mogo beat; the source-path-result rule is already applied to our effects through L02-0044.
- **Check:** —

### L02-0084 · S07, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Occlusion wipes that belong to the choreography.md`
- **Gist:** An occluder crossing the frame must have a source, path and depth; it must not hide relocations, invalid contact or missing animation.
- **Verdict:** REFERENCE
- **Applies to:** S06, S07; FX-BOOM, FX-LAND2; C1 (S06/S07 alternates), C4 §4.11
- **How:** The cut uses hard cuts, no wipes. Two near-occlusions inform C4/C1: the K-08 landing dust rolling past the S07 lens has its source in frame (his landing) and must not cover the three-point contact at frames 642–646; the S06 dome must thin enough that X reads at 10.20 (C1's alternate lowers the aim if not).
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0085 · global identity
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Power choices that reveal character without inventing canon.md`
- **Gist:** Choose how a power is used to reveal the character; label interpretation as proposal and name the equally effective option the hero did not take.
- **Verdict:** APPLIED
- **Applies to:** B1, B3, B5, B8; brief §3.2, §7.4; C2 §3, C6
- **How:** His choices: he meets the rival head-on instead of waiting on the ground; he leaves the mace standing and fights bare-fisted, a respect gesture to a worthy rival (our interpretation, labelled as such in C6); he wins with a second heavier blow, not a trick; he roars rather than gloats. Unchosen: the mace strike of the old 281 plan. Silhouette test against Invincible's and Thragg's flight cuts: the leap from the ground and the roar must make him unmistakable.
- **Check:** QA-VIS-01

### L02-0086 · B2–B9, foe
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Preserving the opponent as a believable participant.md`
- **Gist:** Give the opponent an intelligible response to each beat, never reacting before contact, with proportion-specific staging and a truthful fallback if the target disappears.
- **Verdict:** APPLIED
- **Applies to:** B2–B9; TG_APEX, TG_DIVE, TG_RECOIL, TG_HIT, TG_DOWN; C3 §1.2 (what the opponent wants), §5; BeastDirector324 fallback
- **How:** Receiver column: sees him (2.60–3.00) → chooses the dive (3.00–3.40) → attacks fist-first (to 9.00) → meets equal force, guard driven open (9.00–9.30) → takes the blow (9.30) → crashes at X (10.20) → lies beaten, stirs at 15.50. Reactions start at or after τ 7.0875 / 7.3375. C3's scale rule covers sF 0.8–2.0 with declared exceptions above. A vanished target routes to the §9.7 fallback.
- **Check:** QA-ANI-18, QA-ANI-10, QA-LIF-03

### L02-0087 · B1, B5
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Reaction shots that change the meaning of the next action.md`
- **Gist:** A reaction earns screen time only when it changes the next beat's meaning; embed it in wider shots and never before its cause.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B5; S01, S05; BB_LOOKUP; C1 §3
- **How:** One true reaction shot: the head snap at 2.25 (he senses the rival) turns S02 into the answer. The foe's hit reactions stay embedded in the S05 wide with their causes; no recoil close-up follows either hit. Helmeted or faceless targets still read because the reaction is torso and limbs (guard driven open, chest caving).
- **Check:** QA-ANI-18, QA-VIS-01

### L02-0088 · S09, return
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Return to gameplay with an orientation the player can use.md`
- **Gist:** The release is part of the direction: end on an orienting image, release only the cinematic's own contribution, resolve the current subject.
- **Verdict:** APPLIED
- **Applies to:** B9; S09; BeastDirector324 (restore under black at 17.80, lease); C1 §4.5, C7 §5.6
- **How:** S09 already orients: he stands on the rim with the sun behind his shoulder and the arena laid out. At 17.80 under black the director stops the grade, shake, DOF and letterbox it created, releases `CameraLease324` only if still held, and sets `CameraSubject` to the player's current Humanoid (which may have respawned), letting the default camera rebuild its CFrame rather than reapplying the CFrame saved at 0.00. Proposal for C7: confirm that restore rule (open question 4).
- **Check:** QA-LIF-02, QA-LIF-05, QA-LIF-03

### L02-0089 · B1, B2, S01, S02
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Reveal a power through consequences before full exposure.md`
- **Gist:** Reveal a large presence through a ladder of clues (seen, inferred, unknown), each adding a new fact without a separate pause.
- **Verdict:** APPLIED
- **Applies to:** B1, B2, B3; S01, S02, S03; BB_LOOKUP, TG_APEX; FX-SUN
- **How:** Reveal ladder for the rival: clue (2.25) Battle Beast's head snaps up past the lens, so there is something above; silhouette (2.60) the foe alone and high beside the sun; function (3.40–4.30) the dive comes straight at us and passes out of the sun; relation (S03) the dive line ends at Battle Beast. Each step is inside action, with no held mystery shot.
- **Check:** QA-VIS-01

### L02-0090 · B2–B8 status
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Status changes that make a powerful hero interesting.md`
- **Gist:** Track the audience's belief about who controls the situation; show status changes through posture and camera relation, not random stumbles.
- **Verdict:** APPLIED
- **Applies to:** B1–B9; S02, S03, S04, S05, S08a, S09; C1 lens heights; C2/C3 posture
- **How:** Status track: B1 he is power on the ground; B2 the foe holds the high ground (S02 looks up 35° at a still, chin-down rival); B3–B4 he answers by rising to meet him (S04 worm's-eye holds them as equals); K-05 a stalemate; K-06 he takes control; S08a the camera sits in the crater looking up at him, the high ground now his. No stumble or doubt is added to either fighter.
- **Check:** QA-VIS-01

### L02-0091 · global duration
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Structuring a forty-second ultimate without forty seconds of waiting.md`
- **Gist:** A requested duration is a constraint, not a reason to stretch actions; allocate time to discoveries and consequences and bring a missing chapter rather than padding.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (18.00 s, locked); B0–B9; C1, C5
- **How:** The brief's 18.00 s follows the content: six chapters (entrance 2.3, rival 1.8, convergence 2.2, suspension 2.15, release 0.8, consequence and roar 5.05, held result 3.4). No strike is slowed except the owner's one slow-motion window, which sits before contact. Owner rule 2026-10-16 ("~40 s each unless told otherwise") applied to an earlier queue; see open question 1.
- **Check:** QA-CON-01, QA-VIS-01

### L02-0092 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene direction\Web-swing staging starts with an anchor the viewer can infer.md`
- **Gist:** A web swing reads when line, anchor and body arc agree, with load and release events and a truthful fallback if the anchor is missing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Spider-Man web staging; this cut has no tethers.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Cutscene motion studies

### L02-0093 · K-05, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - distinguishing near overlap from confirmed projectile contact.md`
- **Gist:** Screen overlap is not contact; audit projectile centre, target envelope and the authoritative result separately, and place the brightest accent where the contact really is.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; FX-CLASH, FX-BOOM; C8 §5.6 (contacts), §5 (origins)
- **How:** For both contacts, three overlays on the shot-camera stills (frames 539–543, 557–562): the striking fist tip, the receiving surface box, and the authoritative marker (9.30 damage). The ring and flare origins sit on the 3D contact point and are drawn in front of the foe's head from the S05 lens, never behind it. Screen proximity alone never passes QA-ANI-10; the probe measures in 3D.
- **Check:** QA-ANI-10, QA-VFX-08, QA-DMG-01

### L02-0094 · K-05→K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - overlapping a new hand accent with an outgoing orb aftermath.md`
- **Gist:** Overlapping beats stay organised when the outgoing result stays local to its contact and the next action starts from a separate, readable body centre.
- **Verdict:** APPLIED
- **Applies to:** B5; K-05, K-06; FX-CLASH, FX-BOOM; BB_HAYMAKER; C4 §4.8–4.9
- **How:** In the 0.30 s between the hits, FX-CLASH's residue stays at K and does not follow either fist; the haymaker's wind-up reads at his right shoulder, a separate centre from K. Neither the mane nor a caped foe may hide his right arm during 9.05–9.30. Review an animation-only pass of frames 543–558 first, then with reduced secondary effects.
- **Check:** QA-VFX-08, QA-VIS-02

### L02-0095 · FX-ROAR, FX-LAUNCH
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - separating a projectile from its launching pose.md`
- **Gist:** A projectile reads as emitted when early proximity shows ownership and growing space shows travel, with no positional jump at the handoff from local to independent.
- **Verdict:** REFERENCE
- **Applies to:** FX-ROAR, FX-LAUNCH; C4 §4.5, §4.12; BeastFX324
- **How:** No projectiles here, but the handoff rule informs two rows: the FX-ROAR ground ring is born at his feet and then travels outward on its own, and the torn rocks leave the sand beside his soles at 6.20 before rising on their own τ tracks. In both, the effect's centre must be continuous across the switch from body-relative to world placement, checked from the shot lens and C8's side camera.
- **Check:** QA-VFX-08, QA-VIS-03

### L02-0096 · FX-LAND1, FX-CLASH, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Fate - transferring attention from the vertical column to the hands.md`
- **Gist:** Attention can move to the next action while a low, dim residue of the previous event remains; reduced height and brightness mark it as aftermath.
- **Verdict:** APPLIED
- **Applies to:** B1, B5, B6; FX-LAND1, FX-CLASH, FX-BOOM, FX-CRASH; C4 §1.6 (phases)
- **How:** Residue rule for C4's phases: after FX-LAND1 (1.43) the sand settles low by the 2.25 head snap, so the look up is the new event; FX-CLASH's ring is gone and only low dust hangs at K when the haymaker fires; at 10.20 the dome is already thinning and lower than the fresh crater burst at X. Residue never stays as bright or as tall as a new event.
- **Check:** QA-VIS-01, QA-VFX-04

### L02-0097 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\INDEX.md`
- **Gist:** Index of sixteen motion studies over four dense intervals (Dr. Fate, Still Here, The Hex, The Call) with exact seek positions and timing limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and sampling record; the studies are L02-0093…0096 and L02-0098…0109.
- **Check:** —

### L02-0098 · FX-ROAR
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - a hand gesture can own an effect that starts at the ground.md`
- **Gist:** The performer can own an effect whose visible origin is elsewhere (the ground); intent, origin and affected region are separate things to stage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. Its application here (the roar's intent at the head, origin at the ground ring under his feet, effect travelling outward) is already carried by L02-0044.
- **Check:** —

### L02-0099 · S05, S06 (receiver cuts)
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - locating the encounter across the receiver cut.md`
- **Gist:** On a cut to the receiver, show the body and target limb first, then the incoming connection, then the local result.
- **Verdict:** APPLIED
- **Applies to:** S05 (8.75), S06 (9.55–10.20); K-05, K-07; FX-CLASH, FX-CRASH; C1 §3
- **How:** S05 opens at 8.75 with both full bodies and both fists readable 0.25 s before K-05, so the meeting point is located before the contact. S06 frames X near picture centre from 9.55, so the crash site is known before the foe arrives at 10.20; the crater burst is the local result and the dome is already fading. Neither shot introduces the receiver at the contact frame.
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0100 · K-06, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - preserving the receiving pose while purple detail changes scale.md`
- **Gist:** Keep the effect's densest detail local and off the face so the receiver's pose, a costume accent and the contact region stay separable.
- **Verdict:** APPLIED
- **Applies to:** K-06; S05; FX-BOOM, FX-CLASH; TG_HIT; C4 §4.9
- **How:** FX-BOOM's flare sits on the chest contact and spreads along the blow direction (screen right and down), keeping the foe's head above it readable at frames 558–562. Test with the face masked (does the hit still read on the body?) and with the contact masked (how much does the effect carry?). The costume's own accents (Thragg's collar, a hero emblem) must stay visible next to the flare.
- **Check:** QA-VFX-06, QA-VIS-02

### L02-0101 · FX-DIVE
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\Still Here - tracking the open curve before the ribbon straightens.md`
- **Gist:** A travelling ribbon reads through a succession of distinct screen silhouettes with internal gaps; test it from a fixed camera and edge-on before adding detail.
- **Verdict:** REFERENCE
- **Applies to:** FX-DIVE; S02, S03; C4 §4.6
- **How:** Informs FX-DIVE's sheared-air streaks (Beams or Trails on the diving foe): they keep gaps between strands rather than one solid sheet, and C4 checks them from S02's lens, S03's wide and an edge-on side view so they neither collapse to a line nor flip their face toward the camera.
- **Check:** QA-VIS-01

### L02-0102 · B2, B3, TG_DIVE, FX-DIVE
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - aligning the recovered body with the flight envelope.md`
- **Gist:** In flight, pose and energy envelope agree on direction; the brightest part never hides the lead anatomy, and a fixed camera still reads motion.
- **Verdict:** APPLIED
- **Applies to:** B2–B4; TG_DIVE, BB_VAULT, BB_RISE_PUNCH; FX-DIVE, FX-VAULT; C3 §2.2, C4 §4.1, §4.6
- **How:** TG_DIVE leads with the right fist and head on the Apex → K diagonal, with legs and cape trailing; FX-DIVE's streaks taper behind him and are faintest at the fist so the fist reads. Battle Beast's vault and rise follow the same rule (sand and wind stream off behind him). S03's fixed end lens (5.95–6.60) is the fixed-camera test: the dive must still read as fast there without shake.
- **Check:** QA-ANI-14, QA-VIS-01

### L02-0103 · B3, FX-LAUNCH, S03
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - maintaining a launch location before the large flare.md`
- **Gist:** Before a launch flare grows, give the event a ground location and scale reference in a view where a compact cue precedes expansion.
- **Verdict:** APPLIED
- **Applies to:** B3; S03 (fixed end lens 5.95–6.60); L (0, 0, 16); K-04; FX-LAUNCH; C1 §4.2, C4 §4.5
- **How:** S03's fixed wide puts L on the floor at v ≈ 0.85 with the gate, columns and the future crater as references while he brakes and loads (5.85–6.20). FX-LAUNCH starts compact (a sand puff ringing his soles at 6.20), then expands into heaved slabs and torn rocks rising with him. It never fills the frame before the launch point has read, and it stays attached to the ground, not to his body.
- **Check:** QA-VFX-08, QA-CAM-05, QA-VIS-01

### L02-0104 · S04, K-05, K-06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - treating the bright smear as a bounded readability gap.md`
- **Gist:** A brief bright abstraction may keep direction while losing anatomy; it must be bounded, restore a recognizable pose immediately and never hide a meaningful contact.
- **Verdict:** REFERENCE
- **Applies to:** S04, S05; FX-CLASH, FX-BOOM; flashes at 9.00 and 9.30
- **How:** Confirms our stance: the cut has no abstracting smear. The only bright frames are the two latched flashes, each two frames at transparency ≥ 0.75, so both bodies stay recognizable through K-05 and K-06. S04's slow motion keeps anatomy fully readable; nothing is blurred to hide the bodies.
- **Check:** QA-VFX-02, QA-VFX-06

### L02-0105 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Call - using eye exposure without flooding the close-up.md`
- **Gist:** A small eye glow can signal intent in a close-up if it stays bounded by readable facial landmarks instead of a full-face aura.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX. No eye glow is planned; the only eye effect available, 281 RageEyes, is a mesh effect excluded by brief §4.2, and the S08b roar keeps his face clear.
- **Check:** —

### L02-0106 · FX-ROAR, B8
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - coordinating finger closure with the energy phase change.md`
- **Gist:** Tie an energy phase change to the performer's strongest silhouette change (open hand to fist) so the release looks chosen, not timer-driven.
- **Verdict:** APPLIED
- **Applies to:** B8; S08b; BB_ROAR; FX-ROAR; C2 §4.7, C4 §4.12
- **How:** FX-ROAR's ground ring fires on his strongest silhouette change at 13.30: inhale finished, chest up, head back, arms swept back and fists clenched in the same frames. C4 tests three offsets (ring 2 frames before, on, 2 frames after the pose change) and keeps the one where the roar reads as his decision. The same rule ties FX-LAUNCH to toe-off at 6.20.
- **Check:** QA-VIS-01, QA-ANI-09

### L02-0107 · S06, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - distributing a response without losing the foreground gesture.md`
- **Gist:** A distributed response reads when each local reaction belongs to an object at its own depth, while the foreground gesture stays a compact, unblocked shape.
- **Verdict:** APPLIED
- **Applies to:** B6; S06; FX-BOOM, FX-PILLAR; C4 §4.9, §5.4
- **How:** In S06 the boom's spread is local reactions at known objects (sand peeling off the SE, SW and NE column tops, the PillarCrack splitting, banners whipping) at their own depths and times, not one screen overlay. The foe's streak to X and Battle Beast's recoil arc stay clear of them. The nearest reaction (PillarCrack, lower-left foreground) must not cover X; distant ones are not brighter to compensate.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0108 · FX-BOOM, FX-SETTLE, lifecycle
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - ending the hand glow before all aftermath disappears.md`
- **Gist:** End the primary glow first, let restrained local residue finish without implying a hazard, and never revive an old glow on interruption.
- **Verdict:** APPLIED
- **Applies to:** B5–B9; FX-CLASH, FX-BOOM, FX-CRASH, FX-SETTLE; C4 §1.6, §4.13; BeastFX324 teardown
- **How:** Decay order: the K-06 flare and FX light die within about 0.2 s; the dome's dust thins through S06 and S07; crater dust settles by the roar; FX-SETTLE motes and haze carry S09 and stop at the 17.50 cover. An interrupt at any phase destroys everything; no glow is re-emitted by a late update.
- **Check:** QA-LIF-03, QA-VFX-05

### L02-0109 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene motion studies\The Hex - rotating from a reaching hand into a readable palm.md`
- **Gist:** A spell hand becomes readable as a surface (palm angle, finger separation, thumb gap) before the energy fills its centre.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Finger and palm articulation for casters; Battle Beast's R6 block hands have no fingers and he casts nothing.
- **Check:** —

## 01 Cutscenes\Cinematic Atlas\Cutscene performance exercises

### L02-0110 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - choreograph ensemble arrivals with a shared destination.md`
- **Gist:** Exercise comparing synchronized and staggered arrivals of three stand-ins toward one destination, with trail decay and settlement checks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Ensemble arrivals for the Green Lantern Corps; this cut has two actors and no group arrival.
- **Check:** —

### L02-0111 · B2, B3, K-03, FX-DIVE
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - distinguish speed through spacing instead of camera noise.md`
- **Gist:** Show speed through position spacing on a readable route between known points, with equal-time diagnostic markers, rather than shake, cuts or longer trails.
- **Verdict:** APPLIED
- **Applies to:** B2, B3, B5; the sprint (3.40–5.85), the dive (Apex → K), the launch; C2 §4.3, C3 §2.2, C4 §4.6
- **How:** Speed comes from spacing: the dive accelerates from 0 to about 40 studs/s along Apex → K and the sprint holds about 26 studs/s, both verified with equal-τ dots on an overhead plot before effects. FX-DIVE Trail lifetimes stay fixed, so the streak lengthens with real speed. Nothing slows between 8.75 and the K-05 contact at 9.00. Proposal for C8: add the equal-τ spacing plot of the dive to the evidence pack.
- **Check:** QA-ANI-14, QA-FPS-01, QA-CAM-08

### L02-0112 · B2, S02, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - make a held pose progress without idle ornament.md`
- **Gist:** A hold should progress through one deliberate adjustment toward its point of attention, not continuous ornament, random breathing or camera drift.
- **Verdict:** APPLIED
- **Applies to:** B2 (apex hold 2.60–3.00), B4 (splash hold 8.10–8.40), B1 (head snap); TG_APEX; C3 §2.3, C2 §5
- **How:** The apex hold has one deliberate change: the foe's head turns down toward Battle Beast, then the tip-over commits; breathing stays within the 2° noise cap and S02 has no shake or orbit. The splash hold progresses only through the bodies' slowed drawing-back (his right arm cocking further) while the lens is static. Review both without effects and confirm a reviewer can name the recognition and commitment moments.
- **Check:** QA-VIS-01, QA-ANI-19

### L02-0113 · K-06, S05, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - make the last bright frame leave a readable result.md`
- **Gist:** Split a climax effect into core, outer shape and residue and choose the order they clear so the result pose and location read through the decay.
- **Verdict:** APPLIED
- **Applies to:** K-06; B5, B6; S05, S06; FX-BOOM; C4 §4.9, §3.5
- **How:** FX-BOOM clears core first (flare gone by about 9.45), then the double ring expands out of frame, then the low dust residue, so the foe's launched silhouette reads from about 9.40 and X reads by 10.20. Visibility checkpoints logged per capture: foe body clear, destination X clear, S06 lens settled. Test against the bright sky behind S05 and the darker floor in S06.
- **Check:** QA-VFX-02, QA-VIS-02

### L02-0114 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - preserve a hand silhouette while energy changes ownership.md`
- **Gist:** Exercise for showing when hand-owned energy becomes independent: a hand-following phase, a release at the evaluated origin, and a visible diagnostic marker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. The ownership-handoff rule and its no-jump origin check are carried by L02-0044 and L02-0095.
- **Check:** —

### L02-0115 · τ map, retiming
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - preserve contact while compressing a cinematic beat.md`
- **Gist:** Shorten a beat by removing time from its least informative interval, keep the landmarks (commitment, contact, result) and rebuild every derived cue from the new marks.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 (rate map), §8.3; C7 §2.3, §6.4; BeastData324 events
- **How:** The τ map is exactly this kind of monotonic piecewise mapping, and its landmarks are locked (launch 6.20, K-05 9.00, K-06 9.30). If C2 or C3 retime body data inside an F± window, every derived cue (FX rows, audio, flashes, shake) is regenerated from the event names in C7's conversion table, never left at the old timestamp. A before/after cue table goes in the build log for each retime.
- **Check:** QA-FPS-02, QA-CON-02, QA-AUD-04

### L02-0116 · mane, caped foe
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - separate cape follow-through from the performers decision.md`
- **Gist:** Key secondary appendages with one delay, one overshoot and a settle that strengthen the final silhouette; keep noise local and seeded.
- **Verdict:** APPLIED
- **Applies to:** Battle Beast's mane; a caped foe; BB_ROAR, BB_STAND_RIM, TG_DIVE, TG_DOWN; C2 §7, C3 §1.1
- **How:** The mane is authored as follow-through: after the landing (1.43), the head snap (2.25) and the roar (13.30) it lags, overshoots once and settles, without covering his face or the roaring mouth. In S09 the wind moves it with a fixed seed within the 2° noise cap. A caped foe's cape is the double's own accessory and must not cover the K-05 fist or the chest at K-06.
- **Check:** QA-ANI-16, QA-VIS-03

### L02-0117 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Cutscene performance exercises\Exercise - stage a dragon head turn before adding its luminous body.md`
- **Gist:** Exercise for the Green Lantern dragon: stage the head-neck turn and gaze toward a target with a human scale reference before adding glow.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Green Lantern dragon finale; no creature in this cut.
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
- **Gist:** A tolerance must state what it accepts and rejects, keep raw values beside pass/fail, justify loosening, and be proven by a negative control.
- **Verdict:** APPLIED
- **Applies to:** C8 §3 (pass columns), §6 (controls), §9; QA324; 06 Build log
- **How:** Every QA324 probe reports the measured maximum and where it happened next to its threshold (for example QA-ANI-05: largest plant drift per frame and total, against 0.05 and 0.10; QA-FPS-02: worst dτ/dt error against 10⁻³). A threshold changed after a run is logged with the measured value and the reason. Each probe has a negative control of known size (a 0.02 offset must read as about 0.02).
- **Check:** QA-ANI-05, QA-ANI-10, QA-FPS-02

### L02-0120 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Artifacts\README.md`
- **Gist:** Reproduction notes for the dense-bake Blender experiment: retained failures, adjusted bound, targeted verification and review scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Artifact README for an offline Blender experiment; its lessons are ledgered in L02-0119, L02-0121 and L02-0123…0127.
- **Check:** —

### L02-0121 · Phase C repair briefs
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Give an AI animation assistant a failure case before a quality adjective.md`
- **Gist:** Ask an AI animator to fix a named defect at a named frame with preserved intent and evidence, forbidding camera, stretching or precision tricks.
- **Verdict:** APPLIED
- **Applies to:** C8 §7.4 (defect log); 06 Build log; Phase C agents' fix briefs
- **How:** Every Phase C fix request names the failing frame and probe (for example "τ 7.0875, frame 540: foe fist tip 0.34 from Battle Beast's fist box at sF 1.6, QA-ANI-10"), what must be preserved (K-05 time, both root paths, the S05 lens), and the evidence of the fix (the probe row plus a side-camera still). Forbidden: moving the lens, stretching R6 parts, loosening a tolerance, or covering it with the flash.
- **Check:** QA-ANI-10, QA-VIS-02

### L02-0122 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\INDEX.md`
- **Gist:** Index of seven dense-bake studies comparing four bake densities and two Euler-conversion methods, plus MaskedMimic source notes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; each study has its own entry (L02-0119, L02-0121, L02-0123…0127).
- **Check:** —

### L02-0123 · K-05, K-06, S04b
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Judge bake error in both scene space and the shot camera.md`
- **Gist:** Report errors both in scene units and projected through the actual shot camera; they answer different questions and their worst cases can differ.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; S04b (if kept), S05; C8 §5.5–5.6; QA324
- **How:** QA-ANI-10 measures contacts in studs in arena space; C8 adds the projected gap in the shot camera at the contact frame. The two differ most in S04b, where a 0.5-stud fist gap fills a close profile, so a contact passing at 0.2 studs may still show a visible sliver there. Proposal for C8: report both numbers for K-05 at frames 504–540 and the K-06 frame.
- **Check:** QA-ANI-10, QA-CAM-05

### L02-0124 · K-06 (scale ceiling)
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\MaskedMimic - inspect constrained motion without confusing it with directed acting.md`
- **Gist:** Sampled demos of a constraint-driven physics controller; a reached target is an input to the acting choice, and a deliberately unreachable request is a useful test.
- **Verdict:** REFERENCE
- **Applies to:** C3 §5.5 (known ceiling 2.3–2.65), §5.6; C8 §5.16
- **How:** No generated motion is used. One check transfers: include a deliberately unreachable case. Targets at sF 2.3 and 2.65 are expected to miss K-06 with R6 reach; C8's per-scale matrix reports them as known failures rather than letting the solver stretch limbs or snap roots to fake contact.
- **Check:** QA-ANI-10, QA-ANI-01

### L02-0125 · S04 slow motion, poses
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\More animation keys can amplify a rotation discontinuity.md`
- **Gist:** Denser sampling can expose or amplify a rotation-representation flip between keys; fix representation continuity first, then densify, and keep the failing time as a regression case.
- **Verdict:** APPLIED
- **Applies to:** B4 (S04, rate 0.1); BeastChoreography324 pose interpolation and clip decode; C7 §2.3; C8 §5.2–5.4
- **How:** The slow window is a dense-sampling case: at rate 0.1 each τ-frame is seen across ten real frames, so any key pair interpolated through the long way round shows as a slow visible twist. C7's composer copy keeps 323's quaternion hemisphere check on decoded clip keys and authored poses (flip q when dot < 0 before slerp). C8's τ-paced strip over 6.40–8.75 and the T240 checks are the regression net.
- **Check:** QA-ANI-19, QA-ANI-16, QA-ANI-01

### L02-0126 · K-05, K-06, build order
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Plan an expressive reach after the contact math is stable.md`
- **Gist:** Once contact geometry is stable, give the reach an intention (what is noticed, when the decision changes, what leads) before secondary motion.
- **Verdict:** APPLIED
- **Applies to:** B4, B5; BB_RISE_PUNCH, BB_HAYMAKER; brief §9.9 step 3; C2 §4.4–4.5
- **How:** Order of work: C3's solver lands K-05 and K-06 at every scale first (effects off), then the acting pass. In the rise, his eyes and head lock on the foe before the right arm cocks; in the haymaker the hips and chest lead and the fist follows. Airborne, support comes from torso twist against the left-arm recoil, not planted feet. The bake checks are rerun after the acting pass because changed curves can create new interpolation problems.
- **Check:** QA-ANI-09, QA-ANI-10, QA-ANI-16

### L02-0127 · C8 sampling
- **Path:** `02 R6 Animation\Cinematic Atlas\Dense motion bake lab\Random animation probes can miss a known brief failure.md`
- **Gist:** Random or regular probes can miss a narrow failure; combine broad sampling with event-driven probes and keep known failures as a permanent regression set.
- **Verdict:** APPLIED
- **Applies to:** C8 §2.2 (three grids), §5.2 (T240 around events), QA-FPS-03; QA324
- **How:** C8's grids already put T240 samples in ±0.1 τ around every event, hold and ramp breakpoint. Proposal for C8: a named regression list run every build: the ramp breakpoints (6.40, 6.60, 8.50, 8.75), both hold edges (9.00/9.05, 9.30/9.3667), launch 6.20, crash 10.20 and the cut frames. The 600-time random pass (QA-FPS-03) must report whether it visited the previous worst time.
- **Check:** QA-FPS-03, QA-ANI-01, QA-ANI-19

## 02 R6 Animation\Cinematic Atlas\Intent and performance lab

### L02-0128 · B2 apex hold, B3 load
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\A hesitation needs a visible change in commitment.md`
- **Gist:** A pause can read as doubt, waiting or missing animation; write the rival readings and revise one cue so the change in commitment becomes spatially visible.
- **Verdict:** APPLIED
- **Applies to:** B2 (TG_APEX hold 2.60–3.00, tip-over 3.00–3.40), B3 (load 5.85–6.20); C3 §2.3, C2 §4.3
- **How:** Rival readings of the apex hold: chosen stillness (wanted), a frozen double, a stuck bot. The visible change of commitment is the tip-over: shoulders drop forward and the lead fist comes up before the root accelerates. Battle Beast's load (5.85–6.20) must read as compression for the jump, not a stop: hips sink and arms swing back continuously. If review reads either as a freeze, change one cue (the depth of the shoulder drop or of the crouch) and keep both versions.
- **Check:** QA-VIS-01, QA-ANI-08

### L02-0129 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Artifacts\README.md`
- **Gist:** Reproduction notes for the four saved intent-lab Blender scenes, with check counts and four preserved subframe join failures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Artifact README for an offline Blender experiment; its lessons are in L02-0128, L02-0131 and L02-0133…0137.
- **Check:** —

### L02-0130 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Contact validity does not prove an interaction performance.md`
- **Gist:** A surface witness can prove a narrow contact relation, but support, force cues and readable cause and consequence are separate acceptance questions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. Its three-layer acceptance (surfaces, body support, camera and timing) is carried for K-05/K-06 by L02-0008 and L02-0036.
- **Check:** —

### L02-0131 · B8 roar, K-06
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Direct three intentions before polishing the same reach.md`
- **Gist:** Block the same event with three different intentions before polishing, keeping object, camera and start pose fixed, and label intentions as direction rather than evidence.
- **Verdict:** APPLIED
- **Applies to:** B8; BB_ROAR, BB_STAND_RIM; S08a, S08b; C2 §4.7
- **How:** Proposal for C2: block the rim beat in three intentions with S08b's lens, timing and start pose fixed: respect (head bows to the foe, then a roar to the sky), rage (chest forward, roar down at the foe), triumph (arms wide, roar up). The brief's reading is respect then triumph; the blocking proves which one reads without effects. A roar down at the foe is rejected in advance if it reads as gloating.
- **Check:** QA-VIS-01

### L02-0132 · lifecycle, report
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Gate a cinematic handoff by evidence and control ownership.md`
- **Gist:** A cinematic needs an entry contract and an exit contract (success, cancellation, interruption) for camera, motion and opponent state, with executed and planned checks labelled apart.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; UltimateConfig101 (`BattleBeast324` kill switch); UltimateClient101; C7 §5, §8.6; C8 §8–10 (Play checklist, report)
- **How:** Entry: the server payload, participants only, kill switch on, readiness hold ≤ 1.00 s, stand-ins if assets are missing. Exit: success restores under black at 17.80; interrupt restores at any t; foreign lease leaves the camera alone. The final report's TESTED line separates what ran statically, in Edit and in Play from what is still planned; nothing Edit-only is reported as Play-verified.
- **Check:** QA-LIF-01, QA-LIF-03, QA-LIF-05, QA-LIF-07

### L02-0133 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\INDEX.md`
- **Gist:** Index of eight intent-and-performance studies built on executed Blender blocking with one controlled revision.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0128, L02-0130…0132 and L02-0134…0137.
- **Check:** —

### L02-0134 · harness, the mace
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Inspect the saved performance between its authored poses.md`
- **Gist:** Check what the saved animation actually evaluates to between authored poses, from a fresh process, rather than rereading the intended targets.
- **Verdict:** APPLIED
- **Applies to:** QA324 probes; BeastUltPreview324; the detached mace; C8 §5, §4.3
- **How:** QA324 measures the doubles' real part CFrames after the composer's pose is applied (Motor6D results), at off-grid times as well as on the grid, not the spec's target values. R6 joints cannot open, but two things here can drift between samples: the detached mace parts (they must stay welded as one rigid prop after 1.80) and effect carriers that follow bodies. Both get a subframe check.
- **Check:** QA-ANI-05, QA-FPS-03, QA-VFX-08

### L02-0135 · B6–B9
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Preserve the body after a cinematic decision.md`
- **Gist:** After the climax the body must keep explaining the decision; endpoints follow the next story beat, and aftermath effects reinforce rather than contradict it.
- **Verdict:** APPLIED
- **Applies to:** B5–B9; BB_HAYMAKER follow-through, recoil, BB_FERAL_LAND, BB_STAND_RIM; TG_DOWN; C2 §4.6–4.8
- **How:** After K-06 his body keeps telling it: the haymaker follows through, then a recoil arc falls to L2 (not a return to neutral); he lands heavy and rises; the walk, the look down and the roar consume the decision. The foe's endpoint is TG_DOWN in the crater with a weak stir, not a reset. Each beat has its own length; nothing waits in a shared idle. Dust keeps moving away from X, never back toward the bodies.
- **Check:** QA-VIS-01, QA-ANI-14

### L02-0136 · Phase C prompts
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Prompt an AI animator with causes and competing reads.md`
- **Gist:** Brief an AI animator with the event, intention, stimulus, camera and the two or three competing readings, and require three evidence classes in the handoff.
- **Verdict:** APPLIED
- **Applies to:** Phase C animation briefs (C2, C3 owners); 06 Build log; C8 §10 report
- **How:** Each Phase C animation brief names the event and its rivals. K-05: intended "equal force, neither yields", rivals "Battle Beast is blocked" and "fists miss". K-06: intended "decisive blow", rival "a second identical punch". The roar: intended "triumph after respect", rival "gloating". The handoff separates authoring checks, saved-artifact probe results and what the reviewer saw, and states its boundary (offline, Edit, Play).
- **Check:** QA-VIS-01, QA-VIS-02

### L02-0137 · S01, S08a, S09 gaze
- **Path:** `02 R6 Animation\Cinematic Atlas\Intent and performance lab\Separate authored gaze from audience attention.md`
- **Gist:** An aimed head is not audience attention; judge gaze through the shot camera, give it a visible cause, and use head and torso.
- **Verdict:** APPLIED
- **Applies to:** BB_LOOKUP (2.25), S08a look down, S09 head turn; `look` constraints; C1 §3, C2 §4.2, §4.7
- **How:** His look-ups and look-downs are judged in the delivery lens, not by the look target's coordinates. At 2.25 the cause is off-screen, so the head and chest tilt must be large enough to read and S02 supplies the answer. In S08a the foe is visible in the foreground when he looks down. In S09 the head turn to the sun is capped at 35° so it reads as a turn, not the back of the mane. No blinks or eye glow are authored.
- **Check:** QA-VIS-01, QA-CAM-05

## 01 Cutscenes\Cinematic Atlas\Performance cinematography studies

### L02-0138 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\INDEX.md`
- **Gist:** Index of six Sacrifice performance studies with source identity, 177 sampled positions and the application boundary.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and evidence accounting; the six studies are L02-0139…0144.
- **Check:** —

### L02-0139 · K-01, the mace grip
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - making a helping grip readable before the body rises.md`
- **Gist:** Define the grip geometry (hand, surface, elbow, torso distance) before the body rises; check closure, hold and separation from a side view.
- **Verdict:** APPLIED
- **Applies to:** B1; K-01, K-02a; the mace; `hand` constraint in actors.beast; C2 §6.1–6.3, C7 §2.9
- **How:** The mace grip is declared as geometry: his right fist closed around the handle at `MaceGrip135F`, elbow behind and outside the shaft, as he rises from the three-point landing (1.43–1.75). Three side-camera checks: before the rise (frame 102), during the hold while the torso lifts (105), and at separation (108–111), where the fist opens and withdraws upward without the handle passing through the forearm.
- **Check:** QA-ANI-12, QA-ANI-05, QA-VIS-02

### L02-0140 · K-01↔K-08, S04↔S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - repeating a hand gesture with a changed outcome.md`
- **Gist:** A gesture repeated later with one preserved feature and one changed feature lets the second image report what happened.
- **Verdict:** APPLIED
- **Applies to:** K-01 and K-08 (two three-point landings); S04 splash and S09 final image; BB_LOOKUP and BB_ROAR; C1 §4.5, C2 §4.1, §4.6
- **How:** Three rhymes: the 1.43 landing on the mace head returns at 10.70 as a bare-palm feral landing (same three-point shape, now weaponless and the victor); the S04 diagonal (rival above, sun between) returns inverted in S09 (sun up-left, winner standing, rival low); the 2.25 look up at the rival returns as the 13.30 roar to the sky. Proposal for C1: give S07's landing a low lens and a body size close to S01's landing so the rhyme reads.
- **Check:** QA-VIS-01

### L02-0141 · masked foes, B8
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - sharing performance between a masked face and a mechanical hand.md`
- **Gist:** When a face is masked, list the channels still available (head angle, chin, shoulders, a hand) and let one deliberate hand change carry the thought.
- **Verdict:** APPLIED
- **Applies to:** Battle Beast (lion head, R6 face); masked or helmeted targets; BB_ROAR, TG_APEX, TG_HIT; C2 §3, C3 §1.1
- **How:** His available channels are head and chin, shoulders, fists and mane; the decisive hand change is the fists clenching as the roar begins, framed in S08b with his face clear. For masked targets (helmets, cowls) TG_APEX carries authority through chin-down and still shoulders, and TG_HIT through the head whip and guard collapse, so no reaction depends on a mouth.
- **Check:** QA-VIS-01

### L02-0142 · S02, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - staggering attention between characters inside one composition.md`
- **Gist:** Two characters sharing a frame should not react in synchrony; order their attention changes by priority and reveal what they are looking at.
- **Verdict:** APPLIED
- **Applies to:** B2, B4; S02, S04; TG_APEX, TG_DIVE, BB_RISE_PUNCH; C2 §5, C3 §2.4
- **How:** The two bodies never mirror. In S02 the foe has already found Battle Beast and only turns his head; in S04 their coils are staggered: the foe's lead fist is already forward while Battle Beast is still drawing his right arm back, so the splash shows two different decisions, not a symmetrical pose. C2 and C3 offset their slow-motion keys so no joint pair moves in lockstep across 6.40–8.75.
- **Check:** QA-CAM-10, QA-VIS-03

### L02-0143 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - turning a reaction into an act of physical support.md`
- **Gist:** A reaction becomes consequential when it turns into a specific supporting action (a hand behind a falling head), authored as one two-actor spatial problem.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A supporting catch between allies; this cut has no act of support, and its two-actor contact rules are carried by L02-0036 and L02-0062.
- **Check:** —

### L02-0144 · S08a, S08b, S09
- **Path:** `01 Cutscenes\Cinematic Atlas\Performance cinematography studies\Sacrifice - using empty space and a closer view to make aftermath readable.md`
- **Gist:** A wide aftermath with useful empty space restores orientation; a closer view earns its place only by adding new information, and resting bodies must not drift.
- **Verdict:** APPLIED
- **Applies to:** B8, B9; S08a, S08b, S09; TG_DOWN; FX-SETTLE; K-07, K-12; C1 §3, C4 §4.13
- **How:** S08a gives the aftermath geography (winner walking in, the foe below him in the crater), S08b adds the one new fact (the roar), and S09 returns to a wide where sparse FX-SETTLE motes, not a cloud, leave the two bodies as the dominant shapes. The lying foe keeps a constant resting height from 10.20 to 18.00 apart from the 15.50 stir. Check the S09 still at phone scale: his supporting arm and the foe's limbs must read apart.
- **Check:** QA-ANI-05, QA-ANI-07, QA-VIS-01

## 02 R6 Animation\Cinematic Atlas\Procedural motion lab

### L02-0145 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\A geometry-only correction opens dark gaps between energy strands.md`
- **Gist:** A controlled Blender correction offsets two satellite mesh ribbons to open dark gaps between three energy strands, holding timing and widths fixed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX. Mesh-ribbon construction is not used (owner rule 2026-10-17, brief §1.2-4); its negative-space lesson for strands is carried by L02-0101.
- **Check:** —

### L02-0146 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\A rendered ribbon is evidence of construction rather than production readiness.md`
- **Gist:** An offline rendered ribbon proves only that a script built it; art direction, authoring, runtime representation and performance are separate decisions.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. An offline Blender mesh-ribbon experiment; the cut's effects are Roblox non-mesh emitters typed into BeastFX324, and its honesty rule is already carried by L02-0132.
- **Check:** —

### L02-0147 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\An isolated Blender experiment that produces inspectable evidence.md`
- **Gist:** Records a headless Blender 4.4.3 run that built and rendered three timing variants of a procedural ribbon, with a fresh-process reconstruction check.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER. Offline Blender fixture for a mesh ribbon; no Blender interchange is planned for this cut's effects.
- **Check:** —

### L02-0148 · FX-DIVE, FX-CLASH, cleanup
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Clean endings can pass while contact storytelling remains incomplete.md`
- **Gist:** An effect can end cleanly and still lack an arrival; author contact separately from disappearance, and check both the empty ending and the visible arrival.
- **Verdict:** APPLIED
- **Applies to:** FX-DIVE, FX-CLASH, FX-LAUNCH; K-05; BeastFX324 teardown; C4 §4.6, §4.8
- **How:** FX-DIVE does not simply fade out as the foe reaches K: its arrival is FX-CLASH at τ 7.0875, a separate authored event, and the streaks dissipate only after the K-05 hold. Every row also has a clean-ending check: zero emission and no carriers left at its stop time and after Destroy. Frame-rate agreement is checked at shared absolute times (30/60/144 Hz), which proves agreement only at those times.
- **Check:** QA-VFX-05, QA-VFX-08, QA-FPS-01

### L02-0149 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\INDEX.md`
- **Gist:** Index of the procedural ribbon lab: three timing variants, one fresh-process repeat and a two-frame geometry correction, with artifacts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation for an offline Blender lab; its studies are L02-0145…0148, L02-0150 and L02-0151.
- **Check:** —

### L02-0150 · FX-LAUNCH props
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Stable ribbon identities survive insertion and fresh-process reconstruction.md`
- **Gist:** Key procedural variation to named identities plus a versioned seed, so adding one element does not reshape the others, and endpoints stay exact.
- **Verdict:** APPLIED
- **Applies to:** FX-LAUNCH (torn rocks, heaved slabs), FX-PILLAR, FX-CRASH props; `props` and prop tracks in BeastData324; C4 §5.2–5.4, C7 §4.2
- **How:** Each torn rock and slab has a named id (for example `rock07`) and its trajectory variation is derived from that id and a fixed spec seed, never from list order, so C4 can add or remove a rock without moving the others or breaking the S04 composition around the pair. Each rock's start pose equals its rest pose in the sand exactly. Two runs give identical prop positions.
- **Check:** QA-LIF-04, QA-FPS-03, QA-VIS-03

### L02-0151 · S04 arc, dive, S09 push
- **Path:** `02 R6 Animation\Cinematic Atlas\Procedural motion lab\Timing variants reveal the difference between parameter speed and spatial speed.md`
- **Gist:** Even progression along a path parameter is not constant spatial speed on a curve; measure distance per second and choose the speed law deliberately.
- **Verdict:** APPLIED
- **Applies to:** S04 (orbit 6.60–8.10), S09 (push-out), the dive Apex → K; C1 §3, C3 §2.2; QA-CAM-03
- **How:** Speeds are judged in studs per frame, not eased parameter: C1 reports S04's arc at 0.88 studs/frame at its fastest (6.617) and the S09 push starting at 2.4 studs/s; QA-CAM-03 measures the evaluated lens, so a radius-and-height change in the orbit cannot hide a spike. C3's dive profile is specified as speed against distance (about 0 → 40 studs/s), so the curved path does not change the intended acceleration.
- **Check:** QA-CAM-03, QA-CAM-11, QA-ANI-14

## 01 Cutscenes\Cinematic Atlas\Showcase staging studies

### L02-0152 · S04b, S08b
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - placing a weapon and a face in the same dramatic question.md`
- **Gist:** A face close-up stays connected to the action when a piece of the threat shares the frame and the eyeline points at something authored.
- **Verdict:** REFERENCE
- **Applies to:** S04b (optional fists close-up), S08b; C1 §3
- **How:** Informs C1's optional S04b: if kept, it frames the two fists with at least the foe's head or Battle Beast's eyeline in frame, so the close-up still asks "who gives way?" rather than showing two hands alone. S08b deliberately omits the foe because S08a has just placed him; his eyeline goes to the sky, a clear authored target.
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0153 · S06→S07, B6–B7
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - restoring the duel after the spectacle occupies the screen.md`
- **Gist:** Design the first clear image after the spectacle: where both actors ended, who holds attention, and one consequence that points back at the action.
- **Verdict:** APPLIED
- **Applies to:** B6, B7; S06 (end 10.55), S07; FX-BOOM, FX-CRASH; C1 §3, C4 §4.9–4.10
- **How:** Viewed frames `Showcase staging studies/Frames/oJ09xdxzIJQ/targeted-1.jpg` (296–324 s): energy engulfs the frame at 320, then 324 is a quiet wide with the two fighters at opposite sides between columns. Our equivalent is S06's last second: dome thinning, the foe in the crater at X, Battle Beast falling toward L2, the columns as anchors; the crater and cracks are the one consequence. Proposal for C8: add an interrupt at 9.6 (just after the peak) to QA-LIF-03.
- **Check:** QA-VIS-01, QA-LIF-03

### L02-0154 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - separating several energy creatures inside one contested frame.md`
- **Gist:** Several bright creatures in one frame need distinct roles, readable head-to-body continuity and a deliberate occlusion allocation, checked in greyscale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE. Multi-creature construct staging; its role-per-layer and greyscale checks are carried for our flare, rings, dome and sun by L02-0019 and L02-0058.
- **Check:** —

### L02-0155 · S03, S04, S06
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Dragons - using architecture to survive an enormous change of effect scale.md`
- **Gist:** Pick three recurring architectural anchors (floor, far side, vertical scale) that survive every change of camera size so actors and a giant effect share one place.
- **Verdict:** APPLIED
- **Applies to:** S03, S04, S05, S06, S09; the 281 set (columns, gate, arcade, PillarCrack); C1 §6 (backdrop audit)
- **How:** Viewed frames `oJ09xdxzIJQ/targeted-1.jpg` (304, 312, 324 s): columns and floorboards frame the huge effect and the duel at every scale. Our anchors: floor = the sand disc with L and X; far side = the gate and arcade; vertical = column tops and the PillarCrack. S04 (94 % sky) keeps the arcade along the bottom edge and column tops at the frame edges; S06 keeps all three. Overhead test: after the edit a reviewer places L, K, X and both actors on a plan.
- **Check:** QA-VIS-01, QA-CAM-05

### L02-0156 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\INDEX.md`
- **Gist:** Index of eight showcase staging studies from the Spider-Man 2 reveal and the Dragons short, with sources, hashes and timestamps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation and source accounting; the studies are L02-0152…0155 and L02-0157…0160.
- **Check:** —

### L02-0157 · K-06, FX-BOOM
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - giving a blue electrical burst a readable aftermath.md`
- **Gist:** An energy burst reads as localized charge, a bounded peak and a clear aftermath; brightest strands stay off the torso.
- **Verdict:** APPLIED
- **Applies to:** B5, B6; K-05, K-06; FX-CLASH, FX-BOOM; C4 §4.8–4.9, §6
- **How:** Viewed frames `Showcase staging studies/Frames/ZRhJT2nmvA4/targeted-1.jpg` (198–212 s): localized arcs at the hero (198), a peak that obscures the body (206), a clear room afterwards (212). We take the three phases but not the obscuring peak: FX-BOOM's brightest streaks run along the blow direction, away from both torsos, and the floor band reads by 10.20. The note's "build electricity as 3D mesh forms" is superseded by the owner's non-mesh rule (2026-10-17).
- **Check:** QA-VFX-01, QA-VFX-06, QA-VIS-02

### L02-0158 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - making a swing route legible against bridges and water.md`
- **Gist:** A swing route reads when line, anchor and body are authored together against broad, stable depth references such as water and bridge spans.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. Web-swing route staging; the broad-surface depth reference it relies on is carried for our open sky and floor by L02-0155.
- **Check:** —

### L02-0159 · S03, S05
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - preserving combat geography inside a narrow yard.md`
- **Gist:** In tight spaces keep a quiet surface behind the attacking limb, use contrasting planes for orientation, and shift the camera toward open space.
- **Verdict:** REFERENCE
- **Applies to:** S03 (over-the-shoulder opening), S05; C1 §3
- **How:** Our arena is open, so the yard problem only appears at S03's opening, where his right shoulder and mane fill the left third: the gate and the SE column give contrasting planes ahead. For S05, open sky is the quiet surface behind both fists, with the SW column top as the single anchor (C1 already places it).
- **Check:** QA-CAM-05, QA-VIS-01

### L02-0160 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Showcase staging studies\Spider-Man 2 - staging a rescue beneath a looming overhead mass.md`
- **Gist:** A rescue under an overhead hazard reads when the safe gap, the support limb and the protected person stay visible and separate at the decisive moment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO. A rescue under a falling object; this cut has no rescue or protected bystander.
- **Check:** —

## 02 R6 Animation\Cinematic Atlas\Support and contact lab

### L02-0161 · K-01–K-04, K-08–K-12
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\A planted foot is a spatial condition before it is a performance.md`
- **Gist:** A plant is first a spatial fact (surface, space, interval) measured on the real sole, then a performance; locked feet can create new defects.
- **Verdict:** APPLIED
- **Applies to:** K-01, K-02a, K-03, K-04, K-08, K-09…K-12; `plant` constraints; C3 §3.1, C8 §3.3 (plants, feet)
- **How:** Each plant row names the surface (the far face of the R6 leg, not its centre), the space (static arena A; the sand plane y 0, or the crater rim mesh after 10.20) and the interval in τ. QA-ANI-07 measures the actual sole height so a centred witness cannot hide a hovering foot. The roar stance (K-12) braces with a widened step rather than locking feet through a pose that over-bends the hips.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-08

### L02-0162 · C8 controls
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\A useful animation control must fail for the intended reason.md`
- **Gist:** A deliberate control must fail with a predicted, measurable symptom for the reason under test; accidental failures are recorded separately.
- **Verdict:** APPLIED
- **Applies to:** C8 §6 (known-good and known-bad controls); QA324
- **How:** Each known-bad control states its expected symptom and size: a plant carried with the root fails QA-ANI-05 by the root's travel; an out-of-reach K-06 witness fails QA-ANI-10 by the gap while limb lengths stay fixed; a τ-clocked S04 fails QA-CAM-11 because the orbit freezes with the bodies; a red keypoint fails QA-VFX-07. A control failing for a different reason invalidates the probe until explained.
- **Check:** QA-ANI-05, QA-ANI-10, QA-CAM-11, QA-VFX-07

### L02-0163 · K-intervals in τ
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\AI contact labels need a separate acceptance boundary.md`
- **Gist:** Machine-predicted contact labels need their own acceptance step, separate from geometric cleanup and performance review, and must be re-derived after any retiming.
- **Verdict:** REFERENCE
- **Applies to:** K-01…K-12 intervals; C3 §3.4; C8 §3.3
- **How:** Our contact intervals are authored, not inferred, but the retiming warning applies: the K windows are written in τ and checked on real-time frames, which works because no plant falls inside the slow window or a hold. If C2 or C3 moves a plant into 6.40–8.75, its per-frame tolerance must be re-derived per τ-frame (as QA-ANI-19 does for rotations), not reused per real frame.
- **Check:** QA-ANI-05, QA-ANI-19

### L02-0164 · K-01, K-05, K-06, FX origins
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Contact witnesses belong on surfaces rather than object centers.md`
- **Gist:** Put contact witnesses on the touching surfaces, in the receiver's local frame, and make flash, debris and camera emphasis refer to that same authored contact point.
- **Verdict:** APPLIED
- **Applies to:** K-01 (mace head on sand), K-05 (knuckle faces), K-06 (fist face on chest front face); FX-LAND1, FX-CLASH, FX-BOOM; C3 §4.1–4.2, C8 §5.6, QA-VFX-08
- **How:** Witnesses are surface points: the mace head's lower face against the sand at 1.43; each fist's knuckle face at K-05; Battle Beast's fist face against the foe's Torso front face at K-06, rebuilt in the foe's local frame (0, 0.4, −0.5)·s each frame. FX-CLASH's origin is the midpoint of the two knuckle faces and FX-BOOM's is the K-06 surface point, so effect and contact cannot disagree. Centre distances are reported separately.
- **Check:** QA-ANI-10, QA-ANI-12, QA-VFX-08

### L02-0165 · K-06 at scale
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Fixed-length reach makes impossible targets visible.md`
- **Gist:** With fixed limb lengths an impossible target stays visibly unreached; respond with a staging decision and report requested target, achieved point, error and the freedoms used.
- **Verdict:** APPLIED
- **Applies to:** K-05, K-06; target scales 0.8–2.65; C3 §5.2 (bind-time rule), §5.5; C7 §2.5
- **How:** R6 limbs never stretch. When a scale makes K-06 unreachable, the fix is staging: C3's bind-time rule shifts the foe's root or his chest offset so the chest comes to the fist, and the record states which freedom moved and by how much. Each scale row in C8's matrix reports requested witness, achieved fist position and remaining gap; 2.3 and 2.65 may stay reported failures rather than be hidden by the flash.
- **Check:** QA-ANI-10, QA-ANI-12, QA-ANI-01

### L02-0166 · —
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\INDEX.md`
- **Gist:** Index of six support-and-contact studies from a fixed-length IK experiment with planted and following foot variants.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD. Navigation only; the studies are L02-0161…0165 and L02-0167.
- **Check:** —

### L02-0167 · S04 slow motion, props
- **Path:** `02 R6 Animation\Cinematic Atlas\Support and contact lab\Integer-frame agreement can hide a subframe bake mismatch.md`
- **Gist:** Two representations that agree on every integer frame can diverge between them; declare the evaluation domain and probe fractional times.
- **Verdict:** APPLIED
- **Applies to:** B4 (6.40–8.75); BeastChoreography324 (bodies) and BeastFX324 prop tracks (hanging rocks); C7 §4.2, C8 §5.2, §5.13
- **How:** In the slow window every rendered frame is a fractional τ (τ advances about 1/600 s per 60 Hz frame), so bodies evaluated by the composer and rocks interpolated by prop tracks must agree between τ keys, not only on the τ grid. Proposal for C8: in QA-FPS-01's irregular pattern, add a check that hanging rocks keep their authored distance to the nearest fist and torso within 0.05 studs during 6.60–8.50.
- **Check:** QA-FPS-01, QA-FPS-03, QA-ANI-19

## Verdict counts

| Verdict | Count | Reason codes |
|---|---|---|
| APPLIED | 102 | — |
| REFERENCE | 18 | — |
| CONSTRAINT | 0 | — |
| SUPERSEDED | 0 | — |
| NOT-APPLICABLE | 47 | NA-RECORD 20, NA-OTHER-HERO 19, NA-DUPLICATE 4, NA-BLENDER 2, NA-MESH-VFX 2 |
| **Total** | **167** | entries L02-0001…L02-0167, paths identical to `batch_02.txt` in order |

No note is superseded as a whole. Superseded parts are recorded inside entries: L02-0024 and L02-0034 (near-white or white full frames, against the never-white rule), L02-0157 (electricity built as 3D mesh forms, against the 2026-10-17 non-mesh rule); L02-0145 is NA-MESH-VFX for the same reason.

**Media actually viewed for this ledger:** `Character motion evidence/Frames/R7N_dKZyetI-flight-1.jpg` and `-flight-2.jpg` (270.00–278.50 s; L02-0018), `Cutscene contact and continuity studies/Frames/spider-rescue-impact/contact-3.jpg` and `contact-4.jpg` (568.000–571.750 s; L02-0049, L02-0050), `Showcase staging studies/Frames/oJ09xdxzIJQ/targeted-1.jpg` (296–324 s; L02-0153, L02-0155) and `Showcase staging studies/Frames/ZRhJT2nmvA4/targeted-1.jpg` (80–92 and 198–212 s; L02-0157). Every other entry relies on its note's written observations.

## Most consequential entries (for reconciliation)

- **L02-0004, L02-0055, L02-0076:** K-05 and K-06 must differ in function, path and consequence (stalemate, then the decisive haymaker into quiet); both land at full speed after the slow motion.
- **L02-0062, L02-0164, L02-0165:** one shared arena frame for the airborne exchange; surface witnesses that the FX origins reuse; scale failures solved by staging, never stretching.
- **L02-0125, L02-0167:** the slow window is a dense-sampling case: quaternion hemisphere continuity and body-to-rock agreement at fractional τ must be checked there.
- **L02-0001, L02-0035, L02-0139:** the mace is an objective with an ownership ledger; one visible mace at every frame; the real caster's mace never leaves `MaceGrip135F`.
- **L02-0072, L02-0053:** the S04 splash risks out-ranking the culmination; colour and silhouette strips must confirm K-06 / the roar as the peak and S09 as the result.
- **L02-0058, L02-0157:** per-beat value windows; take the localized → bounded peak → clear aftermath shape, not an obscuring peak.

## Open questions for the lead

1. **Duration against the owner's "~40 s" line (L02-0091).** Owner 2026-10-16 asked for "~40 s each unless told otherwise" for a named queue (Ant-Man → Darth Vader); Battle Beast is not in it, and 2026-10-19 forbids replacing direction with duration. *Default:* keep the locked 18.00 s and mention the choice in the owner report.
2. **The splash may beat the finale (L02-0072).** *Default:* run the unlabelled silhouette strip (S04 splash, S05 K-06, S08b roar, S09) during the QA-VIS pass; if reviewers pick S04 as the culmination, strengthen the roar's scale (FX-ROAR reach, S08b framing), not weaken S04.
3. **Two equal flashes (L02-0004, L02-0055).** QA-VFX-02 allows a flash at 9.00 and at 9.30 with the same limits. *Default:* make the 9.00 flash smaller and fainter (for example transparency 0.85 against 0.75 at 9.30) and FX-CLASH clearly smaller than FX-BOOM, inside QA-VFX-02.
4. **Camera restore rule (L02-0088).** *Default:* at 17.80 restore `CameraType`, FOV and `CameraSubject` to the player's current Humanoid and let the default camera rebuild its CFrame, instead of reapplying the CFrame saved at 0.00.
5. **Shake tail across the 9.55 cut (L02-0067).** The 9.30 impulse sums into the high S06 wide. *Default:* keep the summation only if it is under 10 % of peak by 9.80; otherwise end it at the cut.
6. **Late start inside the slow window (L02-0080).** *Default:* add a late start at 8.0 to QA-NET-02.
7. **Fractional-τ agreement of hanging rocks (L02-0167).** *Default:* add a rock-to-nearest-body distance check (≤ 0.05 studs drift, 6.60–8.50) to QA-FPS-01's irregular pattern.
8. **Permanent regression list (L02-0127, L02-0162).** *Default:* C8 runs a named list every build (ramp breakpoints 6.40/6.60/8.50/8.75, both hold edges, 6.20, 10.20, every cut frame) and each known-bad control states its expected symptom.
9. **Landing rhyme (L02-0140).** *Default:* give S07 a low lens and a body size close to S01's landing only if C1's clearance allows; otherwise leave S07 as written.
