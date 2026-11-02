---
title: "Spider-Man Ultimate 323 — Ledger 03 (VFX, AI authoring, R6 and directed production)"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323, vfx, r6, non-mesh-vfx]
date: 2026-10-22
status: phase-b-ledger
implementation: false
---

# Ledger 03 — VFX, AI authoring, R6 and directed production (batch B03)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [batch list](../ledger_batches/batch_03.txt)

One entry per path in `ledger_batches/batch_03.txt` (217 paths), in batch order, grouped by folder. Ids, verdicts and fields follow the ledger plan §3; shot, beat, contact, web, module, chapter and QA ids are the master brief's. "Proposal for Cn" marks a change the brief has not made; the chapter decides in reconciliation (brief §11.5). No Studio was used (owner account ban). No entry claims to have viewed media: where a note cites frames or video, the entry relies on the note's written observations only. Totals and open questions for the lead are at the end.

## 13 Tools and Plugins\Cinematic Atlas\Authoring tools

### L03-0001 · S10b, S07
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\A practical Forge curve authoring workflow.md`
- **Gist:** Solve one small timing question at a time in Forge, such as an impact ring's expansion curve, comparing saved revisions under a fixed camera.
- **Verdict:** REFERENCE
- **Applies to:** S10b (C-25 shock ring), S07 (C-12, C-13 medium stacks); SpiderFX323U; C4; QA-VIS-02
- **How:** Forge is not used (effects are built by SpiderFX323U), but its method shapes C4's review of the 17.00 ring: start size, end size and the expansion ease are tuned separately and judged alone at the S10b lens before flare and sparks are added. Proposal for C4: the ring must have cleared the target's silhouette by the end of the 3-frame hold.
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0002 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI Blender scripts as reproducible authoring jobs.md`
- **Gist:** Treat AI-written Blender scripts as reproducible jobs with recorded inputs, version and outputs; a clean exit code never proves a correct look.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — 323 has no Blender stage (poses are composed at runtime in Luau, brief §9); the "execution is not visual success" lesson is carried by L03-0004.
- **Check:** —

### L03-0003 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\AI texture tools for surface detail and effect masks.md`
- **Gist:** AI material and mask generators give concepts only; effect masks need directional shapes and negative space, rebuilt under real alpha and moderation limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no texture is generated or uploaded for 323 (brief §1.3, existing texture ids only); C4 picks ids already in `VFXTextures181`.
- **Check:** —

### L03-0004 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\An AI review loop that produces falsifiable art decisions.md`
- **Gist:** Ask reviewers a testable question about a named intention at a fixed camera and phase; findings separate observation, requirement, hypothesis and a one-variable test.
- **Verdict:** REFERENCE
- **Applies to:** C8 (visual review protocol); brief §11 (protected items); QA-VIS-01, QA-VIS-02
- **How:** Proposal for C8: every QA-VIS finding is logged as observation → the shot's "Information" line it threatens → hypothesis → one-variable retest from the same shot camera, labelled still, sampled frames or continuous. Reviewers may not move locked items (event table 8.1, holds 8.2, train profile 4.4) to make a frame look better.
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0005 · global
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Forge runtime contracts and the scale overload discrepancy.md`
- **Gist:** Forge's emit-with-scale overload drops the scale in source; cancelling a cinematic should end only its own effects, and restores must not wait on effect callbacks.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderFX323U, SpiderDirector323 (`_restore`); C7; QA-LIF-02, QA-LIF-03, QA-LIF-05
- **How:** Forge itself is not used. The transferable rule: FX teardown destroys only the handles SpiderFX323U created (never `W.clear()`, which would cut the kit's live webs), and camera/UI restore runs in the director's `_restore` on every path, never inside an effect-completion callback.
- **Check:** QA-LIF-03, QA-LIF-05

### L03-0006 · S07, S10b
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\From rendered frames to a verified flipbook contract.md`
- **Gist:** A rendered sequence becomes a usable flipbook only after framing, alpha, cell layout and phase pass checks at gameplay size on varied backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U hit stacks and dust; C4; QA-VIS-02
- **How:** Nothing is rendered or uploaded (brief §1.3), but the acceptance checks apply when C4 chooses existing sprite/flipbook ids: inspect first, peak and last cells against the golden-hour sky (S10b, S11b) and the facades, and reject an id with a late bright cell or an opaque fade square.
- **Check:** QA-VIS-02

### L03-0007 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\INDEX.md`
- **Gist:** Index of the eight authoring-tool studies with word counts, a reading order and the evidence limits on Forge, Blender versions and Adobe tools.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — it lists the studies entered as L03-0001…0006, 0008 and 0009 and adds no craft content.
- **Check:** —

### L03-0008 · S07, S10b, S11a
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\Procedural simulation is an authoring source not a Roblox export.md`
- **Gist:** Choose the runtime representation before simulating; random seeds may vary secondary detail, but the contact point, direction and release frame stay fixed.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U bursts (hit stacks, nose slam 17.50, cab sparks 17.60); C4; QA-VFX-03
- **How:** No Blender simulation is used. Its determinism rule holds for every 323 burst: origin = the contact witness (K at 17.00, the nose-roof point at 17.50), direction = the strike or skid direction, trigger = the event's τ; only spread, rotation and size ranges are random.
- **Check:** QA-VFX-03

### L03-0009 · —
- **Path:** `13 Tools and Plugins\Cinematic Atlas\Authoring tools\VFXForge identity and capability evidence matrix.md`
- **Gist:** Identifies zilibobi's VFX Forge, records the local plugin file and hash, and separates advertised features from verified runtime support.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Forge is not used; 323's effects are ParticleEmitters, Beams and Trails created by SpiderFX323U and webs by `SpiderWebs316` (see open question 1 on the owner's Forge line).
- **Check:** —

## 04 Characters and Pop Culture\Cinematic Atlas\Character candidates

### L03-0010 · S07
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Bayonetta.md`
- **Gist:** Candidate dossier: body, weapon and large summon read as one performance, with quieter transitions between the biggest silhouettes and no Witch-Time slowdown.
- **Verdict:** REFERENCE
- **Applies to:** S07 (B7 pose hierarchy); C2; QA-VIS-01
- **How:** Only the pose-hierarchy idea transfers: in S07 the heel (10.40) and the uppercut launch (11.25) are the two extreme silhouettes, while the jab, cross and web-pull recoveries stay compact so the extremes read. Effects-off, sound-off review at normal speed must show who starts each blow.
- **Check:** QA-VIS-01

### L03-0011 · S05, S16
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Dante.md`
- **Gist:** Candidate dossier: chain a small arsenal so each ending prepares the next action, avoid dead-time taunts, and finish on a full-speed strike.
- **Verdict:** REFERENCE
- **Applies to:** S05 (wrist flick 6.20–6.50, head tilt 7.00), S10b (finisher), S16 (salute 27.40); C2
- **How:** The S05 quip business keeps both feet planted and the shoulders square to the target, so it reads as readiness rather than dead time; the 17.00 kick plays at full speed, and the personality beats (the line at 26.05, the salute at 27.40) come only after the effects have cleared.
- **Check:** QA-VIS-01

### L03-0012 · S06
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Doctor Fate.md`
- **Gist:** Candidate dossier: magical authority through ordered planes moved by small gestures; keep the helmet readable against rings and keep bright overlaps brief.
- **Verdict:** REFERENCE
- **Applies to:** S06 (sense ripple 8.02); SpiderFX323U; C4; QA-VIS-02
- **How:** Its warning that a ring placed directly behind the head merges with it applies to the 8.02 sense ripple: the ring starts just outside the head silhouette, stays at transparency ≥ .75, and a still at the start of the S06 orbit confirms the mask still reads against it.
- **Check:** QA-VIS-02

### L03-0013 · S12b, S07
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Gambit.md`
- **Gist:** Candidate dossier: tiny thrown props read through hand pose, brief charge accents and clean trajectories; each needs a known launch hand and end state.
- **Verdict:** REFERENCE
- **Applies to:** W-N1 pin shot (20.12), W-P (10.70); SpiderFX323U; C2, C4; QA-WEB-01, QA-WEB-05
- **How:** The 20.12 pin shot is a tiny event inside the zip: it reads through a visible left-wrist flick toward the target and a line that releases on arrival, leaving the splat as its end state; the splat is not enlarged to compensate. Every web row declares its end state (release, snap, sag or cocoon).
- **Check:** QA-WEB-01, QA-WEB-05

### L03-0014 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\INDEX.md`
- **Gist:** Index of sixteen candidate dossiers with their production questions, the G-only control rule, and the later sampled-motion coverage.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the dossiers entered as L03-0010…0026; no craft content of its own.
- **Check:** —

### L03-0015 · S05, S14c
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Juggernaut.md`
- **Gist:** Candidate dossier: heavy momentum as plant, lean, drive, brake and reset; strides accelerate with the lean and braking shows feet and torso.
- **Verdict:** REFERENCE
- **Applies to:** S05 (target steps 6.60/6.95, lunge 7.75), S14c (stop 24.95); C-05..C-09, C-30; C2, C3; QA-ANI-05
- **How:** The target's lunge follows plant → lean → drive: weight loads onto the back foot in the 7.30 wind-up and the front foot plants at 7.85 while the root travels, never sliding over still feet. At the stop, the brace and the settle stay on screen (24.95–25.25) before the slump begins.
- **Check:** QA-ANI-05, QA-VIS-01

### L03-0016 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Larfleeze.md`
- **Gist:** Candidate dossier: possession made visible through a small collection of distinct orange construct creatures, battery-guarding body language and a greedy finale.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — commanded construct creatures and battery acting; the train cut has no summoned shapes.
- **Check:** —

### L03-0017 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Magneto.md`
- **Gist:** Rework dossier: metal assembled from visible sources by a small composed gesture, flagging an old clamp move that breaks the G-only rule.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — material assembly and Magneto's kit; nothing in 323 is assembled from debris.
- **Check:** —

### L03-0018 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Mysterio.md`
- **Gist:** Candidate dossier: an illusion fighter may misdirect the eye but must keep hits, health and controls truthful; one fixed foreground object anchors each reveal.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — illusion staging for a deception kit; the 323 target is any hero and the cut contains no illusions.
- **Check:** —

### L03-0019 · S10a→S10b, S11b→S12b
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Nightcrawler.md`
- **Gist:** Candidate dossier: author the whole leap, then hide part of it, so arrival continues the takeoff's line; keep one stable landmark across discontinuities.
- **Verdict:** REFERENCE
- **Applies to:** cuts at 16.80 (S10a/S10b), 18.25, 19.10, 19.90 (S11b/S12a/S12b); C1; QA-CAM-01, QA-CAM-06
- **How:** The 16.80 cut falls inside one continuous authored spring (takeoff 16.60, contact 17.00), so the kick's line carries across the cut; through the Act III cuts the beam and the train stay in frame as the shared landmark.
- **Check:** QA-CAM-01, QA-CAM-06

### L03-0020 · S07, S10a, S10b
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Omni-Man.md`
- **Gist:** Candidate dossier: a heavyweight whose pelvis and shoulder drive each strike together, routes shown wide before close contact, brightest layer saved for confirmed hits.
- **Verdict:** REFERENCE
- **Applies to:** S07 strikes, S10a–S10b finisher; SpiderChoreography323 (one root owner), SpiderFX323U; C1, C2, C4; QA-ANI-04, QA-VFX-02
- **How:** Strikes in S07 move hips, shoulder and fist in the brief §7.2 order, never a fist extended while the body lags; S10a's wide three-quarter establishes the yank route before S10b's push-in; the warm flash is reserved for C-25; each root has one owner per segment (brief §7.1).
- **Check:** QA-ANI-04, QA-VFX-02

### L03-0021 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Plastic Man.md`
- **Gist:** Candidate dossier: elastic transformation as a punchline, with compress, delay, extend, overshoot and recover keeping one recognizable anchor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — body deformation; rigid R6 limbs cannot stretch and the cut has no shape changes.
- **Check:** —

### L03-0022 · —
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Samus Aran.md`
- **Gist:** Candidate dossier: armored body-form transitions (slide, fold, unfold) that open a firing route, with collision kept honest.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — morph-form traversal and an arm cannon; no form change or projectile weapon in 323.
- **Check:** —

### L03-0023 · S12a, S04
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Sandman.md`
- **Gist:** Candidate dossier: a sand body gathers, compacts, strikes and crumbles; show growth against a stable landmark and thin particles until hands read.
- **Verdict:** REFERENCE
- **Applies to:** S12a (scale), S04 and S10b landings (C-04, C-26); C1, C4; QA-VIS-02
- **How:** S12a uses the crossing's open span and the facades as the fixed scale reference for the small running figure; the landing dust at 5.10 and 17.30 is thinned until the palm and soles of `THREE_POINT_LAND` stay readable in the stills.
- **Check:** QA-VIS-02

### L03-0024 · S09, S13
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Spawn.md`
- **Gist:** Candidate dossier: chains need visible attachment and authored curves; one chain anchored to a background object sets a force line for the next angle.
- **Verdict:** REFERENCE
- **Applies to:** W-V (14.55–15.20), W-S1..W-S10 (20.70–23.75); SpiderWebs316 via SpiderFX323U; C4; QA-WEB-01, QA-WEB-03
- **How:** Web V is S09's force line: wrist and west-wall splat stay in frame from the fire to the taut at 14.70, and the haul follows that line. The stitch strands are authored lines (fire, stick, taut, snap), not simulated rope. Proposal for C4: review the fan in grayscale so working strands read apart from the facades.
- **Check:** QA-WEB-01, QA-WEB-03

### L03-0025 · S10b
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Vergil.md`
- **Gist:** Candidate dossier: economical draw, cut and sheath; a brief held result links cause and displacement, with no long pause before the strike.
- **Verdict:** REFERENCE
- **Applies to:** S10b (17.00 hold and pull-back); C6 receipts; QA-VIS-02
- **How:** The 3-frame hold at 17.00 is the held result linking kick and launch, followed at once by the pan with the flying target; nothing pauses before the 16.60 spring. C6 receipts record the playback speed of every timed reference (the SM2 reveal frames, the Rivals sheets).
- **Check:** QA-VIS-02

### L03-0026 · S11b, S14c
- **Path:** `04 Characters and Pop Culture\Cinematic Atlas\Character candidates\Zatanna.md`
- **Gist:** Candidate dossier: misdirection works when every reveal rests on an earlier visible fact and screen direction stays consistent, so changes read as intent.
- **Verdict:** REFERENCE
- **Applies to:** S11b (track end shown) → S14c (payoff); screen-direction law S05–S16; C1, C8; QA-CAM-05, QA-CAM-06
- **How:** The stop at the edge pays off because S11b shows the beam ending at z −400 first; travel stays left to right in every side angle. Proposal for C8: one review pass with sound off, subtitles on and a 4:3 viewport (the note's narrow-viewport test).
- **Check:** QA-CAM-06, QA-CAM-05

## 03 VFX\Cinematic Atlas\Directional VFX lab

### L03-0027 · S07, S08a, S10b
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A 150 millisecond accent delay can split one action into two events.md`
- **Gist:** Delaying a contact accent 150 ms after arrival made one impulse read as two events; onset, first visibility and peak are distinct moments.
- **Verdict:** APPLIED
- **Applies to:** hit stacks at 9.40, 9.70, 10.40, 11.25, 12.95, 17.00 (C-10..C-14, C-25); SpiderFX323U; C4; QA-VFX-02
- **How:** Each hit stack's flare reaches visible strength on the contact frame itself (1020 for C-25; 564, 582, 624, 675, 777 for the others) with a rise of at most one frame, and its sparks and dust are born no earlier than the flare. A lagging accent would read as a second hit after the server's damage at 17.00.
- **Check:** QA-VFX-02, QA-ANI-10

### L03-0028 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\A contact-looking image is not a verified runtime hit.md`
- **Gist:** An authored contact picture proves no runtime hit; a visual needs event id, contact point, orientation, phase time, cleanup owner and missing-hit policy.
- **Verdict:** CONSTRAINT
- **Applies to:** C-10..C-14, C-25; SpiderFX323U `fx` rows, SpiderChoreography323 `strike` witnesses; C3, C4, C7; QA-ANI-10, QA-LIF-07
- **How:** Every hit FX row names its contact id and takes position and normal from the live witness (the target's scaled torso at that τ, brief §9.6), never a baked point; the only real hit is the server damage at 17.00, checked by QA-LIF-07. Proposal for C4: if the target double is gone at a hit, skip the burst instead of playing it at an invented point.
- **Check:** QA-ANI-10, QA-LIF-07

### L03-0029 · S07, S10b, S11a
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Aftermath uses a separate clock from the main streak.md`
- **Gist:** Aftermath fragments get their own births and lifetimes; each layer should end naturally, with global cleanup only as a safeguard and nothing before onset.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U hit stacks, nose-slam burst 17.50, cab sparks 17.60; C4 (≤ 1.5 s dissipation); QA-VFX-03, QA-LIF-02
- **How:** In every hit stack the flare, ring, sparks and dust each carry their own τ birth and lifetime, all ending within 1.5 s of the contact; the director's restore at 28.15 is only a safeguard. A harness probe asserts that no particle of a stack exists before its contact frame.
- **Check:** QA-VFX-03, QA-LIF-02

### L03-0030 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\An authored contact plane gives the streak a destination.md`
- **Gist:** A directional streak meeting a declared surface reads as impact, unlike a symmetric ring that reads as a scanner; the contact mark sits there.
- **Verdict:** REFERENCE
- **Applies to:** C-12, C-13, C-25 hit stacks and limb Trails; SpiderFX323U; C4; QA-VIS-02
- **How:** The limb Trails on the heel (10.24–10.52) and the flying kick end at the contact witness, so each smear points at its destination. Proposal for C4: orient the 17.00 shock ring in the plane of the target's chest (normal along the kick's travel) instead of camera-facing, so it reads as a hit on the body rather than a pulse in the air.
- **Check:** QA-VIS-02

### L03-0031 · —
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\INDEX.md`
- **Gist:** Index of the directional lab: a cyan impulse meets an authored panel, and a 150 ms accent shift splits the event.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — summarises and lists the six studies entered as L03-0027…0030, 0032 and 0033.
- **Check:** —

### L03-0032 · global
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Layer-isolated comparisons reveal what a timing revision changed.md`
- **Gist:** Prove a revision changed only what it claims: diff specs by key, render layers alone, demand untouched layers match exactly, keep both versions.
- **Verdict:** REFERENCE
- **Applies to:** build-log deviations (brief §0, §12); SpiderUltPreview323 harness; C7, C8; QA-LIF-01
- **How:** Proposal for C7/C8: when Phase C moves a flexible event or re-poses a key (logged in `build log.md`), the harness diffs the two `SpiderData323` versions by key and re-runs the probes per actor and per layer; tracks the change did not touch must give identical joint output, or the deviation was not the smallest possible.
- **Check:** QA-LIF-01, QA-ANI-01

### L03-0033 · S10b, S14c
- **Path:** `03 VFX\Cinematic Atlas\Directional VFX lab\Sparse flipbook cells can miss the event that justified the texture.md`
- **Gist:** A 16-cell atlas sampled every 0.075 s missed a 0.015 s accent; evaluate event times directly, since resolution cannot fix temporal omission.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 capture plan; QA-VIS-02, QA-VIS-03, QA-ANI-10
- **How:** The 10 fps filmstrips (QA-VIS-03) cannot judge a 2-frame flash or a 3-frame hold; those are judged from stills on the exact contact frames (624, 675, 777, 1020) and from the 240 Hz contact probes. Proposal for C8: add 24.95 (the stop, off the 0.1 s grid) to the filmstrip times.
- **Check:** QA-VIS-02, QA-ANI-10

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15 (campaign records)

### L03-0034 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Final campaign report.md`
- **Gist:** Atlas campaign audit; its executed findings: raw Euler bakes worsened flips, random probes missed a known defect, and all media review was sampled stills.
- **Verdict:** REFERENCE
- **Applies to:** SpiderChoreography323 (quaternion poses); C6 receipts, C8 probe self-test; QA-ANI-01, QA-ANI-02
- **How:** Two findings carry into 323: the Euler-bake result backs the quaternion-only composer (teardown: 179° hip flip at 12.03), and the probe finding means C8 samples every frame and its self-test targets the known 319 failure times (8.33, 12.03, 13.13). Atlas footage receipts are labelled "sampled stills".
- **Check:** QA-ANI-01, QA-ANI-02

### L03-0035 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\INDEX.md`
- **Gist:** Home index of the Cinematic and AI VFX Atlas: session-by-session additions, boundaries and next research work.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation over the Atlas folders; their notes are entered individually in ledgers 02 and 03.
- **Check:** —

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media

### L03-0036 · S02, S04, S07
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Media\INDEX.md`
- **Gist:** Inventory of 35 saved reference videos with every sampled timestamp per file; all review was sampled stills, with no continuous viewing or audio review.
- **Verdict:** REFERENCE
- **Applies to:** C6 and C2 receipts (Marvel's Spider-Man 2 gameplay reveal); QA-VIS-02
- **How:** It is the provenance of the SM2 reveal frames the brief cites (`Showcase staging studies/Frames/ZRhJT2nmvA4/`): sampled positions only. Receipts for the S02 perch (120 s), the S04 swing and the S07 contact references therefore record "sampled frames", never continuous viewing, unless a Phase B writer opens the file itself.
- **Check:** QA-VIS-02

## 03 VFX\Cinematic Atlas\Moving VFX lab

### L03-0037 · S05–S14a
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A deposited segment belongs to its birth position.md`
- **Gist:** A moving source and its residue need separate coordinate owners; deposited history stays at its birth position, and relocations need a declared reset.
- **Verdict:** CONSTRAINT
- **Applies to:** every FX row's space (city, train, body); SpiderFX323U; C4, C7; QA-VFX-03, QA-VIS-02
- **How:** Trails and unlocked particles keep world-space history, so on a train moving 36–54 studs/s a limb smear or roof-dust puff would be stretched back along +z (≈ 2 studs for the 0.06 s fist blur, ≈ 7 studs for a 0.2 s smear). Proposal for C4/C7: every `fx` row names its space; train-space effects (hit flares, rings, roof dust, splats, limb smears) use part-locked emitters or composer-drawn Beams, and only wind streaks, brake sparks and beam-end dust deposit in city space.
- **Check:** QA-VIS-02, QA-VFX-03

### L03-0038 · S10b, S12b
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\A sparse atlas can omit the moving head endpoint.md`
- **Gist:** A 16-cell export skipped the moving head's arrival and fade even though the path was right; approve low-sample captures only with arrival and disappearance witnesses.
- **Verdict:** REFERENCE
- **Applies to:** C8 probe times; QA-ANI-10, QA-WEB-02
- **How:** Besides the contacts (L03-0033), C8 adds arrival and disappearance witnesses for moving elements: the target's slam at 17.50, the zip arrival at 20.30, each web's stick (4.35, 14.63, 16.10, the stitch sticks) and each release fade (4.90, 15.20, 16.80 + 0.12 s).
- **Check:** QA-ANI-10, QA-WEB-02

### L03-0039 · global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\An AI moving-effect brief needs four separate clocks.md`
- **Gist:** A moving-effect brief must separate source travel, segment birth, segment age and playback clocks, protect every other input, and report timing failures plainly.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderFX323U clock ownership (brief §8.2); C4, C7; QA-VFX-03
- **How:** Each FX row states its clock: triggers and travel on τ; emission cadence from Δτ; particle age by the engine (`TimeScale` 0.1 in S06, 0.05 in holds); flash, vignette and shake on real t. Proposal for C8: QA-VFX-03 adds an irregular-step run (frame times alternating 1/30 and 1/144 s) alongside 30, 60 and 144 Hz.
- **Check:** QA-VFX-03

### L03-0040 · S06, S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Changing trail persistence does not change the source journey.md`
- **Gist:** A longer trail lifetime also keeps width and opacity young longer; persistence is not quality, so decide what the history must say first.
- **Verdict:** REFERENCE
- **Applies to:** limb smears (heel 10.24–10.52, uppercut 11.13–11.33, somersault, kick 16.60–17.05), fist blur 9.05–9.12; SpiderFX323U; C4
- **How:** Smears only reveal direction, so they keep short lifetimes (the brief's 0.06 s for the fist blur, similar for limbs) and are tuned with their WidthScale and Transparency curves fixed; a longer smear would read as an extra limb in the 4–8-frame strikes.
- **Check:** QA-VIS-02

### L03-0041 · global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Emission cadence belongs to effect time rather than update count.md`
- **Gist:** Schedule emissions on effect time with catch-up, never one per update; report lateness, and never replay an old impact as if it just happened.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U (wind ≤ 45/s, brake sparks ≤ 60/s, cab trickle 20/s, motes); teardown §2.4 defects 1–2; C4; QA-VFX-03
- **How:** This is the cure for v319's frame-rate bugs: continuous emitters are driven by rate × Δτ accumulators (or `ParticleEmitter.Rate`), never by Update count, and bursts fire once per event id when τ crosses their time. A burst found more than 0.25 s late after a stall is skipped, matching CinemaAudio264's late rule.
- **Check:** QA-VFX-03

### L03-0042 · —
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\INDEX.md`
- **Gist:** Index of six moving-effect studies separating travel, deposited history, cadence, age and atlas playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0037…0041 and 0043.
- **Check:** —

### L03-0043 · global
- **Path:** `03 VFX\Cinematic Atlas\Moving VFX lab\Stopping travel does not erase every remaining segment.md`
- **Gist:** An effect has several endings; disabling a trail differs from clearing it, and cancellation, relocation and reuse each need a reset rule.
- **Verdict:** CONSTRAINT
- **Applies to:** limb Trails and emitters on the doubles; SpiderFX323U, SpiderDirector323 `_restore`; C4, C7; QA-LIF-02, QA-LIF-03
- **How:** Limb Trails are created disabled and enabled only inside their windows, with `Trail:Clear()` when each window opens, so no streak links a double's arena position to the set at O or a city-space segment to its train-space handoff (5.10). On `_restore` (≥ 28.15, or any interrupt) every trail and emitter is destroyed under the cover, leaving no residue in the gameplay view.
- **Check:** QA-LIF-02, QA-LIF-03

## 03 VFX\Cinematic Atlas\Non-mesh VFX lab

### L03-0044 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Alpha and gutter checks that reject bad exports.md`
- **Gist:** A validator counts only if it can fail: it must reject swapped cells, dirty gutters and truncation, and zero-alpha borders don't prove clean filtering.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 probe self-tests; SpiderUltPreview323; QA-ANI-01, QA-CAM-01
- **How:** The texture-export part is not used (no new textures), but its rule binds every 323 probe: each must reject a known-bad input before its pass counts — QA-ANI-01 run on `SpiderData319` reproduces the teardown's 81/29/16 counts, and QA-CAM-01 flags v319's cut bleed at 4.53, 5.53 and 6.73.
- **Check:** QA-ANI-01, QA-CAM-01

### L03-0045 · S06
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Analytic pulse construction with straight alpha.md`
- **Gist:** An analytic ring-and-spark sequence is reproducible, but its perfect symmetry reads as a scanner pulse, and its soft halo vanishes on light backgrounds.
- **Verdict:** REFERENCE
- **Applies to:** S06 sense ripple (8.02, `VFX_shockwave_ring`, transparency ≥ .75); hit-stack rings; SpiderFX323U; C4; QA-VIS-02
- **How:** The sense ripple is the one place a calm, symmetric ring fits (a perception cue, not an impact), but at ≥ .75 transparency and warm white it can vanish over the sunlit west facades behind his head; C4 checks it in a still at 8.05 against that actual background before the slow motion relies on it.
- **Check:** QA-VIS-02

### L03-0046 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Changing only ring color reveals a background tradeoff.md`
- **Gist:** Darkening only the ring colour helped contrast on light fields but cost luminosity on dark; one-variable changes expose such tradeoffs.
- **Verdict:** REFERENCE
- **Applies to:** hit-stack flare and ring colours at C-10..C-14, C-25; webs W-S1..W-S10 in S14b/S16; SpiderFX323U; C4; QA-VIS-02
- **How:** Proposal for C4: test each warm flare and ring against its contact's real background (S07: west facades at the 30° lens; S10b: low angle with sky), changing colour only and keeping size and alpha fixed. The webs' #F2F2EE is owner-locked and is checked the same way in S14b and S16 but never recoloured.
- **Check:** QA-VIS-02

### L03-0047 · —
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\INDEX.md`
- **Gist:** Index of the analytic pulse lab: frames, atlases, dark/light diagnostics, test groups and six studies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0044…0046 and 0048…0050.
- **Check:** —

### L03-0048 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sixteen atlas cells and the duration they actually encode.md`
- **Gist:** An atlas can have the right size but wrong duration: sampling convention, blank cells and OneShot-over-lifetime playback decide the time encoded.
- **Verdict:** REFERENCE
- **Applies to:** any existing flipbook id C4 uses in a hit stack; SpiderFX323U; C4; QA-VFX-02
- **How:** In OneShot mode the particle lifetime spans every cell, blank ones included, so a blank first cell delays the visible flare past the contact frame. C4 records each flipbook id's layout and first visible cell and sets the lifetime so that cell appears on frames 624, 675, 777 and 1020.
- **Check:** QA-VFX-02, QA-VIS-02

### L03-0049 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Sparks follow birth and age instead of frame counters.md`
- **Gist:** Evaluate sparks from absolute time with identity-seeded variation so any frame order gives the same state; offline determinism is not engine sync.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (`C.Spider(t)`, `C.Target(t)`, `C.Camera(t)` as pure functions), SpiderUltPreview323 `step t`; C7, C8; QA-LIF-01
- **How:** Composer outputs depend only on t (follow-camera lag is time-sampled, pendulums are pre-simulated at `new()`), so the harness can scrub. Proposal for C8: evaluate 0→28.5 forward, backward and in random order and require identical poses and camera; native particles cannot be scrubbed, so FX are checked by their schedule (live bursts and ages at τ).
- **Check:** QA-LIF-01

### L03-0050 · global
- **Path:** `03 VFX\Cinematic Atlas\Non-mesh VFX lab\Translate the sprite experiment into a bounded Roblox test plan.md`
- **Gist:** Test a new emitter alone first (fixed camera, recorded settings, neutral colour and transparency), mind OneShot and LightEmission semantics, and check normal and interrupted endings.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C Edit previews (build order §9.10 step 6); SpiderFX323U teardown; C7, C8; QA-LIF-02, QA-LIF-03
- **How:** Each new emitter recipe (hit stack, sense ripple, brake sparks, cab sparks) is first previewed alone in an Edit preview with its settings logged. Stopping emission does not remove live particles, so teardown disables, clears and destroys every emitter; the interrupt tests at 3.0, 12.0, 17.02 and 24.0 must show none left.
- **Check:** QA-LIF-02, QA-LIF-03

## 03 VFX\Cinematic Atlas\Phase-preserving VFX lab

### L03-0051 · S07, S08a, S10b
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\A retained contact peak can still arrive late.md`
- **Gist:** Capturing the brightest moment does not fix timing: the peak can display late or linger, so capture, display and hold are separate results.
- **Verdict:** REFERENCE
- **Applies to:** hit-stack accents at 10.40, 11.25, 12.95, 17.00 inside the hit-stop holds (brief §8.2); SpiderFX323U; C4, C8; QA-VFX-02
- **How:** Proposal for C8: the contact probe reports three numbers per hit — the flare's peak frame, its display frame and the frames it stays above half strength. With particle `TimeScale` 0.05 inside a hold, the flare is meant to sit near peak for the hold (2 or 3 frames), not for the 0.5–0.6 s catch-up after it.
- **Check:** QA-VFX-02, QA-VIS-02

### L03-0052 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\An AI sampler must report timing failures separately from image gains.md`
- **Gist:** An AI-assisted revision must report timing failures beside image gains, with protected inputs, one permitted change and separate acceptance answers.
- **Verdict:** REFERENCE
- **Applies to:** C8 final report (brief §12: FIXED • IMPROVED • TESTED • FOUND • NEXT); build log
- **How:** The Phase C report lists every section 10 test as its own line with pass or fail and its verification level (Edit, Play, unverified); a better-looking still never absorbs a failed timing or contact test, which goes under FOUND with its measured value.
- **Check:** —

### L03-0053 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Capture timestamps and playback clocks are different contracts.md`
- **Gist:** A texture cannot carry its capture times; ship the schedule with it and tabulate source time, display start, display end and phase.
- **Verdict:** CONSTRAINT
- **Applies to:** clock ownership (brief §8.2: bodies, webs, FX on τ; cuts, audio, subtitles, shake on t); SpiderUltPreview323; C7, C8; QA-ANI-10, QA-AUD-03
- **How:** Proposal for C8: an event-sync table lists, for every 8.1 event, its spec τ-time, the real frame on which the body or FX shows it, and the frame on which its sound or cut fires on t. Outside the holds the two must agree within one frame (brief §8.2); inside catch-up windows the lag must be ≤ 0.05 s and shrinking.
- **Check:** QA-ANI-10, QA-AUD-03

### L03-0054 · S07, S08a, S10b
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Crossfading samples cannot recover an omitted envelope peak.md`
- **Gist:** Blending between stored samples can never exceed them, so a crossfade cannot restore a peak that no sample captured; it may also show two half-silhouettes.
- **Verdict:** CONSTRAINT
- **Applies to:** body-layer blend windows and `strike` constraints at C-10..C-14, C-25; SpiderChoreography323; C2, C3; QA-ANI-10
- **How:** The pose analogue: a slerp between anticipation and recovery cannot reach a contact extreme that neither key contains, which is how a jab ends short (teardown: 0.9 studs). Every contact is a keyed pose at its contact frame, enforced by the `strike` constraint, and no blend window straddles a contact frame.
- **Check:** QA-ANI-10

### L03-0055 · global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Export validation must travel with the capture schedule.md`
- **Gist:** Validate stored data and its schedule separately, prove the validator rejects damaged inputs, and never let a structural pass stand in for correct timing.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 spec validator for `SpiderData323`; C8; QA-CON-02, QA-LIF-01
- **How:** C7's validator rejects in-memory damaged specs before it is trusted: a duplicated event, a non-finite time, keys out of order, a key past `duration` 28.5, a hold not in 8.2. A validator pass proves only structure; event timing is proven separately by QA-CON-02 and the motion and contact probes.
- **Check:** QA-CON-02, QA-LIF-01

### L03-0056 · —
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\INDEX.md`
- **Gist:** Index of the phase-preserving lab: one capture-time change keeps a stronger peak that then arrives late or is held too long.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0051…0055 and 0057.
- **Check:** —

### L03-0057 · S10b, global
- **Path:** `03 VFX\Cinematic Atlas\Phase-preserving VFX lab\Test temporal sample density before increasing texture resolution.md`
- **Gist:** Sweeping sample counts and offsets showed more resolution cannot fix a temporal omission; record best and worst offsets, since lucky alignment hides fragility.
- **Verdict:** CONSTRAINT
- **Applies to:** warm 2-frame hit flash and vignette pulse (director), 2/3-frame holds; SpiderDirector323, SpiderFX323U; C4, C8; QA-VFX-02, QA-VFX-03
- **How:** A flash two 60 fps frames long (0.033 s) spans only one 30 Hz frame and can be missed when that client's frame times jitter. The flash and hold visuals are defined in seconds with a floor of one full 30 Hz frame (≥ 0.034 s), and QA-VFX-03's 30 Hz run is repeated at four phase offsets, each showing the 17.00 flash at least once.
- **Check:** QA-VFX-03, QA-VFX-02

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents

### L03-0058 · S04, S07, S09, S10b, S13
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Primary source documents\GDC2017 - artistic principles and an original AI review protocol.md`
- **Gist:** GDC talk study: effects serve play through shape, contrast, colour and timing; brief each as formation, transport and consequence, varying one thing per revision.
- **Verdict:** APPLIED
- **Applies to:** every W-id and hit stack; SpiderFX323U; C4; QA-WEB-01, QA-VIS-02
- **How:** C4 gives each web and effect row a one-line visual sentence and three envelopes; for webs they are the brief's states (formation = wrist snap and fire, transport = travel to stick, consequence = splat, taut, haul), e.g. W-V fire 14.55 → stick 14.63 → taut 14.70 → release 15.20. Effects-on review asks a viewer to name origin, direction and result without labels, including the frames just before each effect appears and just after it clears.
- **Check:** QA-WEB-01, QA-VIS-02

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab

### L03-0059 · global
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Research lab\AI VFX briefs - an offline validation experiment.md`
- **Gist:** AI can turn an effect idea into a machine-checkable brief whose validator rejects twenty kinds of malformed input, from missing attachments to wrong units.
- **Verdict:** CONSTRAINT
- **Applies to:** `SpiderData323` `fx` and `webs` rows; C7 validator; QA-VFX-04, QA-LIF-02
- **How:** C7's validator checks every FX row for a named carrier that exists on the double or set, a declared space (city, train or body part), times inside 0–28.5, a lifetime ending before the 28.15 restore, the transparency convention (Roblox Transparency, 1 = invisible), a final fade, a unique id, summed peak particles ≤ 600, and no gameplay effect (damage stays server-side at 17.00).
- **Check:** QA-VFX-04, QA-LIF-02

## 90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15 (session reports)

### L03-0060 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 01 report.md`
- **Gist:** First Atlas session: note counts, eleven downloaded videos, sampled-review totals, download failures and active minutes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting of outputs and media; the studies it lists are entered individually.
- **Check:** —

### L03-0061 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 02 report.md`
- **Gist:** Second session: dense cutscene studies, a Blender procedural ribbon lab, the Forge source check and the GDC study, with validation counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — its craft items are entered at their own notes (L03-0005, L03-0058; Atlas cutscene folders in ledger 02).
- **Check:** —

### L03-0062 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 03 report.md`
- **Gist:** Third session: showcase staging studies (incl. Spider-Man 2), the analytic non-mesh lab and studio case studies, with media and audit counts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — the non-mesh lab is entered at L03-0044…0050 and the case studies at L03-0068…0072.
- **Check:** —

### L03-0063 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 04 report.md`
- **Gist:** Fourth session: contact and continuity studies, a Blender camera lab whose markers overrode cameras, and the directional accent-delay experiment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — the directional lab is entered at L03-0027…0033; the camera and contact studies belong to ledger 02.
- **Check:** —

### L03-0064 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 05 report.md`
- **Gist:** Fifth session: Disorder action studies, a fixed-length support lab with sub-frame join errors, and the phase-preserving capture lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — the phase lab is entered at L03-0051…0057; the support lab's sub-frame finding is carried by the 240 Hz contact probes (brief §10.2) and ledger 02.
- **Check:** —

### L03-0065 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 06 report.md`
- **Gist:** Sixth session: raw Euler bakes worsen at dense intervals while continuity-aware conversion removes the flip; a random probe schedule missed a known defect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the Euler-bake and probe-schedule findings are applied at L03-0034; the moving lab is entered at L03-0037…0043.
- **Check:** —

### L03-0066 · —
- **Path:** `90 Research Archive\Campaigns\Cinematic VFX Atlas 2026-10-15\Session 07 report.md`
- **Gist:** Final session: acting and aftermath studies, an intention lab with four retained fractional-frame join failures, and the trail-width appearance lab.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — accounting; the appearance lab is entered at L03-0114…0120.
- **Check:** —

## 03 VFX\Cinematic Atlas\Studio VFX case studies

### L03-0067 · —
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\INDEX.md`
- **Gist:** Index of five studio and creator VFX case studies with their sampled-review scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0068…0072.
- **Check:** —

### L03-0068 · S13, S14a, S14b
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Omni-Effects - spatial ownership tests for AI concept video.md`
- **Gist:** AI video models lose control as simultaneous effects multiply; judge each effect's location, identity and timing separately, and add effects one at a time.
- **Verdict:** REFERENCE
- **Applies to:** S13–S14c effect stack (eight strands, brake sparks ≤ 60/s, wind streaks, snap whips); SpiderFX323U; C4; QA-VIS-02
- **How:** AI video is not used, but the ownership test fits the busiest stretch of the cut: C4 reviews S14a–S14b with strands alone, then adding brake sparks, then wind, checking each stays with its owner (wrists to walls, nose undercarriage, roof edges) and that the snaps at 22.90 and 23.65 still read as separate events.
- **Check:** QA-VIS-02, QA-WEB-05

### L03-0069 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Particle-driven is not the same as mesh-free.md`
- **Gist:** Particle data can still be drawn as meshes; a non-mesh brief must state its boundary and record data, drawing, motion source and shipped output.
- **Verdict:** CONSTRAINT
- **Applies to:** owner non-mesh rule (brief §1.2 rule 3); SpiderFX323U; C4 acceptance; QA-VFX-01
- **How:** Each FX row declares its representation (ParticleEmitter, Beam, Trail, flipbook on a particle) and its carrier (an invisible Part or Attachment); no visible MeshPart, SpecialMesh or union is created as an effect, while the copied train and track meshes are set dressing. Proposal for C8: extend QA-VFX-01 with a scan for mesh instances under the FX folders.
- **Check:** QA-VFX-01

### L03-0070 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros comparison clips - separate surface flow volume and reactive detail.md`
- **Gist:** Sampled publisher clips: surface-treatment density decides what costume and pose survive; check named landmarks through formation, peak and decay.
- **Verdict:** REFERENCE
- **Applies to:** contact stills C-10..C-14, C-25; SpiderFX323U hit stacks; C4, C8; QA-VIS-02
- **How:** Proposal for C8: each contact still carries a landmark checklist — Spider-Man's mask, the striking fist or sole, the target's head and chest, the planted foot — that must stay identifiable at the flare's formation, peak and decay frames. Hit responses stay local to the witness; the screen-wide warm flash is limited to C-25 (brief §6, S10b).
- **Check:** QA-VIS-02, QA-VFX-02

### L03-0071 · S14c, S15, S16
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Saros spawn - assemble a body and then release the image.md`
- **Gist:** A materialisation reads as ordered state changes with one job per layer; secondaries quiet before the reveal and residue never resembles an attack.
- **Verdict:** REFERENCE
- **Applies to:** S13 fan build-up, S14c stop, S15–S16 reveal; SpiderFX323U; C4; QA-VIS-01
- **How:** The stitch is a staged build (R1…L4 each adds one strand) resolved in the S16 image. Brake sparks die by 25.1 so the slump and the final image read with quiet secondaries (motes only), and the last dust puff off the beam end drifts down rather than outward, so it never reads as a new impact.
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0072 · global
- **Path:** `03 VFX\Cinematic Atlas\Studio VFX case studies\Twaff showcase - build a visual dialect before adding more detail.md`
- **Gist:** A creator showcase shows a moveset coheres through a few stable visual decisions while each move keeps its own verb.
- **Verdict:** REFERENCE
- **Applies to:** C4 effect law (brief §1.2 rules 3–6); SpiderFX323U; QA-VIS-01
- **How:** The cut's dialect is warm, never white: opaque cream webs, sparks as the only hard-edged marks, soft dust and motes. Each effect is reviewed without its name; the cab sparks at 17.60 must read as the train breaking (orange metal sparks under the cab), not as a new Spider-Man power.
- **Check:** QA-VIS-01

## 03 VFX\Cinematic Atlas\VFX and AI

### L03-0073 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\AI critique packets that separate observation from edits.md`
- **Gist:** Give an AI reviewer a controlled packet and precise question; separate observation, diagnosis and correction, and resolve disagreement with a targeted capture.
- **Verdict:** REFERENCE
- **Applies to:** C8 visual review; QA-VIS-01, QA-VIS-02, QA-VIS-04
- **How:** Extends L03-0004: the QA-VIS packet (spec revision, shot cameras, phase labels, stills at named frames) goes to a second reviewer without the builder's explanation; where the two disagree, Phase C captures the disputed interval again rather than averaging scores, and every finding cites a frame or interval.
- **Check:** QA-VIS-02

### L03-0074 · S07, S09, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Afterimage poses instead of smeared bodies.md`
- **Gist:** Show speed with a few sparse pose echoes at decisive silhouettes instead of long smears, never as a row of equally opaque clones.
- **Verdict:** SUPERSEDED
- **Applies to:** limb smears in S07, S09, S10a–S10b; brief §3.3; SpiderFX323U
- **How:** Superseded by brief §3.3: smear frames become short limb Trails, and copies of the body are the "cheap copy" look the owner rejected (see-through afterimages also removed for the Flash on 2026-10-17). Its compatible part survives: the real body must stay unmistakable, so smears stay short (L03-0040).
- **Check:** QA-VIS-02

### L03-0075 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Apparent thickness in translucent energy shells.md`
- **Gist:** A translucent energy shell looks thick through a firm rim, softer inner face, selective flow and ground contact, checked from outside and inside.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — shield and dome powers belong to other kits; the 323 cut has no translucent shell (the cocoon is opaque web).
- **Check:** —

### L03-0076 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Asymmetric silhouette grammar for violent energy.md`
- **Gist:** Give violent energy a silhouette grammar of forward wedges, one trailing mass and hooked fragments, so force direction reads in a single still.
- **Verdict:** REFERENCE
- **Applies to:** hit stacks at C-12, C-13, C-25 and the nose slam 17.50; SpiderFX323U; C4; QA-VIS-02
- **How:** Hits here are physical, not energy, but the grammar transfers: the spark burst at 17.00 is weighted along the kick's travel (toward the nose, screen-right) with a smaller back-spray, so a single still tells which side supplied the force; the slam sparks at 17.50 spray forward along the skid.
- **Check:** QA-VIS-02, QA-CAM-06

### L03-0077 · S04, S09, S13
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Beam compilers with endpoint and gradient validation.md`
- **Gist:** A beam generator must validate both scene-resident endpoints, curvature, width and gradient resolution, and plan for textures that fail to load.
- **Verdict:** CONSTRAINT
- **Applies to:** all web lines (W-A, W-P, W-V, W-Y1/2, W-Z, W-N1, W-S1..W-S10) via `SpiderWebs316`; SpiderDirector323 readiness (brief §9.8); C4, C7; QA-WEB-01, QA-WEB-02
- **How:** Every web's two endpoints are resolved before its fire time (the wrist from `W.wrist`, the anchor raycast in brief §4.6), and a missing anchor is a spec error at `new()`, never a silent world-origin line. The strand texture 80963139231692 and every FX texture id join the `ContentProvider:PreloadAsync` list so no line renders as a flat stripe.
- **Check:** QA-WEB-01, QA-WEB-02

### L03-0078 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Branch hierarchy for lightning crowns.md`
- **Gist:** A lightning crown needs one dominant route, a few forks and brief twigs with distinct persistence, leaving the owner's face and hands readable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — lightning powers belong to other kits; the 17.60 cab damage is sparks, not branching arcs.
- **Check:** —

### L03-0079 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Constraint briefs an effect generator can execute.md`
- **Gist:** Turn "make it spectacular" into an executable brief (purpose, anchors, phases, allowed representations, protected behaviour), demand a contradiction report, and prototype the riskiest assumption first.
- **Verdict:** REFERENCE
- **Applies to:** build order (brief §9.10: gate G1, camera-only slice); C7, C8; reconciliation (02 §6)
- **How:** The brief already prototypes the riskiest assumptions first (G1 train look-dev, then 22 camera shots with mannequins before any animation). Proposal for the lead: before Phase C, a second reader restates each chapter's deliverable and acceptance checks and lists contradictions, starting with the owner's Eclipse/Forge tool line versus the runtime composer (open question 1).
- **Check:** —

### L03-0080 · S16, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Continuity between cinematic effects and gameplay effects.md`
- **Gist:** Hand an effect from cinematic to gameplay as one event: keep source, direction and phase, plan an exit state, never replay a finished impact.
- **Verdict:** REFERENCE
- **Applies to:** fade and restore (28.00–28.50), server body return 27.50; SpiderDirector323, SpiderFX323U; C7; QA-LIF-02, QA-LIF-07
- **How:** The exit state is black: strands, cocoon and particles are removed under the cover (≥ 28.15), nothing from the cut survives into the gameplay view, and no hit effect replays on return; the server's damage at 17.00 is the only gameplay consequence, and bystanders see nothing (participant-only director).
- **Check:** QA-LIF-02, QA-LIF-07

### L03-0081 · S13, S14a, S14b, S16
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Curve resampling for parameterized energy paths.md`
- **Gist:** When a path changes length, choose deliberately between a fixed number of samples and fixed spacing, or decorations bunch, stretch or pop.
- **Verdict:** REFERENCE
- **Applies to:** stitch strands W-S1..W-S10; `SpiderWebs316` line rendering; C4; QA-WEB-05, QA-VIS-02
- **How:** The Blender node is not used, but the choice matters for the stitch: after sticking, each strand lengthens with the train's travel (≈ 130 studs for R1 between 20.70 and 24.95). Proposal for C4: confirm offline whether `SpiderWebs316` keeps texel spacing or stretches a lengthening line, and judge the strands at the S14b and S16 distances; the module itself stays unchanged (brief §9.1).
- **Check:** QA-WEB-05, QA-VIS-02

### L03-0082 · S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Depth stacks for planar explosion illusions.md`
- **Gist:** Fake a volumetric burst with a few complementary planes at deliberate depths, each with its own role, within a declared camera envelope.
- **Verdict:** REFERENCE
- **Applies to:** S10b hit stack at K (17.00) under the push-in and pull-back; SpiderFX323U; C4; QA-VIS-02
- **How:** The cut has no explosion, but the S10b camera moves through the contact, so the stack's layers sit at different depths around K (the flare just in front of the chest toward the lens, the ring in the chest plane, sparks spreading behind) and give parallax instead of one flat card; camera-facing particles avoid exposed edges.
- **Check:** QA-VIS-02

### L03-0083 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Dissolve as a moving frontier.md`
- **Gist:** A dissolve reads when a frontier travels through the form and leaves a changed state; the representation must be one the platform actually supports.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-MESH-VFX — dissolves need material or mesh-piece tricks; nothing in 323 dissolves (strands snap or sag, and the fade covers the restore).
- **Check:** —

### L03-0084 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Effect manifests with stable identifiers and explicit units.md`
- **Gist:** Describe an effect as a versioned manifest with stable ids and explicit units, separate authored constants from runtime state, and reject unknown or ambiguous fields.
- **Verdict:** CONSTRAINT
- **Applies to:** `SpiderData323` schema (brief §9.3: `version = 323`, seconds, studs, degrees); C7 validator; QA-CON-02
- **How:** The spec mixes units in two places: `holds` pairs a time in seconds with a length in frames, and key layers carry `hold = frames`. C7 names the unit of every numeric field, validates those two as integers 1–3, rejects unknown fields and wrong versions, and keeps live instances (actors, handles) out of the data module.
- **Check:** QA-CON-02, QA-LIF-01

### L03-0085 · S09, S14a, S14b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Elastic recoil in magical constructs.md`
- **Gist:** A construct's recoil should flex around a stable anchor and stay subordinate, never crossing the opponent as if it were a second attack.
- **Verdict:** REFERENCE
- **Applies to:** web snaps and releases: W-V release 15.20, L1 snap 22.90, R1 snap 23.65, yank vibration; SpiderFX323U; C4; QA-WEB-04
- **How:** Webs are the cut's elastic constructs: the wrist end stays anchored while the strand flexes. A snapped or released line whips back toward its own wall, away from both bodies; web V's release whip at 15.20 keeps QA-WEB-04's 1-stud clearance from the target, so it never reads as a hit.
- **Check:** QA-WEB-04, QA-VIS-02

### L03-0086 · S07, S10a, S12b, S13
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Energy transfer joints and contact sockets.md`
- **Gist:** Design where energy meets a body or surface: align to the hand, orient caps to the normal, and decide what happens if the owner vanishes.
- **Verdict:** CONSTRAINT
- **Applies to:** web origins (`W.wrist`) and ends: wall splats (normal from the raycast), lines stuck to the target (W-P 10.75, W-Y1/2 16.10, W-N1 20.12); SpiderFX323U; C4; QA-WEB-01, QA-WEB-02
- **How:** Every web starts at the arm's lower end via `W.wrist`, so the line stays joined through the S13 arm snaps; wall splats use the raycast normal, never camera-facing; lines stuck to the target attach to its Torso with an offset (`to = {actor, part, off}`), so they follow the 16.20 stagger instead of hanging at a world point.
- **Check:** QA-WEB-01, QA-WEB-02

### L03-0087 · S04, S08b, S09, S10b, S14c
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Environmental response without fabricated destruction.md`
- **Gist:** Environmental responses (dust, glow, marks) should come from real surfaces and follow the event, without implying destruction the game does not perform.
- **Verdict:** CONSTRAINT
- **Applies to:** roof dust (5.10, 15.60, 17.30), toe sparks on the undercarriage (S08b), stomp sparks 14.75, slam sparks 17.50, brake sparks, beam-end dust 24.95; SpiderFX323U; C4; QA-VIS-02
- **How:** Each response is cosmetic and emitted from a real surface along its normal: metal sparks on the cars, dust on the roof and the beam end, nothing in mid-air. The train and city show no dents, cracks or debris; the cab "breaks" only through sparks and sound (17.60), in keeping with the kid-friendly impact rule (brief §3.5).
- **Check:** QA-VIS-02

### L03-0088 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Flipbook temporal sampling and atlas assembly.md`
- **Gist:** Pick flipbook frames around phase landmarks, keep master frames, record the time-to-cell mapping, and respect OneShot's lifetime-spanning playback.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no atlas is authored for 323; the OneShot-lifetime point is applied at L03-0048 and the acceptance checks at L03-0006.
- **Check:** —

### L03-0089 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Fragment velocity families that explain force.md`
- **Gist:** Split debris into families (heavy carriers, medium links, fine agitation) so force reads; fine bits must not outrun the attack or fake contacts.
- **Verdict:** REFERENCE
- **Applies to:** hit-stack sparks at C-12, C-13, C-25 (≤ 26 at scale 1.45, brief §9.9); SpiderFX323U; C4; QA-VFX-04, QA-VIS-02
- **How:** Proposal for C4: the C-25 spark budget is split into three families — a few heavy carriers along the kick's travel, a medium group in a cone around it with shorter life, and fine short-lived sparks — with no spark travelling past Spider-Man's body or reading as a second hit. The burst is reviewed with sound off.
- **Check:** QA-VFX-04, QA-VIS-02

### L03-0090 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Generated concepts versus approved runtime textures.md`
- **Gist:** AI-generated images and videos are concepts, not runtime textures; a usable texture needs a defined role, clean alpha, stable framing and a verified consumer.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no generated media or new textures in 323 (brief §1.3); see L03-0003.
- **Check:** —

### L03-0091 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Geometry Nodes graph contracts and version probes.md`
- **Gist:** Treat an AI-written Geometry Nodes graph as an interface with named inputs and outputs, probe the installed version first, and fail closed on missing nodes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no Geometry Nodes or Blender stage in 323.
- **Check:** —

### L03-0092 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\INDEX.md`
- **Gist:** Index of forty VFX construction and AI-authoring studies, with the primary sources consulted and their version limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0073…0113; its class-specific facts (e.g. ColorGradingEffect parenting) are carried at L03-0094.
- **Check:** —

### L03-0093 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Interrupted effect endings as authored states.md`
- **Gist:** Design separate endings for success, cancellation and anchor loss; essential cues end promptly, harmless residue may fade, and replacement actors stay untouched.
- **Verdict:** CONSTRAINT
- **Applies to:** interruption paths (brief §1.3, §9.7, §9.8); SpiderDirector323 `_restore`, SpiderFX323U; C7; QA-LIF-03
- **How:** On server `Stop`, actor removal, respawn or an `Update` error, camera and control restore at once and every cut object is removed; the restore unhides only the parts this director hid (held by reference), never a respawned character. Proposal for C7: a non-error interrupt hides the instant cut behind a 0.2 s black cover instead of a hard pop.
- **Check:** QA-LIF-03, QA-LIF-05

### L03-0094 · S06, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Lens artifacts confined to cinematic purpose.md`
- **Gist:** Use lens treatments only where a shot needs them, respect each post-effect class's placement rules, restore exactly, and never make vital cues depend on them.
- **Verdict:** CONSTRAINT
- **Applies to:** Bloom, ColorCorrection, S06 depth of field, vignette (brief §4.5, §6 S06); SpiderDirector323; C4, C7; QA-LIF-02, QA-VFX-04
- **How:** The director creates and tags its own post instances, restores exactly those and the saved Lighting values, and leaves CinemaPost132's or the map's effects alone. Depth of field exists only in S06 (8.00–9.25); the coming fist is also told by the head turn and the camera, so the beat survives Low graphics without DOF.
- **Check:** QA-LIF-02, QA-VFX-04

### L03-0095 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Luminous cores with readable internal structure.md`
- **Gist:** Brightness erases structure: give hot effects a compact peak, coloured body and darker interval, check grayscale, and keep the peak frame brightest.
- **Verdict:** CONSTRAINT
- **Applies to:** hit flares and the hit light at C-25 (PointLight peak 2 for 0.3 s), bloom threshold ≥ 1.25 (owner rule 6); SpiderFX323U; C4; QA-VFX-02, QA-VFX-04
- **How:** The C-25 flare has a small warm core inside an orange body, never a white patch; stills at frames 1019–1021 are checked in grayscale and the peak frame must outshine both neighbours. Bloom is not relied on to reveal the flare's edge, and Low graphics keeps the same hierarchy.
- **Check:** QA-VFX-02, QA-VFX-04

### L03-0096 · S14c, S15
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Material transitions from flame to smoke to ash.md`
- **Gist:** End fire by changing material over time, flame to smoke to sparse remnants, from the same place and direction, so residue reads harmless.
- **Verdict:** REFERENCE
- **Applies to:** brake sparks ending at 25.1, `steam` cue at 25.00, beam-end dust; SpiderFX323U; C4, C5; QA-VIS-02
- **How:** There is no fire, but the stop ends a hot effect. Proposal for C4: as the sparks die (24.95–25.10), a thin pale wisp rises from the same point under the nose, matching the 25.00 `steam` cue, and fades by 26.0 — low in contrast, never covering the stop silhouette (brief §11.4).
- **Check:** QA-VIS-02

### L03-0097 · S07, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Negative space channels inside radial bursts.md`
- **Gist:** Design a burst's empty channels first — attacker to contact, around the target's outline, between lobes — so the action stays findable from every view.
- **Verdict:** CONSTRAINT
- **Applies to:** hit stacks at C-10..C-14, C-25; brief §11.4 (effects never cover a contact); SpiderFX323U; C4; QA-VIS-02
- **How:** Each hit stack keeps a clear channel along the strike line (fist or sole to the witness) and around the target's head and torso outline; no flare or spark lobe sits in that channel at the contact frame. C4 checks the 17.00 frame from the S10b camera and from one oblique view, so the gap does not close off-axis.
- **Check:** QA-VIS-02, QA-ANI-10

### L03-0098 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Offline lints for effect artifact readiness.md`
- **Gist:** Lint effect artifacts offline (structure, resources, lifecycle, assumptions, review status), parse code with a real parser, and prove the lint against broken fixtures.
- **Verdict:** CONSTRAINT
- **Applies to:** chapter Lua tables (`camera.shots`, `actors`, `webs`, `fx`, `Q.Spider323`); C1, C4, C5, C7 acceptance; QA-AUD-01, QA-CON-02
- **How:** Before Phase C, every chapter table is checked with a Luau parser, not by eye, and a readiness report lists structure, resources (each texture id exists in `VFXTextures181`, each sound id in the Sound135 bank or the VO attributes), lifecycle (every row ends) and review status as separate lines; known-bad fixtures prove the lint fails.
- **Check:** QA-AUD-01, QA-CON-02

### L03-0099 · S10b, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Parameter search with fixed cameras and controlled variants.md`
- **Gist:** Search parameters in a small, explainable family with fixed camera, timing, background and seed, criteria set beforehand, and robustness re-checked across seeds and cameras.
- **Verdict:** REFERENCE
- **Applies to:** Phase C effect tuning (build order step 6); SpiderFX323U; C4, C8; QA-VIS-02
- **How:** When Phase C tunes an effect value (the C-25 spark scale 1.45, flare size, ring end size), it varies that one parameter from the S10b shot camera plus one oblique check camera, against criteria fixed beforehand (contact visible, never white, cleared by the end of the hold), and logs the chosen value in the build log.
- **Check:** QA-VIS-02

### L03-0100 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\ParticleEmitter compilers with bounded property contracts.md`
- **Gist:** Compile emitters from an allowlisted contract: separate continuous layers from bursts, key bursts to event ids, state follow behaviour, verify asset readiness.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderFX323U emitter recipes and `fx` rows; C4, C7; QA-VFX-03, QA-LIF-02
- **How:** Bursts are `Emit(n)` calls keyed by event id and fired once per run; continuous layers set `Rate` and `Enabled` from their row's window and are disabled and cleared at its end; each row states whether particles follow the carrier (`LockedToPart`, for train- and body-space effects, see L03-0037) or stay in the world; only allowlisted properties are written.
- **Check:** QA-VFX-03, QA-LIF-02

### L03-0101 · S13, S14a, S14b, S14c
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Phase portraits for charging resonance.md`
- **Gist:** Escalate a charge through several coordinated variables rather than scale alone, keep the release distinct from any pulse, and design a clean transition into release.
- **Verdict:** REFERENCE
- **Applies to:** the strain build B13–B14 (20.65–25.25); SpiderFX323U, CinemaCues264.Q.Spider323; C4, C5; QA-VIS-01
- **How:** There is no charge effect, but the strain is built the same way: each stage advances a different variable — strand count in S13, brake-spark rate and screech level in S14a, snaps and re-fires in S14a–S14b — and the release is the hush at 24.83 and the stop at 24.95, unlike any earlier pulse.
- **Check:** QA-VIS-01, QA-AUD-03

### L03-0102 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Procedural cross sections and taper preservation.md`
- **Gist:** A curve-built mesh needs an explicit cross-section and taper, or it twists, collapses or reads as the wrong material even with a correct centerline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Curve to Mesh geometry; 323 builds no effect meshes (web strands come from `SpiderWebs316`).
- **Check:** —

### L03-0103 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Reference evidence cards before effect reconstruction.md`
- **Gist:** Before rebuilding a reference effect, record an evidence card of source, version, interval, review mode, camera motion, landmarks and open questions.
- **Verdict:** CONSTRAINT
- **Applies to:** reference receipts (owner rule 11; brief §3.3); C6 and every chapter's receipts; QA-VIS-02
- **How:** Every receipt row carries the card's fields: source and version, interval or frame file, review mode (memory for M1–M5 and M7; sampled frames for the SM2 reveal and Rivals sheets), camera motion noted apart from subject motion (e.g. the SM2 swing frames), the landmarks used, and what stays unknown.
- **Check:** QA-VIS-02

### L03-0104 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Regression galleries and evidence-based promotion.md`
- **Gist:** Promote effects through labelled evidence states (proposal, offline render, export, isolated preview, reviewed gameplay), keep baselines and failures, and never average away blocking defects.
- **Verdict:** REFERENCE
- **Applies to:** evidence pack `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`, build log (brief §12); C8; QA-VIS-02, QA-VIS-03
- **How:** Each item in the evidence pack is labelled spec/proposal, harness probe, Edit-preview still or Play capture; the teardown's v319 measurements remain the baseline for comparison, and rejected captures stay with their reason instead of being overwritten.
- **Check:** QA-VIS-02, QA-VIS-03

### L03-0105 · global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Resumable authoring after failed tool calls.md`
- **Gist:** Checkpoint authoring stages with evidence; after a failed or timed-out call, inspect actual state before retrying so nothing is doubled or deleted.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C build slices (brief §9.10), backups `UltimateBackups/<Name>_pre323s`, build log; C7; QA-LIF-04, QA-CON-04
- **How:** Each slice is logged in `build log.md` with what now exists; after a failed or timed-out Studio call (or a Studio crash), Phase C re-reads the place — do the `_pre323s` backups and the 323 modules exist, how many copies — before retrying, and its creation steps replace by name rather than duplicate.
- **Check:** QA-LIF-04, QA-CON-04

### L03-0106 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Simulation caches and baked output provenance.md`
- **Gist:** Treat a simulation bake as a derived artifact with recorded scene revision, range, settings and output, and never mix stale and fresh cache frames.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — no simulation or bake in 323 (runtime composer; the Euler-bake lesson is at L03-0034).
- **Check:** —

### L03-0107 · S02, S14a, global
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Stable point identity for deterministic variation.md`
- **Gist:** A seed gives stable variation only when the elements receiving random values keep stable identities; never change seed and the tested parameter together.
- **Verdict:** CONSTRAINT
- **Applies to:** body `noise` layers (breathing S02, tremble S14a, wind flutter; `seed` field, brief §9.3); SpiderChoreography323; C2, C7; QA-ANI-01
- **How:** Each noise layer derives its sine phases from (seed, layer id, joint), not from list position, so adding or reordering a layer in Phase C leaves the S14a tremble (0.6° at 9 Hz) and the S02 breathing unchanged; any re-tuning changes either the seed or the amplitude, never both in one revision.
- **Check:** QA-ANI-01

### L03-0108 · S05–S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Style grammar for heroes sharing one color.md`
- **Gist:** Heroes sharing a colour need identity from contour, motion, edge texture, organisation and ending behaviour; test with a shared neutral colour before restoring the palette.
- **Verdict:** REFERENCE
- **Applies to:** look-alike targets (brief §3.5: warm key on Spider-Man, cool rim on the target); C2, C3, C4; QA-VIS-01
- **How:** When the target is itself a Spider-Man skin, hue cannot separate the fighters. Besides the warm and cool lights, they keep distinct motion grammars — Spider-Man's web-led arcs and crouches against the target's grounded TacPack stance and slash — and only Spider-Man produces webs. C8 reviews one run with a Spider-Man target.
- **Check:** QA-VIS-01

### L03-0109 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Texture pass baking without accidental lighting.md`
- **Gist:** Decide what each baked map represents, keep lighting out of albedo, and verify target images and conventions rather than trusting a successful bake.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — texture baking; 323 reuses existing textures and materials (brief §1.3, §4.3).
- **Check:** —

### L03-0110 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Torsion and release in vortex columns.md`
- **Gist:** A vortex reads as one twisting volume when rotational phase varies with height around a stable axis, releasing stored twist outward.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — vortex powers; nothing in the train cut twists or spirals.
- **Check:** —

### L03-0111 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Trail compilers with path probes and reset fixtures.md`
- **Gist:** A trail plan must describe recorded history: attachment pair, lifetime, discontinuity policy and reset on relocation or reuse, proven with path fixtures.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the trail reset and relocation rule for the doubles is applied at L03-0043.
- **Check:** —

### L03-0112 · S04, S06
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\Traveling pressure fronts across geometry.md`
- **Gist:** A pressure wave should advance as one coherent front with local responses only on real surfaces, never a flat ring sliding through steps.
- **Verdict:** REFERENCE
- **Applies to:** roof dust ring at the 5.10 landing, S06 sense ripple; SpiderFX323U; C4; QA-VIS-02
- **How:** The 5.10 roof dust ring lies on a roof only about 7 studs wide (ROOF_HW ≈ 3.2–3.8), so it stays smaller than the roof or is emitted as dust along the surface, never a flat disc hanging past the edges; the sense ripple is an airborne cue around his head and touches no geometry.
- **Check:** QA-VIS-02

### L03-0113 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX and AI\VFXForge capability verification without invented commands.md`
- **Gist:** Research VFX Forge as zilibobi's plugin, keep publisher claims, local package, active plugin and runtime module as separate records, and never invent commands.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same Forge identity and verification content as L03-0009; Forge is not used in 323.
- **Check:** —

## 03 VFX\Cinematic Atlas\VFX appearance refinement lab

### L03-0114 · S07, S09, S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A stronger trail body can compete with its moving head.md`
- **Gist:** A heavier trail body competes with the moving head that marks the current position; give each layer one job and keep the active cue dominant.
- **Verdict:** REFERENCE
- **Applies to:** limb smears (heel, uppercut, somersault, kick) and the fist blur; SpiderFX323U; C4; QA-VIS-02
- **How:** The limb is the "head": each smear Trail starts narrower than the limb it follows and thins toward its tail, so at the contact frames (624, 675, 1020) the fist or sole stays the most prominent shape and the smear only shows where it came from.
- **Check:** QA-VIS-02

### L03-0115 · S04, S08b, S12b
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\A wider streak can make its beads more obvious.md`
- **Gist:** Widening a segmented trail made it fuller but left the beads; width answers thinness, not discontinuity, which needs a different construction.
- **Verdict:** REFERENCE
- **Applies to:** wind streaks (≤ 45/s, double rate from 17.60), roof-edge streaks in S05 and S08b; SpiderFX323U; C4; QA-VFX-03
- **How:** Wind streaks are built as single velocity-aligned, stretched particles rather than chains of round dots; if they read as beads at 36–54 studs/s, C4 changes the construction (orientation, squash, texture) instead of making them larger.
- **Check:** QA-VFX-03, QA-VIS-02

### L03-0116 · S10b
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\An unchanged cleanup clock can have a different visible tail.md`
- **Gist:** A wider effect seemed to linger with unchanged lifetime; log separately when the source stops, when attention is released and when cleanup ends.
- **Verdict:** REFERENCE
- **Applies to:** C-25 hit stack (17.00) and the nose-slam burst (17.50); SpiderFX323U; C4; QA-VIS-02
- **How:** Proposal for C4: each stack row records three endings — contact over (17.05, after the hold), attention released, cleanup done (≤ 1.5 s). The C-25 flare and ring release attention by about 17.40, so the 17.50 slam burst reads as the next event rather than a continuation.
- **Check:** QA-VIS-02, QA-VIS-03

### L03-0117 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\Ask an AI appearance assistant for a comparison and a verdict.md`
- **Gist:** Give an AI appearance task one defect and one constrained change, demand a comparison able to disprove it, and report mixed verdicts visually.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the one-change, report-the-failure discipline is applied at L03-0052 (and L03-0004).
- **Check:** —

### L03-0118 · —
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\INDEX.md`
- **Gist:** Index of the trail-width appearance lab: one width change, fuller but still beaded, contrast unresolved.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0114…0117, 0119 and 0120.
- **Check:** —

### L03-0119 · S07, S10b, S11b
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\More coverage does not solve a weak light-background tail.md`
- **Gist:** More coverage did not rescue a pale tail on a light field; contrast is a value problem, and LightEmission blends rather than illuminates.
- **Verdict:** REFERENCE
- **Applies to:** residues (dust, spark tails, rings) over the golden-hour sky and sunlit facades; SpiderFX323U; C4; QA-VFX-04, QA-VIS-02
- **How:** C4 judges residue visibility on the cut's real backgrounds (sunlit west facades in S07, sky in S10b and S11b), not neutral grids, and fixes a faint tail through value or colour rather than size; spark LightEmission is a blend choice, and the bodies are lit at 17.00 only by the warm PointLight (peak 2 for 0.3 s).
- **Check:** QA-VFX-04, QA-VIS-02

### L03-0120 · S12a, S14b, S16
- **Path:** `03 VFX\Cinematic Atlas\VFX appearance refinement lab\The same width reads differently after minification.md`
- **Gist:** Effects read differently when small; judge at real display size, keep native evidence too, and let quality tiers preserve meaning, not just scale down.
- **Verdict:** REFERENCE
- **Applies to:** Low graphics tier (brief §9.9: halved particles, no hit light, `W.lowFn`); small-subject shots S12a, S14b, S16; C4, C8; QA-VIS-02, QA-VFX-04
- **How:** Low graphics halves counts but keeps each stack's core and directional body and every strand of the fan. C8 reviews stills at the real screen size (a 1080p frame and a small 4:3 frame) as well as native crops, especially S12a's running figure and the strands in S14b and S16.
- **Check:** QA-VIS-02, QA-VFX-04

## 01 Cutscenes\Cinematic Atlas\Visual studies

### L03-0121 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Doctor Fate - gesture symbol and dimensional layering.md`
- **Gist:** Sampled trailer stills show Doctor Fate's magic at hand, body and emblem scales in several colours, so one preset cannot describe it.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — magical sigil scales for Doctor Fate; the transferable ring caution is taken from his dossier at L03-0012.
- **Check:** —

### L03-0122 · S05, S10a
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Gemini Skins - separating costume identity from active energy.md`
- **Gist:** Sampled showcase stills separate persistent costume accents from temporary action energy; a broad ground-level field must not hide feet and contact points.
- **Verdict:** REFERENCE
- **Applies to:** roof-level wind streaks and dust in S05 and S10a; the cool target rim light; C-05..C-08, C-21..C-24; SpiderFX323U; C4; QA-ANI-05, QA-VIS-02
- **How:** Roof-edge wind streaks and drifting dust stay beside and below the soles, so the target's plants (6.60, 6.95) and the run steps (16.30, 16.45) remain visible. The target's cool rim PointLight reads as lighting on the costume, never as an energy aura.
- **Check:** QA-VIS-02

### L03-0123 · S08a, S10b, S11a
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Honor and Glory - heavy silhouettes and shield readability.md`
- **Gist:** Sampled film stills: weight reads from mass hierarchy, support changes, compression and settling rather than slow motion; shields stay readable locally.
- **Verdict:** REFERENCE
- **Applies to:** the hammer (12.95), the target's landing (13.25), the finisher (17.00) and the slam (17.50); C2, C3; QA-VIS-01
- **How:** Heaviness comes from support and compression, never slowed time: the target lands in a planted crouch at 13.25 and Spider-Man's `THREE_POINT_LAND` at 17.30 compresses and settles. Review follows its order — effects off, then the primary effect only, then the secondaries — and each step must still show the support foot, attack direction and recovery.
- **Check:** QA-VIS-01

### L03-0124 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\INDEX.md`
- **Gist:** Index of four detailed sampled visual studies and six scouting cards.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0121…0123 and 0125…0131.
- **Check:** —

### L03-0125 · S12a
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Metroid Dread - small playable silhouettes and clear threat contrast.md`
- **Gist:** Sampled trailer stills: a small figure stays identifiable when one strong cue survives and effects leave its silhouette clear.
- **Verdict:** REFERENCE
- **Applies to:** S12a wide crossing (19.10–19.90); cab sparks after 17.60; C1, C4; QA-CAM-05, QA-VIS-02
- **How:** In S12a Spider-Man is a small running figure: the trailing cab sparks stay behind and below the nose car, never over the Mid roof where he runs, and his red and blue suit against the light-silver roof is the one strong cue; C1 keeps him inside the action-safe frame.
- **Check:** QA-CAM-05, QA-VIS-02

### L03-0126 · S04, S10a, S14b
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Still Here - ribbon identity and controlled brightness.md`
- **Gist:** Sampled film stills: a ribbon reads through a broad directional body with sparse strands and gaps, and white flashes stay brief and bounded.
- **Verdict:** REFERENCE
- **Applies to:** web lines W-A, W-Y1/2, stitch fan; `SpiderWebs316`; C4; QA-WEB-01, QA-VIS-02
- **How:** Webs are the cut's ribbons and face its review questions: W-A's origin, direction and anchor read before the taut at 4.40 against the sky; the target stays readable while the twin lines cross its chest (16.05–16.80); the line recovers its shape after the 16.20 yank; and Low graphics (`W.lowFn`) keeps the broad curve.
- **Check:** QA-WEB-01, QA-VIS-02

### L03-0127 · S02, S03, S04
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Call - turning a small ignition into directional flight.md`
- **Gist:** Sampled film stills: a launch escalates from a small face cue to a distant positional beat to a flight shape aligned with the body.
- **Verdict:** REFERENCE
- **Applies to:** B2–B4 (1.70–5.35); C1, C2; QA-VIS-01
- **How:** The leap follows the same escalation: small commit cues (the 1.85 head snap, the 2.20 rise), a positional beat (S03's inverted frame shows the tower edge and the train below), then one vector shared by body, web A and the follow camera in S04. Its four markers map to rise 2.20, last contact 2.70, swan hold 3.30–3.60 and web A at 4.25.
- **Check:** QA-VIS-01, QA-ANI-14

### L03-0128 · S07, S10a, S13
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Hex - graphic magic that follows a readable gesture.md`
- **Gist:** Sampled film stills: an effect reads when it grows from a readable hand gesture, keeps empty space, and decays outline and core differently.
- **Verdict:** REFERENCE
- **Applies to:** every web fire (W-P 10.70, W-Y1/2 16.05, stitch R1…L4 20.70–22.10); C2, C4; QA-WEB-01
- **How:** The gesture leads the line: each web fires only after the arm has reached its pointing pose, a frame or two before `fire`, so in S13 every arm snap from `TS_BRACE` is seen before its strand appears; a line never seems to start behind the wrist.
- **Check:** QA-WEB-01, QA-VIS-02

### L03-0129 · S01–S03, S11b, S16
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\The Witcher 4 tech demo - visual continuity across world scales.md`
- **Gist:** Sampled tech-demo stills: changes of scale stay followable when one anchor — a hero, prop, route or landmark — links close detail to wide views.
- **Verdict:** REFERENCE
- **Applies to:** scale changes S01→S02→S03, S11b, S14b, S16; C1; QA-VIS-01
- **How:** The train and its beam are the anchor across every scale change: S02 shows the roof sliding in from the north below the perch, S03's inverted frame keeps the train as its ceiling, S11b follows the beam to its end, and S16 cranes up from the hero at the nose to the full fan.
- **Check:** QA-VIS-01

### L03-0130 · —
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Warframe 1999 gameplay trailer - effect density in occupied scenes.md`
- **Gist:** Sampled trailer stills raise the density question: add effect layers one at a time and record the first that hides the target or attack direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the add-one-layer-at-a-time density test is applied at L03-0068.
- **Check:** —

### L03-0131 · S05, S06, S07
- **Path:** `01 Cutscenes\Cinematic Atlas\Visual studies\Welcome to Noxus - alternate action and political staging.md`
- **Gist:** Sampled film stills: alternate wide spatial context with precise hand or face detail, setting up route before gesture and returning to explain results.
- **Verdict:** REFERENCE
- **Applies to:** S05 (side-on two-shot), S06 (close orbit), S07 (long-lens side-on); C1; QA-VIS-01
- **How:** Act II follows that rhythm: S05 establishes the distance and the lunge route side-on from the east, S06 goes close on his head and the fist, and S07 returns to the side-on two-shot so the slip's result (him west, the target off balance) is explained before the exchange.
- **Check:** QA-VIS-01, QA-CAM-06

## 04 Characters and Pop Culture\Directed Production\Character Direction

### L03-0132 · S02, S04
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\01 Batman - direct the approach before the gadget.md`
- **Gist:** Batman study (sampled stills): show the decision before the gadget, give the grapple a chosen anchor, and ledger a descent into supported landing.
- **Verdict:** REFERENCE
- **Applies to:** S02 head snap 1.85; W-A (4.25); landing C-04 (5.10–5.35); C1, C2; QA-ANI-05, QA-WEB-02
- **How:** Decision before gadget: the head snaps to the train at 1.85 before the body rises, and at 4.25 the left arm reaches toward an anchor the S04 aim has already brought into frame. The landing is ledgered the same way: airborne until 5.10, first contact right palm and both soles, declared skid to 5.25, supported `READY` from 5.35.
- **Check:** QA-ANI-05, QA-ANI-06

### L03-0133 · S10a, S10b, S11b, S12a
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\02 Flash - speed needs a geography reset.md`
- **Gist:** Flash study (sampled stills): speed must show start, route, target and end with a wide geography reset, and the final punch stays full speed.
- **Verdict:** REFERENCE
- **Applies to:** finisher S10a–S10b; Act III speed passage S11b–S12b; C1; QA-VIS-01, QA-CAM-06
- **How:** The C-25 kick plays at full speed (owner: no slowed final hit); its readability is spent before (S10a's yank and run) and after (the 3-frame hold and pull-back). In the runaway, S11b shows the destination (the track end) and S12a resets geography on the crossing span, left to right, before S12b's close follow.
- **Check:** QA-VIS-01, QA-CAM-06

### L03-0134 · S10b, S14c, S15, S16
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\03 Superman - flight separation and ethical framing.md`
- **Gist:** Superman study (sampled stills): heroics need an objective beyond domination, contact with minimal overlap, and an ending on what was protected.
- **Verdict:** REFERENCE
- **Applies to:** B11–B16 stakes and ending; C-25 separation; C3, C6; QA-ANI-12
- **How:** The cut's ethical shape follows it: after the fight is won the stakes become the runaway train, so the stop is the climax, the enemy ends cocooned and safe (25.60), and S16 frames what was saved rather than the beaten foe. Bodies overlap only at contacts and separate cleanly after (QA-ANI-12 ≤ 0.2 studs elsewhere).
- **Check:** QA-ANI-12, QA-VIS-01

### L03-0135 · S04, S09, S12b
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\04 Hulk - land somewhere meaningful.md`
- **Gist:** Hulk study (sampled stills): force needs a destination; plan landing place, facing and footprint, never snap the root afterwards, order impact layers after contact.
- **Verdict:** REFERENCE
- **Applies to:** landings at 5.10 (behind the target, facing south), 15.60 (ten studs north of the target, facing south), 20.30 (nose front edge); C2, C4; QA-ANI-03, QA-ANI-05
- **How:** Each landing's facing is reached in the air (the tuck flip, the back-tuck, the zip), never by a root turn after touchdown, which QA-ANI-03 would catch. Landing effects follow contact, then dust, then settling, with nothing born before the contact frame and dust kept off the palm and soles.
- **Check:** QA-ANI-03, QA-ANI-05

### L03-0136 · S04, S09, S12b, S13
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\05 Spider-Man - web anchors and action handoffs.md`
- **Gist:** Spider-Man study (sampled Rivals stills): show each anchor before relying on it, chain web, tension, release and arrival, and ledger every web.
- **Verdict:** APPLIED
- **Applies to:** W-A, W-V, W-Z, W-S1..W-S10; spec `webs` rows; C-16, C-20; SpiderChoreography323 `look`; C1, C2, C4; QA-WEB-01..04
- **How:** Every web row is the note's ledger (hand, anchor, fire, stick, taut, release, cleanup) and moves with its event if Phase C shifts a flexible time. S04's aim blend shows anchor A before the swing; the line never lengthens while taut. Proposal for C1: S09's camera cannot see web V's west-wall anchor, so blend the aim about 25 % toward it at 14.55–14.70 as a witness. During the flips the head leads toward the landing ahead of the torso.
- **Check:** QA-WEB-02, QA-WEB-03

### L03-0137 · S07
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\06 Wolverine - pressure with readable recovery.md`
- **Gist:** Wolverine study (sampled stills): pressure needs a different intention per strike, a stable camera reference, distinct active and recovering arms, and weight-bearing steps.
- **Verdict:** REFERENCE
- **Applies to:** S07 exchange (jab 9.40, cross 9.70, heel 10.40); C-10..C-12; C1, C2; QA-ANI-05, QA-ANI-10
- **How:** The S07 phrase carries three intentions — the jab tests the guard, the cross follows the opening, the heel commits and breaks it — under one side-on camera without per-blow orbits. At 9.70 the right arm visibly recovers while the left extends, and each step-in plants before the root uses it.
- **Check:** QA-ANI-05, QA-ANI-10

### L03-0138 · S07, S10a, S12b, S13
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\07 Iron Man - direct the weapon system.md`
- **Gist:** Iron Man study (sampled stills): technology reads as a system when each weapon answers a visible situation, with commitment scaled and exact origins.
- **Verdict:** REFERENCE
- **Applies to:** the web kinds as Spider-Man's tool set; `hand` constraints; C2, C4; QA-WEB-01
- **How:** Each web kind solves one visible problem — A travels, P pulls the guard open, V escapes, Y1/Y2 set up the finisher, Z reaches the front, N1 secures, S1–S10 brake — and the body's commitment scales with it: a wrist flick for the pin, the 18° lean-back for the two-hand yank at 16.20, `TS_BRACE` for the stitch.
- **Check:** QA-WEB-01, QA-VIS-01

### L03-0139 · S05, S15
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\08 Omni-Man - held threat and the cost of motion.md`
- **Gist:** Omni-Man study (sampled stills): a held image stays active through unequal intention and distance; constant idling kills hierarchy, and the burst must change relationships.
- **Verdict:** REFERENCE
- **Applies to:** S05 standoff (5.35–8.00), S15 (25.25–26.55); C2, C3; QA-VIS-01
- **How:** In S05 only one actor makes news at a time: the wrist flick (6.20–6.50) while the target holds `StanceA`, the target's steps (6.60, 6.95) while Spider-Man holds, the head tilt at 7.00; noise layers stay under 2°. The lunge at 7.75 cashes the standoff in by changing the distance.
- **Check:** QA-VIS-01

### L03-0140 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\09 Larfleeze - possessive acting without an orange recolor.md`
- **Gist:** Larfleeze study (static cover only; the animation lead was unavailable): make possession readable before power, and the mesh-construct exception stays Green Lantern's alone.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — possessive prop acting for a candidate hero; nothing in the train cut depends on it.
- **Check:** —

### L03-0141 · global
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\10 Source ledger and character acceptance brief.md`
- **Gist:** Source ledger for the character studies (all sampled stills) plus a production prompt: objective first, per-phrase ledger, effects-off pass, target-side review.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts for the Rivals trailer (`Character Direction/Media/sP5IMuE_wCM.mp4`); brief §7.1 spine; C2, C3, C8; QA-VIS-01
- **How:** Receipts citing the Rivals Spider-Man trailer say "sampled stills" unless a writer views it at normal speed. Its per-phrase fields (attention target, support, root owner, prop, VFX origin, consequence, recovery) extend the brief §7.1 table, and C8 adds a target-side review. Its "block in Eclipse" step is superseded by brief §1.3 and §9 (runtime composer; open question 1).
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0142 · —
- **Path:** `04 Characters and Pop Culture\Directed Production\Character Direction\INDEX.md`
- **Gist:** Index of nine character-direction studies by directing question, with a reading route and the Eclipse/Forge tool line.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0132…0141; its tool line is raised as open question 1.
- **Check:** —

## 01 Cutscenes\Directed Production\Direction and Trailers

### L03-0143 · S00–S16
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\01 Duration that earns its place.md`
- **Gist:** Time is earned by a change in understanding: give beats noticing, change and receiving intervals, keep fast actions fast, and judge at real time.
- **Verdict:** APPLIED
- **Applies to:** brief §3.4 (length argued from content, not duration), every shot's "Information" line; S14c–S15 receiving intervals; C1, C8; QA-VIS-01
- **How:** It is the source of the 2026-10-19 rule the brief cites. Each shot's Information line states what becomes newly understandable; receiving intervals are alive, not frozen (the settle 24.95–25.25, sagging strands, the slump's breath); strikes stay 4–8 frames with readable preparation. C8's real-time review logs its four failures: unexplained reversal, cut before contact, repeated hold, unresolved ending.
- **Check:** QA-VIS-01, QA-CAM-01

### L03-0144 · S03–S16
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\02 Shot contracts and continuity ledgers.md`
- **Gist:** Give each shot a one-screen contract and keep per-object continuity ledgers with boundary stills; causal props must be visible when they act.
- **Verdict:** APPLIED
- **Applies to:** C1 shot tables; continuity rows for the strands, pin splat, cocoon and target position; SpiderChoreography323 `C.Camera`; QA-WEB-05, QA-CAM-02
- **How:** The strands get a ledger row across S13–S16 (eight by 22.10, L1 snaps 22.90, R1 23.65, re-fires restore eight from 23.75 to the end), as do the pin splat (20.12) → cocoon (25.60) and the target at nose z ≈ 16. No camera aims at a spinning part: through the tuck flip, back-tuck and heel spin, aims use the lagged torso. Proposal for C1: add start, turn, end and edit relation to each shot.
- **Check:** QA-WEB-05, QA-CAM-02

### L03-0145 · S05, S08b, S09
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\03 Directing attention between characters.md`
- **Gist:** Write an attention score of who owns each moment and what softens, keeping the decisive silhouette clear through in-betweens and at small size.
- **Verdict:** REFERENCE
- **Applies to:** S05 standoff, S08b (hang and stomp wind-up), S09 (vault over the target); C1, C2, C3; QA-ANI-12, QA-VIS-01
- **How:** Proposal for C1: an attention score per shot (primary, supporting, atmosphere). In S08b his hand and missed reach own 13.40–13.90; the target's steps to the edge (13.75, 14.05) and the 14.20 wind-up then take over while his sway softens; wind streaks stay atmosphere. The teardown's merged-silhouette defect is checked on in-between frames, not only key poses.
- **Check:** QA-ANI-12, QA-VIS-01

### L03-0146 · S01–S16 (all 21 cuts)
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\04 Causality and editorial bridges.md`
- **Gist:** Make shots say because, not then: bridge cuts by action, gaze, shape or sound, keep geography anchors, and never patch cuts with flashes.
- **Verdict:** APPLIED
- **Applies to:** cut table (brief §8.1); landmarks: the train nose, the north crossing, the south crossing, the end of the line; C1, C5; QA-CAM-01, QA-CAM-06
- **How:** Each cut has a named bridge: gaze at 1.70 (scan → his head snap) and 18.25 (he looks forward → the track end), action at 2.60, 7.75→8.00, 16.80 and 17.55, sound at 17.55 (the slam into the `arcing` lurch). Proposal for C1: write the note's cut audit ("the previous shot makes me expect …; the next answers by …") for all 21 cuts; fades only at the open and close.
- **Check:** QA-CAM-01, QA-VIS-01

### L03-0147 · S11a, S13–S14c
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\05 Set props and VFX as directed performers.md`
- **Gist:** Give story-relevant set elements and effects a response schedule, choose stillness deliberately, and stage effects with source, travel, interaction and disappearance.
- **Verdict:** APPLIED
- **Applies to:** the train as set performer (brief §4.4: lurch 17.60, settle 24.95), cab and brake sparks, beam-end dust; SpiderStage323, SpiderFX323U; C4, C8; QA-VIS-01
- **How:** The train's schedule is explicit: the 17.60 lurch (1.5° nose-down, −0.3 y, 0.35 s), cab sparks (two bursts, then 20/s to 19.10), brake sparks from 21.8 (≤ 60/s) dying by 25.1, the 24.95 settle (0.15 forward, 0.3 s); facades and lamps stay deliberately still. Proposal for C8: add a review pass with the actors hidden, so any effect without a visible source shows up.
- **Check:** QA-VIS-01

### L03-0148 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\06 Trailer purpose and promises to the player.md`
- **Gist:** A trailer needs a stated purpose and at most three promises, each proven by honest footage, with staged cinematic material labelled.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — trailer marketing and HUD-capture guidance; 323 is an in-game cinematic with the HUD hidden (owner rule 9) and no trailer edit.
- **Check:** —

### L03-0149 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\07 Trailer capture and the Alyx interaction study.md`
- **Gist:** Plan captures by verb and outcome with a slate, handles before and after, and one clean full take of each action.
- **Verdict:** REFERENCE
- **Applies to:** C8 evidence pack `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`; QA-VIS-02, QA-VIS-03
- **How:** Proposal for C8: every still and filmstrip carries a slate (spec version, build step, frame rate, graphics level, target hero and scale, shot id, expected event, known limits), and each filmstrip starts before the anticipation and ends after the recovery (the heel from 9.95 to 10.70, the finisher from 16.55 to 17.65) rather than on the flash.
- **Check:** QA-VIS-02, QA-VIS-03

### L03-0150 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\08 Sound direction and honest audio review.md`
- **Gist:** Tie every sound to an event with a job, separate world from editorial sound, plan silences, and never certify a mix without listening.
- **Verdict:** APPLIED
- **Applies to:** `CinemaCues264.Q.Spider323`; hushes at 17.00 and 24.83; C5; QA-AUD-01, QA-AUD-03, QA-VIS-04
- **How:** The 323 cues follow it: the landing at 5.10 is layered (`thud` + `dirt`, then the skid scrape), the two silences frame the climaxes, and editorial accents (the 3.85 `whoosh`) are kept apart from world sounds (the 25.00 `steam`). Proposal for C5: cues tied to a flexible event (F±) are keyed to that event so a logged shift carries its sounds. The mix passes only after the lead's listening review.
- **Check:** QA-AUD-01, QA-AUD-03

### L03-0151 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\09 Iteration without rushing or endless polish.md`
- **Gist:** Spend time on named uncertainties through gates (intent, layout, performance, presentation, runtime), log specific defects, change one variable, hand off honestly.
- **Verdict:** APPLIED
- **Applies to:** build order (brief §9.10), build log (§12); C7, C8; QA-VIS-01, QA-LIF-01
- **How:** The build order is these gates: step 1 is layout (22 camera shots with mannequins), steps 2–5 performance, 6–7 presentation, 8 runtime and QA. A defect found later sends its shot back to its gate; the build log records each defect as observation, cause, fix, verification and status (e.g. "camera aims at the spinning head during the back-tuck"), not "looks twitchy".
- **Check:** QA-VIS-01, QA-LIF-01

### L03-0152 · global
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\10 Director practice and production prompt.md`
- **Gist:** Four practice drills and a reusable director prompt: purpose first, attention timeline, shot contracts, block before polish, evidence ledger.
- **Verdict:** REFERENCE
- **Applies to:** the 323 package (brief, C1–C8, ledgers); reconciliation (02 §6)
- **How:** The package already instantiates the prompt: purpose and turning points (§3.1–3.2), shot contracts (C1), block before polish (build steps 1–5), evidence ledger (§12). Reconciliation uses its list to find gaps — an attention timeline (L03-0145) and the review without actors (L03-0147) are the missing items; its Eclipse/Forge tool line is open question 1.
- **Check:** —

### L03-0153 · —
- **Path:** `01 Cutscenes\Directed Production\Direction and Trailers\INDEX.md`
- **Gist:** Index of ten direction and trailer notes with their evidence scope (sampled Alyx and Animation Mentor frames; no audio or continuous review).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the notes entered as L03-0143…0152.
- **Check:** —

## 02 R6 Animation\Directed Production\Eclipse and Animation

### L03-0154 · S07, S10a, S10b
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\01 Eclipse-only production with deliberate blocking.md`
- **Gist:** Eclipse-only route: write the objective, sketch five key poses with floor contacts, block whole ideas, then refine root and support before limbs.
- **Verdict:** REFERENCE
- **Applies to:** C2 key layers for every strike (C-10..C-14, C-25); SpiderChoreography323; QA-ANI-05, QA-ANI-09
- **How:** Eclipse itself is not used (runtime composer, brief §1.3), but its blocking order sets how C2 authors each strike: the five poses with their plants, then refinement in order — root and support (`plant`), torso and shoulder drive, limb path (`strike`), head (`look`), and noise last — reviewed effects-off at normal speed against the previous version.
- **Check:** QA-ANI-05, QA-ANI-09

### L03-0155 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\02 Eclipse and Blender are three different exchanges.md`
- **Gist:** Rig import, armature export and animation sync between Eclipse and Blender are separate exchanges, each needing its own witness and explicit bone maps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Eclipse and the Blender bridge are not used (runtime composer); the composer already maps joints explicitly (brief §9.4).
- **Check:** —

### L03-0156 · S03, S04, S07, S09
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\03 Measured Blender bridge checks and limits.md`
- **Gist:** Executed bridge checks: axis round trips pass, but spins survive only with intermediate samples, since identical end orientations hide the intended turns.
- **Verdict:** CONSTRAINT
- **Applies to:** multi-turn rotations: heel spin ≥ 300° (9.95–10.52), tuck flip (4.90–5.05), back-tuck (15.20–15.55), the dive's ≈ 110° pitch; SpiderChoreography323 key slerp; C2, C7; QA-ANI-01, QA-ANI-03
- **How:** The bridge is not used, but its spin finding binds the composer: slerping quaternion keys more than 180° apart takes the short way and reverses a spin. Spins are keyed every ≤ 120° (or evaluated from an unwrapped angle before conversion), and the harness asserts a positive dot product between consecutive frame quaternions inside declared spins.
- **Check:** QA-ANI-01, QA-ANI-03

### L03-0157 · S07, S10b, global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\04 FPS phase timing and the cost of retiming.md`
- **Gist:** State beats in seconds with FPS, move contact-linked effects, reactions and sounds together when retiming, and never scale a whole action uniformly.
- **Verdict:** CONSTRAINT
- **Applies to:** spec times (seconds on the 60 fps grid, brief §9.3); flexible events carrying dependants (§8.1); C2, C5, C7; QA-CON-02, QA-ANI-09
- **How:** Every frame count in the spec names its rate; an F± event shift (e.g. `land` 5.10) moves its contact-linked flare, dust, reaction and sound through an event-dependency column, and the build log records old time, new time and rechecked tracks. Owner-standard frame counts are converted explicitly (see open question 2: the vault reads them at 30 fps).
- **Check:** QA-CON-02, QA-ANI-09

### L03-0158 · S05, S07, S10a
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\05 R6 support contacts and meaningful footwork.md`
- **Gist:** Ledger each support interval (planted, pivoting, releasing, airborne, landing), measure the right point and both per-frame and cumulative drift, and give every step a purpose.
- **Verdict:** APPLIED
- **Applies to:** C-05..C-08, C-12 support foot, C-21..C-24; SpiderChoreography323 `plant`; C3, C8; QA-ANI-05, QA-ANI-09
- **How:** QA-ANI-05 already measures per-frame (≤ 0.05) and total (≤ 0.10) drift. The witness depends on the interval: the sole centre while planted, the pivot point at the front of the sole while pivoting (the support foot in the heel spin, the target's turn 5.40–6.00), so a correct pivot does not fail. Each step names its job: the step-ins 9.40/9.70 set reach, the run steps 16.30/16.45 push.
- **Check:** QA-ANI-05, QA-ANI-09

### L03-0159 · S07, S10b
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\06 Anime accents without R6 twitching.md`
- **Gist:** Purposeful discontinuity only: build strikes back from the contact pose, drive them with the whole body, time kicks in seconds, and define what holds.
- **Verdict:** APPLIED
- **Applies to:** C-10..C-14, C-25; holds (brief §8.2); `strike` constraints; C2, C3; QA-ANI-02, QA-ANI-09, QA-ANI-10
- **How:** The holds follow its rule: bodies, train, camera path and FX bursts hold (particle `TimeScale` 0.05) while shake and audio continue on real time. Each strike is authored from its contact pose at the witness backwards to load and travel; the jab stays compact while the cross adds root travel and torso turn. It reads the owner's 3–6 strike frames as 0.10–0.20 s (30 fps), which the brief's strike phases match (heel 10.24→10.40) but its 2-frame holds at 60 fps halve (open question 2).
- **Check:** QA-ANI-09, QA-ANI-10

### L03-0160 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\07 Twitch diagnosis by the first failing stage.md`
- **Gist:** Find a twitch at its first failing stage (keys, export, runtime actor, camera, capture) before smoothing; spins and plants need their own witnesses.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 → `CinematicActors104` pose → `C.Camera` → client capture; SpiderUltPreview323 probes; C7, C8; QA-ANI-01, QA-CAM-02
- **How:** C8 probes the same frame at each stage: the composer's pose table, the double's solved part CFrames, the camera aim, then the capture; a defect is fixed where it first appears (v319's pops began at the Euler conversion, its whips at the camera cut). The doubles have no Animator and the gameplay pipeline stands down, so the composer is the only joint writer.
- **Check:** QA-ANI-01, QA-CAM-02

### L03-0161 · S01–S16
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\08 Camera calibration and shot-to-shot continuity.md`
- **Gist:** Calibrate framing, not lens numbers; give each camera move a verb, avoid aiming at snapping heads, record cut obligations, and plan every return path.
- **Verdict:** APPLIED
- **Applies to:** every shot's rig (vertical FOV, brief §6); camera lease §9.7; C1, C7; QA-CAM-02, QA-CAM-05, QA-LIF-05
- **How:** Lenses are vertical FOV and framing is checked against the letterbox at 16:9 and 4:3 (QA-CAM-05). Each move gets a verb in C1 — S01 drift (accompany), S05 arc (reveal the opponent), S10b push (punctuate contact), S11b push (reveal the end), S16 crane (reveal the web). Aims follow the torso or a lagged midpoint; only S06 aims at the head, which turns slowly. The lease restores on completion, `Stop`, error and double `Destroy`.
- **Check:** QA-CAM-02, QA-CAM-05, QA-LIF-05

### L03-0162 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\09 Actual reference review and community evidence.md`
- **Gist:** Sampled Eclipse tutorial stills and two community showcase snapshots; community reports, creator source, engine docs and inspected footage each carry different evidence weight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Eclipse workflow evidence; Eclipse is not used in 323 (runtime composer). Its evidence-class rule is applied at L03-0103.
- **Check:** —

### L03-0163 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\10 Director and animator production prompt.md`
- **Gist:** The vault's operating directive for directed R6 cutscenes: references, purpose, seconds-and-FPS shot ledgers, R6 rules, stage diagnosis, non-mesh VFX, honest delivery.
- **Verdict:** APPLIED
- **Applies to:** reconciliation checklist (02 §6); chapter acceptance C1–C8; QA-VIS-01
- **How:** Reconciliation checks every chapter against its items: shots in seconds with FPS declared; entry and exit pose, support, target, prop, effect origin, light motivation, sound intention and continuity per shot; crouch and kick rules; effects-off review; reference receipts by review mode. Its tool line (Eclipse, Forge, Blender) is the one item the brief replaces with the runtime composer (open question 1).
- **Check:** QA-VIS-01

### L03-0164 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\11 Proficiency benchmark and evidence gates.md`
- **Gist:** A library does not prove skill; a progressive benchmark of small exercises with failure conditions set beforehand, A/B comparisons and honest receipts does.
- **Verdict:** REFERENCE
- **Applies to:** build order step 2 (composer core); SpiderUltPreview323; C7, C8; QA-ANI-01, QA-LIF-01
- **How:** The brief already fixes failure conditions first (section 10). Proposal for C8: before authoring 28.5 s, run the benchmark's one-second witness on the composer — a test clip with known joint angles, a root move of known length and a camera at known FOV, checked at 0, 0.5 and 1 s through `CinematicActors104` — to prove the §9.5 sign convention on the real double.
- **Check:** QA-ANI-01, QA-LIF-01

### L03-0165 · S13, S14a, S14b, S15
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\12 Real reference to R6 force and recovery.md`
- **Gist:** Sampled push-pull lesson adapted to R6: brace behind a defined contact, let a first attempt fail and strategy change, and show recovery when resistance gives.
- **Verdict:** APPLIED
- **Applies to:** `TS_BRACE`/`TS_STRAIN` (20.60–25.30), C-30; snaps 22.90 and 23.65, re-fires 23.00 and 23.75; C2; QA-ANI-06, QA-ANI-13
- **How:** The train stop is a push against resistance: the torso pitches back into the windshield with the soles braced (declared 0.4 slide); when L1 snaps at 22.90 the unopposed left arm flies back and out, and re-firing L5 at 23.00 is the change of strategy. When the load ends (25.30) the arms drop before the body slumps, so release reads before recovery.
- **Check:** QA-ANI-06, QA-VIS-01

### L03-0166 · global
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\13 Historical Bane failure study and repair order.md`
- **Gist:** A historical Bane audit passed duration and damage checks but failed joints, contacts, plants and screen direction; repair support, then contact, then camera.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C repair order; build log; C8; QA-ANI-05, QA-ANI-10, QA-CAM-06
- **How:** A passing QA-CON (duration, DamageAt 17.00) never stands in for motion acceptance. Repairs go support → contact → camera; a contact gap is never hidden by moving or zooming the camera, and visual repair never moves the server's damage time. Each repair logs interval, change and result, and rechecks neighbouring contacts; thresholds are section 10's, not the old Bane detector's.
- **Check:** QA-ANI-05, QA-ANI-10

### L03-0167 · —
- **Path:** `02 R6 Animation\Directed Production\Eclipse and Animation\INDEX.md`
- **Gist:** Index of thirteen Eclipse and animation notes, including two measured bridge experiments and the Bane study.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the notes entered as L03-0154…0166.
- **Check:** —

### L03-0168 · —
- **Path:** `90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19\INDEX.md`
- **Gist:** Home index of the directed-production expansion: four tracks, the Blender bridge results, and evidence scope.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; its tested bridge finding is applied at L03-0156.
- **Check:** —

## 03 VFX\Directed Production\Modeling and Cinematic VFX

### L03-0169 · S01, S08b, S13, S14c
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\01 Model for the directed shot.md`
- **Gist:** Approve models from the shots using them: three shape scales, silhouettes from the final lens, and a per-shot visibility ledger.
- **Verdict:** REFERENCE
- **Applies to:** gate G1 (brief §4.3: the scaled Monorail188 cars); SpiderStage323; C1, C7; QA-VIS-02
- **How:** Proposal for G1: besides stills at 4, 12 and 40 studs, judge the car from its critical shot views — S01 (long lens, nose 120–170 studs away, sunlit face), S08b (car side at ≈ 5.6 studs, 80° lens), S13/S14a (nose and windshield at 4.5–9 studs) and S14c (nose 5.5 studs from the lens) — with a short visibility ledger per view.
- **Check:** QA-VIS-02

### L03-0170 · S03, S08b, S10b, S13
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\02 Rigid R6 accessories and contact envelopes.md`
- **Gist:** Rigid accessories belong to one body part; test them across the hero's real pose envelope and separate intended overlap from broken fitting, never shrinking characters.
- **Verdict:** REFERENCE
- **Applies to:** extreme poses `SWAN`, `HANG_ONE_HAND` (arm at +180°), `FLYING_KICK_EXT`, `TS_BRACE`, `PERCH_CROUCH`; costume integrity (owner rule 10); C2, C8; QA-ANI-13, QA-VIS-02
- **How:** The doubles keep the player's costume, so Phase C runs the extreme poses on three representative skins (classic suit, one with a backpack or cape, a bulky-shouldered target) as a contact envelope; the tucked-leg overlap is declared intentional, while accessories through the mask or a second head are failures. Nothing is rescaled to hide clipping.
- **Check:** QA-VIS-02

### L03-0171 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\03 Diagnose shading before rebuilding topology.md`
- **Gist:** Before rebuilding a mesh, classify the artifact (silhouette, geometry, shading, normal map or lighting) and change one variable at a time through the export pipeline.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — mesh shading repair; 323 builds no new meshes and only scales copied Monorail188 parts.
- **Check:** —

### L03-0172 · S01, S08b, S12a, S14c
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\04 Materials and UVs across camera cuts.md`
- **Gist:** A material must read as one object across cuts: keep an identity sheet, test the strongest planned light and gameplay view, distinguish metalness from shine.
- **Verdict:** REFERENCE
- **Applies to:** train materials (brief §4.3: SmoothPlastic body, chrome reflectance .35, glass .1/.3); golden-hour light §4.5; C4, G1; QA-VIS-02
- **How:** G1 includes a continuity check of the car across its cuts — S01's sunlit face, S08b's close side, S12a's wide crossing, S14c's nose filling the frame — so the chrome and glass never flare near-white under the low sun in one angle and go dull grey in the next (owner rule 6).
- **Check:** QA-VIS-02

### L03-0173 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\05 Animated props and transform ownership.md`
- **Gist:** Props need a state table with one transform owner per state, release from the held pose, and no deferred work after cancellation.
- **Verdict:** CONSTRAINT
- **Applies to:** train transform (`Stage:Train(tau)`), web handles, pin splat and cocoon; SpiderStage323, SpiderFX323U, SpiderDirector323; C7; QA-LIF-03, QA-LIF-04
- **How:** The train has one owner, and riding actors and cameras are composed from its frame every update, never from a parent snapshot. Every deferred action (a web's 0.12 s release fade, a delayed burst) checks the director's scene token first, so nothing starts after `Destroy`; the cocoon and splats belong to the scene and never touch the real character.
- **Check:** QA-LIF-03, QA-LIF-04

### L03-0174 · S04, S10b, S13, S16
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\06 Spatial non-mesh VFX as shot composition.md`
- **Gist:** Compose effects into the picture: protect face, acting hand and target, give depth layers distinct roles, use the smallest carrier, recheck when cameras change.
- **Verdict:** APPLIED
- **Applies to:** protected regions (brief §11.4: contacts, the face at each line, the stop silhouette); webs as Beams; landing dust origins; C4; QA-VIS-02, QA-WEB-05
- **How:** Effects stay out of the mask at the five lines (5.30, 9.15, 14.60, 18.45, 26.05) and off the contacts; landing dust is emitted from the roof at the contact point, not from the root that rises afterwards. Proposal for C4: confirm offline that `SpiderWebs316` lines face the camera, since the S13 and S16 strands recede from the lens and could thin to nothing edge-on.
- **Check:** QA-VIS-02, QA-WEB-05

### L03-0175 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\07 Forge cue lifecycles and retiming boundaries.md`
- **Gist:** Forge's runtime had Finished but no Clear; plan cues as preparation, trigger, active, residue and cleanup, and keep restart separate from seeking.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U `fx` rows and CinemaAudio264 cues; C4, C7; QA-LIF-03
- **How:** Forge is not used, but each FX row declares the five phases: carrier prepared at `new()`, trigger by 8.1 event name, active window, residue, cleanup, plus its interruption rule. Hit-stops freeze effects through particle `TimeScale` rather than stretching them; the harness restarts from 0 for review and seeks only bodies and camera (L03-0049).
- **Check:** QA-LIF-03, QA-VFX-03

### L03-0176 · S10b, S14a, S14b
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\08 Lighting readability and overdraw budgets.md`
- **Gist:** Light focal relationships, separate form light from energy light, budget the busiest overlap, cut decoration first, and keep a comfort-reduced version.
- **Verdict:** APPLIED
- **Applies to:** actor lights (brief §4.5), budgets (§9.9), Low graphics and ReducedFlashes/CameraShake; C4; QA-VFX-04, QA-CAM-08
- **How:** C4's performance section budgets the worst overlaps — S14a–S14b (eight strands, brake sparks ≤ 60/s, wind, snap whips) and 17.00 (stack, hit light, flash) — with a screen-coverage worksheet; the Low tier drops motes and secondary dust before any contact cue. The warm key and cool rim stay on through the hit, so both bodies read once the hit light decays.
- **Check:** QA-VFX-04, QA-CAM-08

### L03-0177 · global
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\09 Directed visual acceptance and production prompts.md`
- **Gist:** Define each shot's purpose and end state before judging detail, review in stages, log exact defects, and answer the ten reviewer questions.
- **Verdict:** REFERENCE
- **Applies to:** C8 visual review protocol; QA-VIS-01, QA-VIS-02
- **How:** C8's review runs in its stage order — effects-off staging and silhouette, then support and contact, then light, then essential VFX, then the full cut and its transitions — and uses its reviewer questions as the QA-VIS checklist (e.g. "does the effect inherit the right coordinate space?" for L03-0037; "is the quiet moment intentional?" for S15). Its Forge and Eclipse prompts are not used (open question 1).
- **Check:** QA-VIS-01, QA-VIS-02

### L03-0178 · S07, S10b, S13
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\10 Inspected visual references and study drills.md`
- **Gist:** Two inspected official Roblox images: an explosion sheet separating peak brightness from peak area, and a beam diagram showing that endpoint orientation shapes the curve.
- **Verdict:** REFERENCE
- **Applies to:** hit stacks (flare then wider, dimmer dust); web curvature in `SpiderWebs316`; C4; QA-VIS-02, QA-WEB-03
- **How:** Hit stacks peak bright while small and grow wide only as they dim, so the dust never peaks with the flare. Proposal for C4: check offline whether `SpiderWebs316` bows lines from attachment axes; if it does, the S13 arm snaps or the S04 swing could flip a strand's bow, so taut lines stay straight.
- **Check:** QA-VIS-02, QA-WEB-03

### L03-0179 · —
- **Path:** `03 VFX\Directed Production\Modeling and Cinematic VFX\INDEX.md`
- **Gist:** Index of ten modeling and cinematic VFX studies with their evidence limits and the dated Forge "Finished without Clear" finding.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0169…0178.
- **Check:** —

### L03-0180 · —
- **Path:** `90 Research Archive\Campaigns\Directed Production Expansion 2026-10-19\Scope and growth ledger.md`
- **Gist:** Vault growth accounting toward the owner's tripling request: baseline counts, targets and coverage gaps by area.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — inventory and scope accounting with no craft content for the cut.
- **Check:** —

## 03 VFX\Non-mesh Production

### L03-0181 · —
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\02 A charge aura that preserves the fighter.md`
- **Gist:** Recipe for a Goku charge aura in non-mesh layers (perimeter, inward gathering, focus glow, ribbons, release, dissipation) that keeps face, hands and stance readable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — charge auras; Spider-Man has no aura in 323. Its keep-the-face-clear rule is applied at L03-0174.
- **Check:** —

### L03-0182 · S04, S09, S13
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\03 A directed beam with source travel and contact.md`
- **Gist:** Directed-beam recipe: a source collar, a travelling front and a contact corona that appears only on arrival, with no bending to stay connected.
- **Verdict:** APPLIED
- **Applies to:** every web fire→stick (W-A 4.25→4.35, W-V 14.55→14.63, W-Y1/2 16.05→16.10, stitch 0.08 s); `SpiderWebs316` `travel`; C4; QA-WEB-01, QA-WEB-02
- **How:** Webs are directed beams: each line visibly travels from the wrist to its anchor between fire and stick, and the splat appears only at the stick, never at the fire frame. Taut lines are straight; a line never curves around geometry to stay attached (QA-WEB-03 rejects a blocked line instead).
- **Check:** QA-WEB-02, QA-WEB-03

### L03-0183 · S06, S09, S10a, S10b
- **Path:** `03 VFX\Non-mesh Production\Design Recipes\06 Blade speed contact sparks and ground dust.md`
- **Gist:** Sword recipe: trace the real blade path, keep hit and miss visibly different, spark only at real contact, and raise dust only at ground events.
- **Verdict:** APPLIED
- **Applies to:** C-09 near miss (9.10), stomp miss on metal (14.75), run steps (16.30, 16.45), skids (5.10–5.25, 17.50–17.65); SpiderFX323U; C4; QA-ANI-11, QA-VIS-02
- **How:** Hit and miss stay honest: the 9.10 fist pass gets only its 0.06 s blur, never a contact flash; the 14.75 stomp sparks come off the roof edge, not his departed hand. Dust appears only at ground events — the landing skid, the two run steps, the slam skid — and smears start at the meaningful sweep, ending before recovery turns.
- **Check:** QA-ANI-11, QA-VIS-02

### L03-0184 · S04–S14c
- **Path:** `03 VFX\Non-mesh Production\Engine and Lifecycle\01 Specify particle birth and carrier motion separately.md`
- **Gist:** Specify particle birth, initial motion and later following separately; an anchored carrier moved by CFrame passes no velocity to its particles.
- **Verdict:** CONSTRAINT
- **Applies to:** every train- and body-space FX row; SpiderFX323U; C4, C7; QA-VFX-03, QA-VIS-02
- **How:** The train and doubles are anchored and moved by CFrame, so `VelocityInheritance` gives nothing. Refining L03-0037, each row chooses: carrier-locked (flares, rings, splats stay with the train), world-space with the train's current velocity written into the emission plus drag (roof dust and sparks swept back by the wind), or plain world-space only for effects meant to be left behind (wind streaks, brake sparks, beam-end dust).
- **Check:** QA-VIS-02, QA-VFX-03

### L03-0185 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Design Recipes\02 Shield contact and refraction-like cues.md`
- **Gist:** Recipe for a non-mesh shield with a clear boundary, local contact response and honest "refraction-like" labelling, for Green Lantern or Doctor Strange contexts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — defensive shields; the cut has none. Its local-response rule is applied at L03-0070.
- **Check:** —

### L03-0186 · S04, S09, S10b, S13
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\02 Surface effects need contact frames and missing-hit policies.md`
- **Gist:** Surface effects need an action-specific witness, a stable contact frame, a moving-support policy, and a named fallback when nothing is hit.
- **Verdict:** CONSTRAINT
- **Applies to:** wall splats (W-A, W-V, stitch), train-surface marks (stomp 14.75, landing and slam skids); SpiderFX323U; C4, C7; QA-WEB-02, QA-VIS-02
- **How:** Marks on the train are stored in train space and rebuilt from `Stage:Frame("train", tau)` every frame; wall splats are city-fixed at the stored anchor and normal. A splat's in-plane axis is the line direction projected on the wall, falling back to world up when the line hits nearly square-on (the stitch strands at stick). Anchors are solved once (brief §4.6); no runtime raycast decides a contact.
- **Check:** QA-WEB-02, QA-VIS-02

### L03-0187 · S04, S12b, S13
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\06 Synchronize R6 attachment effects across animation and preview clocks.md`
- **Gist:** Declare every clock and frame origin, give events an authority, calibrate R6 arm attachments per pose, and separate pose inspection from continuous playback.
- **Verdict:** CONSTRAINT
- **Applies to:** `W.wrist` and body FX carriers; brief §0 (`frame = round(t × 60)`, 0 = `startedAt`); SpiderUltPreview323 `step`/`run`; C4, C8; QA-WEB-01, QA-VFX-03
- **How:** The wrist origin is checked in the poses where webs fire — the left arm straight up on the swing (4.25), arms at ±80° in `TS_BRACE`, the forward web-pull and the pin flick — so the line always leaves the arm's end. C8 certifies effect timing only from continuous `run` captures, never from `step t` pose inspection, and the 17.00 damage keeps its server authority.
- **Check:** QA-WEB-01, QA-VFX-03

### L03-0188 · S10b, S11a, global
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Engine and Lifecycle\07 Design accessible impact and record quality evidence.md`
- **Gist:** Judge flashes on the composite image, design reduced-flash and reduced-motion variants alongside the main one, keep cues redundant without clutter, and label every evidence method.
- **Verdict:** APPLIED
- **Applies to:** warm flash 17.00, vignette pulse, `ReducedFlashes`, `CameraShake`, cab "arcing" 17.60; SpiderDirector323, SpiderFX323U; C4, C8; QA-VFX-02, QA-CAM-08
- **How:** The cut has a single warm 2-frame flash (17.00) and no repeated full-screen luminance swings; the 17.60 arcing is sparks and sound only, never a flickering light. `ReducedFlashes` swaps the flash for the vignette and scales shake by 0.4, while `CameraShake` off removes shake on its own. C8 reviews the 17.00 composite in both modes and records it as manual review, not a photosensitivity certification.
- **Check:** QA-VFX-02, QA-CAM-08

### L03-0189 · —
- **Path:** `03 VFX\Non-mesh Production\Expansion 02\Visual Studies\04 Water explosion distinguishes surface movement from bright impact.md`
- **Gist:** Sampled showcase stills: water reads through a surface footprint, rising splash and fading droplets, with a brief accent that must not dominate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-OTHER-HERO — water-element effects; its surface-footprint caution is applied at L03-0112.
- **Check:** —

### L03-0190 · S01, global
- **Path:** `03 VFX\Non-mesh Production\Lab\Logical timing does not guarantee identical rendering.md`
- **Gist:** Scheduled emission keeps birth counts across frame rates, yet a 250 ms gap still dumps a clump; late work needs a named policy.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderFX323U continuous layers (motes, wind ≤ 45/s, sparks); start hitch risk (teardown §2.5: `CinematicActors104` workspace scans); C4, C7; QA-VFX-03
- **How:** Continuous layers use native `Rate`; any manual catch-up is capped (decorative births beyond about two frames' worth are dropped), so a start hitch from the doubles' workspace scans cannot dump a clump of motes or streaks into S01's first frames. Critical bursts fire once by event id (L03-0041); stale callbacks are rejected by scene token (L03-0173).
- **Check:** QA-VFX-03

### L03-0191 · S14b, S16
- **Path:** `03 VFX\Non-mesh Production\Visual Studies\02 Abyss Blitz and the camera-background test.md`
- **Gist:** Sampled showcase stills: test effects on light, dark and busy grounds from elevated, low and overhead views; overhead-only failures mean collapsed height separation.
- **Verdict:** REFERENCE
- **Applies to:** the strand fan in S14b (camera at y 64) and S16 (crane rising to y 90); C1, C4; QA-WEB-05, QA-VIS-02
- **How:** S14b and S16 are the cut's elevated views of the fan. Anchors spread across y 55–85 and along z keep the eight spokes separated in those projections; stills at 23.9, 26.6 and 28.0 confirm the strands do not collapse into one band against the street and facades.
- **Check:** QA-VIS-02, QA-WEB-05

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17

### L03-0192 · S04–S16
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\Completion and validation.md`
- **Gist:** R6 research completion report; its cross-review fixed two rules: measure support relative to moving surfaces, and give spins dense samples or explicit spin data.
- **Verdict:** CONSTRAINT
- **Applies to:** plant constraints and their `space` (brief §9.3); QA harness; C3, C8; QA-ANI-05, QA-ANI-06, QA-ANI-07
- **How:** Plants on the moving train (C-04 through C-31; the perch contacts C-01..C-03 are city space) are measured in train space, otherwise every roof plant would "slide" at 36 studs/s in world terms; declared slides are measured the same way. The spin rule is applied at L03-0156.
- **Check:** QA-ANI-05, QA-ANI-06

## 03 VFX\R6 Production\Direction and VFX

### L03-0193 · S07, S10a, S10b
- **Path:** `03 VFX\R6 Production\Direction and VFX\Animate the effect across the whole attack.md`
- **Gist:** Animate an effect through the attack's phases (gather, commit, transport, contact, residue) on a phase sheet shared with the animator, never peaking aftermath before contact.
- **Verdict:** APPLIED
- **Applies to:** heel (9.95–10.70), uppercut (10.95–11.55), finisher (16.05–17.65); SpiderFX323U, SpiderChoreography323; C2, C4; QA-VFX-02, QA-VIS-02
- **How:** C2 and C4 share one phase sheet per strike. For the finisher: gather (twin lines 16.05–16.20), commit (spring 16.60, smears on), transport (16.60–17.00), contact (17.00 stack and flash), residue (sparks and dust after 17.05, the slam burst at 17.50). Nothing in a stack peaks before its contact frame, and randomness varies ornament, never the contact cue.
- **Check:** QA-VFX-02, QA-VIS-02

### L03-0194 · S03, S06, S10b
- **Path:** `03 VFX\R6 Production\Direction and VFX\Anime rhythm on a rigid R6 body.md`
- **Gist:** Name the anime property wanted, compare rhythms from the same R6 poses at normal speed, drive from the leading mass, and author holds without noise.
- **Verdict:** APPLIED
- **Applies to:** swan hold (3.30–3.60), slow-motion lean (8.55–9.05), hit-stop holds (§8.2); noise layers ≤ 2°; C2; QA-ANI-01, QA-VIS-01
- **How:** The cut's anime properties are named: a held poster pose (the swan with only wind micro-motion), a sharp snap back to real time (9.00–9.05), and a short contact hold with fast entry and exit (17.00). Holds are authored states with at most 2° noise. Its allowance for stepped posing is superseded by brief §3.3 (no on-twos; the owner reads them as twitching).
- **Check:** QA-ANI-01, QA-VIS-01

### L03-0195 · S06, S10b
- **Path:** `03 VFX\R6 Production\Direction and VFX\Camera tests for beams particles and trails.md`
- **Gist:** Review effects from attacker, target and observer views, edge-on, close and against bright and dark grounds, through turns, stops, jumps and repeats.
- **Verdict:** REFERENCE
- **Applies to:** effects near the lens: S06 fist blur (9.05–9.12), S10b stack at the push-in end (≈ 4.2 studs from K); SpiderFX323U; C1, C4; QA-VIS-02
- **How:** The cut's cameras are fixed, so the shot cameras are the review views plus one oblique check. Two close cases get specific checks: the S06 fist blur passes between his face and the lens, so it must not cover the mask (brief §11.4), and the S10b flare at scale 1.45 is checked from the push-in end so it does not fill the frame during the hold.
- **Check:** QA-VIS-02

### L03-0196 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Claude authoring and critique prompt pack.md`
- **Gist:** Six working prompts: retrieve evidence, author on the real R6 rig, diagnose twitches falsifiably, coordinate non-mesh layers, critique saved output, respect boundaries.
- **Verdict:** CONSTRAINT
- **Applies to:** Phase C working rules; build log; C7, C8; QA-ANI-01, QA-VIS-01
- **How:** Phase C follows prompts 3 and 5: a twitch fix starts at the earliest failing interval with a hypothesis that could be disproved and the smallest correction (no blanket smoothing or slowing), and acceptance inspects the saved output at normal speed from the shot cameras. Prompt 6's boundary holds: the hit-stop freezes only the cinematic doubles, never a live player.
- **Check:** QA-ANI-01, QA-VIS-01

### L03-0197 · S07, S08a, S10b
- **Path:** `03 VFX\R6 Production\Direction and VFX\Diagnose twitching before adding hit stops.md`
- **Gist:** Tell snaps from twitches, isolate the moving layer step by step, and give hit stops an explicit hold contract; reactions never precede contact.
- **Verdict:** CONSTRAINT
- **Applies to:** hit-stop holds (brief §8.2), target reactions at C-10..C-14 and C-25; SpiderChoreography323; C3, C8; QA-ANI-10
- **How:** The brief's hold contract is exactly what it asks for: bodies, train, camera path and FX bursts hold, while shake and audio run on real time. Proposal for C8: a causal-order probe asserting each target reaction (block recoil, `BlockBreak`, `Light2`, `Heavy1`, `Heavy2`, `Middle`) starts no earlier than its contact frame.
- **Check:** QA-ANI-10

### L03-0198 · —
- **Path:** `03 VFX\R6 Production\Direction and VFX\INDEX.md`
- **Gist:** Index of eight R6 direction and non-mesh studies with word counts and evidence limits.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0193…0197 and 0199…0201.
- **Check:** —

### L03-0199 · global
- **Path:** `03 VFX\R6 Production\Direction and VFX\Non-mesh 3D effects are spatial assemblies.md`
- **Gist:** Non-mesh means no imported effect mesh, not true volume: give each 2D layer a spatial job and space, and specify what follows or stays.
- **Verdict:** APPLIED
- **Applies to:** owner non-mesh rule (brief §1.2 rule 3); every `fx` row; SpiderFX323U; C4; QA-VFX-01, QA-VFX-04
- **How:** Each FX row carries its fields — carrier, space, orientation, texture id from the existing bank (none awaiting upload), trigger, lifetime, value role, cancellation owner, Low-tier substitute — plus one camera where its illusion could fail. Example: the C-25 stack sits at K, train-locked, with a camera-facing flare and a chest-plane ring, triggered at 17.00, gone within 1.5 s, owned by the director, Low tier with halved sparks and no light.
- **Check:** QA-VFX-01, QA-VFX-04

### L03-0200 · S02, S05, S07, S09
- **Path:** `03 VFX\R6 Production\Direction and VFX\Pose-to-pose support and silhouette.md`
- **Gist:** Build support before decoration: ledger support states, use the rigid leg's real bottom, check moving ground in its own frame, sample breakdowns.
- **Verdict:** APPLIED
- **Applies to:** brief §7.1 support column; declared slides C-04, C-27, C-30; crouches `PERCH_CROUCH`, `READY_LOW`; C2, C3; QA-ANI-05, QA-ANI-07
- **How:** If a crouch cannot keep the rigid sole flat on the roof at its root height, the pose changes; the leg is never sunk (QA-ANI-07 ≤ 0.1). Breakdowns between keys are sampled where faults hide: the arm crossing the torso in the jab and cross, the hips through the heel spin, the planted leg during the 15.60 landing.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0201 · S07
- **Path:** `03 VFX\R6 Production\Direction and VFX\R6 combo contact and recovery staging.md`
- **Gist:** Stage a combo as changing relationships: a two-actor contact ledger, gaps checked from the real camera, reactions after contact, one dominant beat.
- **Verdict:** APPLIED
- **Applies to:** S07 exchange C-10..C-13; C3; QA-ANI-10, QA-ANI-12
- **How:** Each S07 row records the striking limb, contact region, time, the target's pose just before and its first response. C3 checks every gap from the S07 camera and from front-on, since v319's jab and cross missed by 0.9 studs. The 11.25 uppercut launch is the dominant beat; the jab and cross stay subordinate, and each recovery sets up the next.
- **Check:** QA-ANI-10, QA-ANI-12

### L03-0202 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\INDEX.md`
- **Gist:** Home index of the R6 animation and non-mesh VFX research, with a retrieval table by failure type and evidence boundaries.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — navigation; the folder's notes are entered at L03-0192…0217.
- **Check:** —

## 02 R6 Animation\R6 Production\Mechanics

### L03-0203 · S02–S16
- **Path:** `02 R6 Animation\R6 Production\Mechanics\01 Classic R6 is a rigid silhouette system.md`
- **Gist:** Classic R6 is six rigid pieces: write a representation contract, translate articulated references into whole-limb silhouettes, and redesign rather than stretch.
- **Verdict:** APPLIED
- **Applies to:** pose convention (brief §9.5), pose library (§7.4); SpiderChoreography323; C2; QA-ANI-08, QA-ANI-13, QA-ANI-15
- **How:** Brief §9.5 is the contract: joint keys Root, Neck, Right, Left, RLeg, LLeg with measured axes, arm pivots 0.5 studs below the arm top, fixed proportions, and one declared translation (the tucked crouch's thighs into the torso). Each strike gets five silhouettes (ready, loaded, committed, contact, recovery) with a purposeful off-arm, checked in flat material before effects.
- **Check:** QA-ANI-08, QA-ANI-13

### L03-0204 · S04, S05, S07, S10a
- **Path:** `02 R6 Animation\R6 Production\Mechanics\02 Plan support before moving the root.md`
- **Gist:** Define each contact's promise, ledger support before moving the root, and measure several sole points in the support's own frame against preset tolerances.
- **Verdict:** APPLIED
- **Applies to:** plant witnesses for C-02, C-05..C-08, C-12, C-15, C-21..C-24, C-26, C-28..C-31; SpiderChoreography323 `plant`; C3, C8; QA-ANI-05, QA-ANI-07
- **How:** C3's plant witnesses are three points on each rigid sole (front-inner, rear-inner, outer), not the leg centre, measured in train space for roof plants; QA-ANI-05 drift and QA-ANI-07 penetration (≤ 0.1) use those corners. Double-support spans stay short while the body travels, and touchdown and lift-off frames are sampled at 240 Hz.
- **Check:** QA-ANI-05, QA-ANI-07

### L03-0205 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\03 Diagnose twitching by separating animation owners.md`
- **Gist:** Twitches often come from competing writers: inventory every root and joint writer, isolate stage by stage, compose offsets once, never apply travel twice.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (sole writer of the doubles), `CinematicActors104` pose path, `transfer` segment at 5.10; C7; QA-ANI-01, QA-LIF-01
- **How:** The doubles are anchored clones with no Animator, and the gameplay pose pipeline stands down for them, so the composer is the only writer of every joint each frame; layers blend inside the composer. Noise layers add to the freshly evaluated base pose every frame, never to last frame's result, and train motion enters a body only through `Stage:Frame("train", tau)`.
- **Check:** QA-ANI-01, QA-LIF-01

### L03-0206 · S03, S04, S07, S09
- **Path:** `02 R6 Animation\R6 Production\Mechanics\04 Preserve rotation and contact across Blender export.md`
- **Gist:** Equivalent poses can carry different Euler values, so conversions can swing joints the long way; probe between keys and protect intended spins.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (quaternion keys, no Euler rows); teardown §4 (179° at 12.03, 116° at 8.33, 104° at 13.13); C7, C8; QA-ANI-01, QA-ANI-02
- **How:** This is the v319 root cause. In 323 the authoring tables hold angles that are converted once to quaternions at `new()` and slerped; nothing is re-decomposed into Euler at runtime and nothing comes from Blender. C8's probes include mid-key samples and the frames either side of each contact change, and its self-test reproduces the three v319 flips.
- **Check:** QA-ANI-01, QA-ANI-02

### L03-0207 · S05, S07, S09, S10a
- **Path:** `02 R6 Animation\R6 Production\Mechanics\05 Fighting steps pivots and stops need contact intent.md`
- **Gist:** Every step needs a purpose; pivots name their contact region, stops catch the body, and combos chain from the stance the last move left.
- **Verdict:** APPLIED
- **Applies to:** target turn 5.40–6.00 and steps 6.60/6.95 (C-05..C-08); step-ins 9.40/9.70; recovery 10.70; run steps 16.30/16.45 and spring 16.60; landing 15.60; C2, C3; QA-ANI-05, QA-ANI-09
- **How:** The target's turn is a declared corner pivot (plant left, pivot, plant right), its two steps close range, and the lunge plant at 7.85 braces. Spider-Man's step-ins land before the jab and cross carry force; the heel recovers to a planned stance by 10.70 that starts the web-pull; the run steps launch the 16.60 spring; the 15.60 landing is a stop into `READY_LOW`.
- **Check:** QA-ANI-05, QA-ANI-09

### L03-0208 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\06 Use time-based rhythm without smoothing away impact.md`
- **Gist:** Separate authoring, runtime and display clocks, state seconds with frames, drive procedural motion from elapsed time, and check entries, exits and loop seams.
- **Verdict:** APPLIED
- **Applies to:** composer evaluation on τ; director tweens (vignette, FOV punch decay, hit light); looped clips (`StanceA`, `Spider316_Idle`, `BlockIdle`, `HurtIdle`, `Stunned`); C7; QA-VFX-03, QA-ANI-01
- **How:** Everything is evaluated from time: the hit-light decay and the FOV punch (−12 % over 0.25 s) are functions of seconds, curing v319's per-update decay; any smoothing uses 1 − e^(−λ·dt). Looping clips interpolate across the last-to-first seam or are sampled with matched end poses, and every clip entry and exit is checked at its blend window.
- **Check:** QA-VFX-03, QA-ANI-01

### L03-0209 · global
- **Path:** `02 R6 Animation\R6 Production\Mechanics\07 A falsifiable R6 animation repair benchmark.md`
- **Gist:** Replace quality adjectives with seven independent evidence gates and a defect loop that changes one cause at a time.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 motion probe catalogue; QA-ANI-01..15, QA-LIF-01..05
- **How:** C8 groups the motion tests under the seven gates and reports each separately, never as an averaged score. For 323 the transfer gate compares the composer's output, the double's solved CFrames and the client capture (there is no Blender export); behaviour preservation is QA-LIF and QA-CON-04.
- **Check:** QA-ANI-01, QA-LIF-01

### L03-0210 · —
- **Path:** `02 R6 Animation\R6 Production\Mechanics\INDEX.md`
- **Gist:** Index of the seven-note R6 mechanics curriculum with a reading route by failure type.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the notes entered as L03-0203…0209.
- **Check:** —

## 02 R6 Animation\R6 Production\Prompts

### L03-0211 · S02–S16
- **Path:** `02 R6 Animation\R6 Production\Prompts\Claude R6 animation production directive.md`
- **Gist:** The vault's six-stage R6 directive: diagnose, learn from chosen footage, author support on the real rig, time in seconds, fit effects, review with evidence.
- **Verdict:** APPLIED
- **Applies to:** C2 pose library, C6 receipts, C8 review; QA-VIS-02, QA-ANI-05
- **How:** Each receipt lists three takeaways and one thing not to copy. Each §7.4 pose gets a verb — `PERCH_CROUCH` watches, `LAUNCH_COIL` commits, `SWAN` falls, `THREE_POINT_LAND` arrives, `FLYING_KICK_EXT` drives, `HANG_ONE_HAND` clings, `TS_BRACE` braces, `TS_STRAIN` resists, `SLUMP` spends, `HERO_EASE` rests. Smears and hit-stops are separate choices; stepped poses are not used (brief §3.3). Review uses the dressed hero, not only a proxy.
- **Check:** QA-VIS-02, QA-ANI-05

### L03-0212 · global
- **Path:** `02 R6 Animation\R6 Production\Prompts\Reference receipt and rejection checklist.md`
- **Gist:** A reference receipt records source, excerpt, review mode, observation, adaptation and limitation; the checklist rejects shortcuts and grades authored, reviewed or integrated work.
- **Verdict:** CONSTRAINT
- **Applies to:** reference receipts (owner rule 11; brief §3.3); C6 and every chapter's receipts; C8 final report; QA-VIS-02
- **How:** Every 323 receipt row uses its eight fields (memory for M1–M5 and M7, sampled frames for the SM2 reveal and Rivals sheets). The Phase C report grades each item authored, visually reviewed or integrated, matching brief §12's Edit-verified, Play-verified and unverified. Its "per-frame limit is not enough" rejection is why QA-ANI-05 also caps total drift.
- **Check:** QA-VIS-02, QA-ANI-05

## 90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References

### L03-0213 · S07, S09, S10b
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\01 Compact sword arc and clean recovery.md`
- **Gist:** Sampled block-rig sword stills: a thin streak appears only during each sweep and has cleared by the recovery, keeping the guard clean.
- **Verdict:** REFERENCE
- **Applies to:** limb-smear windows (heel 10.24–10.52, uppercut 11.13–11.33, somersault 15.20–15.55, kick 16.60–17.05); SpiderFX323U; C4; QA-VIS-02
- **How:** Smears exist only inside each active sweep and have cleared by the recovery poses (10.70, 11.55, 15.60, 17.30), so every recovery reads as a clean silhouette; no Trail stays enabled through idle or a guard. Its contact behaviour is not used as evidence (distant view; source rig unknown).
- **Check:** QA-VIS-02

### L03-0214 · S07
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\02 Changing sword planes without constant glow.md`
- **Gist:** Sampled block-rig sword stills: vertical and horizontal cuts read apart through arm direction, torso yaw and root level, with glow cleared between.
- **Verdict:** REFERENCE
- **Applies to:** S07 exchange planes (jab and cross forward at chest height, heel as a horizontal circle, web-pull back along the line, uppercut rising vertically); C2; QA-VIS-01
- **How:** The S07 actions are told apart by plane before any effect: the straight jab and cross, the heel's horizontal circle around the support foot, the web-pull drawing back along the line, the uppercut rising from the crouch. The effects-off pass from the side-on S07 camera must show each plane; smears stay thin and clear quickly between them.
- **Check:** QA-VIS-01

### L03-0215 · S04, S09, S10b, S11a
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\03 Block rig landing and recovery silhouette.md`
- **Gist:** Sampled block-rig stills: a landing reads as airborne silhouette, first contact, compression and deliberate recovery; plan support first and label skids.
- **Verdict:** APPLIED
- **Applies to:** landings 5.10 (C-04), 15.60, 17.30 (C-26); rise 17.55–17.95; C2; QA-ANI-05, QA-ANI-06
- **How:** The 5.10 landing's support is planned before the swing is solved (brief §4.6 targets train (−0.4, 0, 37.0)), its 1.2-stud skid is declared and dusted, and contact is judged from sole corners, not the shadow. Recovery is acted: at 17.55–17.95 he rises head-first, looking forward before the body follows.
- **Check:** QA-ANI-05, QA-ANI-06

### L03-0216 · S07, S08a, S10b
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\04 Sparring exchange and readable anime accents.md`
- **Gist:** Sampled Roblox spar stills: open staging lets actors read alone; define initiator, reaching limb and target path, and save accents for state changes.
- **Verdict:** REFERENCE
- **Applies to:** S07–S10b two-body staging; C-10..C-14, C-25; C3, C4; QA-ANI-12, QA-VIS-01
- **How:** The exchange plays against open space (the north crossing's sky behind the 11.25 launch), and the bodies never merge into one silhouette at a decisive frame (QA-ANI-12). Each hit row in C3 states initiator, limb, target path and consequence; medium and big stacks mark state changes only — the 10.40 guard break, the 11.25 launch, the 17.00 finisher.
- **Check:** QA-ANI-12, QA-VIS-01

### L03-0217 · —
- **Path:** `90 Research Archive\Campaigns\R6 Animation and Non-mesh VFX 2026-10-17\References\INDEX.md`
- **Gist:** Index of four sampled block-rig showcase studies (128 timestamps, sampled stills only).
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — lists the studies entered as L03-0213…0216.
- **Check:** —

## Totals

| Verdict | Entries |
|---|---:|
| APPLIED | 32 |
| CONSTRAINT | 45 |
| REFERENCE | 80 |
| SUPERSEDED | 1 (L03-0074, overridden by brief §3.3) |
| NOT-APPLICABLE | 59 |
| **Total** | **217** — equal to the 217 paths in `ledger_batches/batch_03.txt`; every path appears once, in batch order; no path needed `resolved from:` |

NOT-APPLICABLE by reason: NA-RECORD 27 · NA-OTHER-HERO 13 · NA-BLENDER 6 · NA-DUPLICATE 6 (L03-0065, 0088, 0111, 0113, 0117, 0130) · NA-API 5 · NA-MESH-VFX 1 · NA-UI 1.

## Entries that change the cut most

1. **L03-0037, L03-0184 — effects on a moving train.** Trails and unlocked particles keep world-space history and anchored carriers pass no velocity, so smears and roof dust would be dragged 2–7 studs at 36–54 studs/s. Every FX row needs a declared space and follow policy (open question 3).
2. **L03-0156, L03-0206 — spins and rotation representation.** Quaternion slerp between keys more than 180° apart reverses a spin (heel ≥ 300°, tuck flip, back-tuck); key every ≤ 120° or use `spin` data, and never re-decompose to Euler.
3. **L03-0136 — web ledger and anchor witnesses.** Every web row is a full ledger; S09 cannot see web V's anchor (open question 4).
4. **L03-0192, L03-0204, L03-0158 — plants on the train.** Measure plants in train space, from sole-corner witnesses, with pivot regions declared, or QA-ANI-05 fails every correct roof plant.
5. **L03-0157, L03-0159 — what "frames" means in the owner's kick standard** (open question 2).
6. **L03-0027, L03-0028, L03-0029, L03-0097 — hit stacks.** The accent peaks on the contact frame, positions come from live witnesses, aftermath has its own clock, and a clear channel stays open along the strike line.
7. **L03-0041, L03-0190, L03-0208 — time-based effects.** Emission and decays run on time, catch-up is capped, curing v319's two frame-rate defects and guarding against a start hitch.
8. **L03-0081, L03-0174, L03-0178 — stitch strands.** Strands lengthen by about 130 studs after sticking and recede from the S13/S16 lens (open question 5).
9. **L03-0033, L03-0057 — sampling.** 10 fps filmstrips and 30 Hz clients can miss 2-frame events; judge contacts from exact-frame stills and 240 Hz probes, and give the flash a floor (open question 6).
10. **L03-0044, L03-0160, L03-0209 — QA that can fail.** Each probe must reject a known-bad input (the v319 data), twitches are fixed at their first failing stage, and seven gates are reported separately.

## Open questions for the lead

1. **Authoring tools versus the owner's tool rule.** `99 Vault Administration/Rules/INDEX.md` and the 2026-10-17 owner line name Eclipse Animator for animation and camera and VFX Forge for effects, while the brief composes everything at runtime in Luau (§1.3, §9). Rule-of-authority §11.1 puts owner rules first. *Default:* keep the composer as the only playback path. Eclipse may serve Phase C as a posing aid whose keys are transcribed into `SpiderData323`, never uploaded as Animation assets (excluded by the Phase A constraints); effects stay in SpiderFX323U because the place's Forge runtime was last recorded with Finished but no Clear (L03-0175), which weakens per-scene cleanup. Name the deviation and its reasons in the owner's final report (L03-0009, 0141, 0152, 0163).
2. **Frame rate of the owner's frame counts.** The kick standard's "3–6 strike frames" and "2-frame contact hold" state no rate; vault notes read them at 30 fps (L03-0159). The brief's strike phases already match 30 fps (heel 10.24→10.40 = 0.16 s), but its holds count 60 fps frames (2 frames = 0.033 s). *Default:* keep the locked 60 fps holds — doubling them would break the brief's ≤ 1.09× catch-up ceiling (a 0.10 s hold over 0.6 s is 1.17×) — and write the rate next to every frame count in the spec.
3. **Smears and particles on the moving train.** *Default:* flares, rings and splats use carrier-locked emitters; roof dust and sparks that should blow back get the train's velocity written into their emission; limb smears become composer-drawn train-space ribbons (Beams through recent limb positions) instead of Roblox Trails, keeping Trails only while the train is slowed or stopped (L03-0037, 0184).
4. **Web V's anchor in S09.** The east-rear follow camera points more than 80° away from the west-wall anchor (outside its ≈ 43° horizontal half-angle at 55°), so the audience never sees where the vault line attaches. *Default:* blend the S09 aim about 25 % toward the anchor between 14.55 and 14.70, as S04 does for web A; the camera stays east, so the screen-direction law holds (L03-0136).
5. **Strand rendering in `SpiderWebs316`.** Does a lengthening line keep its texel spacing or stretch, and do lines face the camera? *Default:* confirm offline from the recovery save; the module stays unchanged (§9.1), and any limitation is judged in S14b and S16 stills (L03-0081, 0174).
6. **Flash visibility at low frame rates.** A 2/60 s flash spans a single 30 Hz frame and can be missed when frame times jitter. *Default:* keep the warm two-frame look but guarantee at least one rendered flash frame (minimum 0.034 s), and add phase-offset 30 Hz runs to QA-VFX-03 (L03-0057).
7. **Gate G1 views.** *Default:* extend G1's 4/12/40-stud stills with the four critical shot views (S01 long lens, S08b close side, S13/S14a nose, S14c nose fill) and check chrome and glass under the low sun across them (L03-0169, 0172).
