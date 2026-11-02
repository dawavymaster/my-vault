---
title: "Spider-Man Ultimate 323 — Ledger 04 (studies and curricula)"
tags: [spider-man, ultimate, cutscene, phase-b, ledger, update-323]
date: 2026-10-22
status: phase-b-ledger
implementation: false
---

# Ledger 04 — studies and curricula (batch B04)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](../03%20Current%20cutscene%20teardown.md) · [batch list](../ledger_batches/batch_04.txt)

One entry per path in `ledger_batches/batch_04.txt` (137 paths), in batch order, grouped by folder. Ids, verdicts and fields follow the ledger plan §3. Shot, beat, contact, web, module and QA ids are the master brief's. "Proposal for Cn" marks a change the brief has not made; chapters decide in reconciliation (brief §11.5). No entry claims viewing media: where a note cites frames or video, the entry relies on the note's own written observations only. Totals and open questions for the lead are at the end.

## 90 Research Archive\Campaigns\Deep Archive

### L04-0001 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\How to use this archive.md`
- **Gist:** Archive retrieval guide: state scope, read rules first, pull two to four focused notes, and keep source claims, observations, proposals and test evidence apart.
- **Verdict:** CONSTRAINT
- **Applies to:** global; C6 (reference receipts), C8 (final report honesty); QA-VIS-02
- **How:** The four evidence kinds become the receipts' "review mode" column (memory for M1–M5 and M7; sampled frames only for the SM2 reveal frames, the Rivals sheets and `01 Cutscenes/References/cutscene-vfx`), and C8's report keeps Edit-verified, Play-verified and unverified apart. Ledger and chapter text may say "viewed" only for media actually opened.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\Deep Archive\Studies

### L04-0002 · S01–S16
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN01 From reference collection to a useful animatic.md`
- **Gist:** Ask a one-sentence production question before viewing references; block a rough set and animatic; give every shot a decision record (notice, change, ending motive, match).
- **Verdict:** APPLIED
- **Applies to:** S01–S16; C1, C8; build order §9.10 step 1; QA-VIS-01, QA-CAM-01
- **How:** Build step 1 is this note's animatic: all 22 camera shots with mannequin doubles on the moving train, reviewed for geography before any animation. Each shot's "Information" line is the decision record's "what the audience must notice". Proposal for C1: add "ends because" and "must match next" to each shot table so a cut's motive and continuity are written, not implied.
- **Check:** QA-VIS-01, QA-CAM-01

### L04-0003 · B5, B12, C-05..C-08, C-16, C-21..C-24
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN02 Whole-body contact and momentum laboratory.md`
- **Gist:** Mark support intervals and the root route before editing curves; design contact and root together; give a hand its prop only after the legs work.
- **Verdict:** APPLIED
- **Applies to:** brief §7.1 (support / root owner columns); C-05..C-08, C-16, C-21..C-24; S05, S12b; SpiderChoreography323 `plant`; C2, C3; QA-ANI-05
- **How:** §7.1's support and root-owner columns are this note's support intervals. C3 authors the target's 180° turn (5.40–6.00) as the note's pivot variant: the left foot pivots in place while the right steps around, each plant held. For the S12b run (Run2 legs from 19.00) the stride must be scaled to the root's train-space travel, because retiming legs or root alone produces sole drift.
- **Check:** QA-ANI-05

### L04-0004 · S05, S06, S14a, S15
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN03 Facial rigs that survive close-up cinematography.md`
- **Gist:** Define what a face must communicate at the shot's distance; test expressions and transitions from the real camera, including masks and hair near the face.
- **Verdict:** REFERENCE
- **Applies to:** S05, S06, S14a, S15; C1, C2
- **How:** R6 doubles have no facial rig and the mask stays (owner rule 10), so the note's "eyes establish the addressee, the head settles before speech" moves to Neck and Root: the head tilt after DLG_01 (7.00) and the look-back on "That should hold" (26.10–26.50). Its accessory check transfers: review S06's 3.2-stud head orbit and S14a's close front with real hats and hair, not a bare rig.
- **Check:** QA-CAM-04, QA-VIS-02

### L04-0005 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN04 Publishing rigs and shots without breaking continuity.md`
- **Gist:** A rig's names, axes, scale and attachments are a contract; keep working and approved states apart and rerun a small compatibility set per revision.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 joint map (§9.4) and pose convention (§9.5); UltimateClient101 V132N fallback list; `_pre323s` backups; C7, C8; QA-CON-03, QA-LIF-01
- **How:** 323 publishes beside 319 instead of replacing it: new module names, `_pre323s` backups of the edited modules, and V132N keeping 319/316/255/197 as fallbacks (C8's regression list loads each). The §9.4 joint map and §9.5 signs are the rig contract. Proposal for C8: a fixed harness pose set (`PERCH_CROUCH`, `FLYING_KICK_EXT`, `HANG_ONE_HAND`, `TS_BRACE`) rerun after any composer change; probes and visual review stay separate evidence.
- **Check:** QA-CON-03, QA-LIF-01, QA-VIS-02

### L04-0006 · S04, S06, S16
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN05 Camera movement that reveals action rather than obscures it.md`
- **Gist:** A camera move must change what the viewer understands; move aim separately from path, validate lens and aspect in-engine, and design the return.
- **Verdict:** APPLIED
- **Applies to:** S04, S06, S16; C1; SpiderDirector323 lease (§9.7); QA-CAM-02, QA-CAM-05, QA-LIF-03, QA-VIS-01
- **How:** S06 takes the note's partial-arc option: a 75° east-side sweep (azimuth 35°→110°) that never passes between the fighters, not a full orbit that would hide the fist. S04 holds aim on the torso and shifts it at motivated moments (30 % to anchor A at 4.25–4.45, to the landing roof from 4.70). C1's aspect checks keep subtitles off contacts; §9.7's lease is the return contract (QA-LIF-03).
- **Check:** QA-CAM-02, QA-CAM-05, QA-LIF-03, QA-VIS-01

### L04-0007 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN06 Combat UI state before decorative motion.md`
- **Gist:** Combat UI should model ready, committed, active, recovering and interrupted states before adding motion, and save its strongest accent for confirmed events.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — ability tiles and hit markers are HUD, which the cut hides (owner rule 9); its "strongest accent only for the confirmed decisive event" is already the single big stack at 17.00.
- **Check:** —

### L04-0008 · S05, S07, S09, S11b, S15, S16
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN07 Responsive combat HUD across input and screen changes.md`
- **Gist:** HUD layouts must adapt to input and screen shape; subtitles need reserved space because dramatic angles put faces and feet low in frame.
- **Verdict:** REFERENCE
- **Applies to:** subtitle windows of DLG_01 (S05), DLG_02 (S06/S07), DLG_04 (S09), DLG_03 (S11b), DLG_05 (S15/S16); C1 aspect checks; C5 subtitles; QA-CAM-05, QA-AUD-02
- **How:** The HUD half is N/A (HUD hidden). The subtitle half transfers: C1 checks each line's window at 16:9, 16:10, 4:3 and 21:9 so the white text never covers feet, hands or a contact. Riskiest: S09 (DLG_04 at 14.60 over the wall steps low in frame) and S15 (DLG_05 over the drop to the street), including a two-line wrap at 4:3.
- **Check:** QA-CAM-05, QA-AUD-02

### L04-0009 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN08 Profiling cinematic spectacle as a repeatable experiment.md`
- **Gist:** Make the expensive moment reproducible, measure per-interval frame times and repeated runs, and disable one layer at a time to find the real cost.
- **Verdict:** CONSTRAINT
- **Applies to:** brief §9.9; SpiderUltPreview323; C7 (performance plan), C8; QA-LIF-01, QA-LIF-04, QA-VFX-04
- **How:** §9.9 is measured this way: the harness replays the same 0–28.5 run with the shot cameras and reports average and worst frame (≤ 0.6 / 1.5 ms) with the heaviest instants named (the 17.00 hit stack; eight strands plus brake sparks at 23.75). Repeat runs must end at identical object counts. Over budget, disable one layer (bodies, train, FX, post, audio) at a time before cutting particles; first-use stalls go to §9.8 preload.
- **Check:** QA-LIF-01, QA-LIF-04, QA-VFX-04

### L04-0010 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\AN10 Current animation graphs and replication boundaries.md`
- **Gist:** Before adopting animation graphs, inventory who owns each state; keep presentation cues apart from authoritative outcomes; make interruptions reach a defined state.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (one root/joint owner, §7.1); SpiderDirector323 (watchdog END + 4, restore); server `DamageAt`; QA-CON-04, QA-LIF-03, QA-LIF-07
- **How:** No AnimationTrack or graph is used (local doubles posed by the composer, brief §1.3), so the graph API is out; its ownership rules stay: one writer per joint and root, client hit cues at 17.00 never decide damage (the server's DamageAt 17.00 is unchanged), and a target leaving mid-scene ends in the restore path rather than waiting for a marker.
- **Check:** QA-CON-04, QA-LIF-03, QA-LIF-07

### L04-0011 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Animation and production curriculum INDEX.md`
- **Gist:** Index of AN01–AN10 with evidence levels and a review packet per exercise: question, source passage, proposal, equal-condition comparison and a named failure cause.
- **Verdict:** REFERENCE
- **Applies to:** C8 evidence pack and `build log.md` (brief §12); QA-VIS-02, QA-VIS-03
- **How:** Its review packet is the shape of each build-log deviation and each before/after pair in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`: same camera and time for 319 versus 323 (e.g. the heel kick at 10.40), the rig and engine state, and a named cause ("Euler decomposition", "lag across a cut") instead of "needs polish". The study list itself is covered by L04-0002…0010.
- **Check:** QA-VIS-02, QA-VIS-03

### L04-0012 · S07, C-10..C-12
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG01 Responsive combat as a conversation between two players.md`
- **Gist:** Judge combat as a two-player exchange: startup, active and recovery are separate promises, guard needs a stable pose, and blocked hits must look different.
- **Verdict:** APPLIED
- **Applies to:** S07 (B7), C-10..C-12; C3 (target acting), C4, C5; QA-ANI-10, QA-VIS-01
- **How:** S07 keeps three distinct responses: the jab (9.40) and cross (9.70) meet a stable `BlockIdle` guard with a 0.3-stud recoil slide, small spark puffs and the lighter `punch`/`punch2`; the heel (10.40) breaks it (`BlockBreak` + `Medium1`, medium stack, `punch3` + `body`). The heel's 0.29 s anticipation (9.95–10.24) is the startup promise; the guard rise at 9.25–9.35 shows the defender acting.
- **Check:** QA-ANI-10, QA-VIS-01

### L04-0013 · S07, S10a, S10b
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\BG02 Ability readability and camera feedback in a crowded arena.md`
- **Gist:** Give each ability an information order — source and direction in anticipation, hit point at contact, body in recovery — with silhouette first and effects reinforcing.
- **Verdict:** APPLIED
- **Applies to:** C4 readability audit and quality tiers; S07, S10a, S10b; QA-VIS-01, QA-VFX-02, QA-VFX-04
- **How:** C4's per-contact audit follows this order: no burst before a strike (only smear Trails from 10.24 and 16.60), flare and ring at the witness on the contact frame, then the bodies regain priority as sparks fall away. Proposal for C4: the Low-graphics and ReducedFlashes tiers cut dust, secondary sparks and long trails first and keep the contact flare position, web lines and strike silhouettes.
- **Check:** QA-VIS-01, QA-VFX-02, QA-VFX-04

### L04-0014 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Battlegrounds combat curriculum INDEX.md`
- **Gist:** Index and reading order for four battlegrounds studies plus a ten-video queue, with an evidence ladder from descriptions up to instrumented play.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — study list and video queue; its evidence ladder repeats L04-0001 and its review questions repeat L04-0013.
- **Check:** —

### L04-0015 · —
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat UI production and Figma handoff.md`
- **Gist:** A Figma exercise for ability-card states, component properties, variables and 9-slice export inside the approved Inked Steel and Theme089 chrome.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — HUD cards and Figma handoff; the cut hides all HUD and adds no UI beyond letterbox, subtitles, vignette and fade.
- **Check:** —

## 90 Research Archive\Campaigns\Deep Archive\Studies\Combat

### L04-0016 · S07, S08a, S10b
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Combat readability and camera feedback.md`
- **Gist:** A combat image serves a decision: shape before brightness, impacts aligned with the force direction, both bodies visible, and bounded, owned camera accents.
- **Verdict:** APPLIED
- **Applies to:** C4 hit stacks at C-12, C-13, C-14, C-25; C1 shake impulses; SpiderFX323U; QA-VFX-02, QA-CAM-08, QA-VIS-01
- **How:** Each hit stack's dominant sparks follow the blow: sideways along the heel's circle at 10.40, upward at 11.25, down and east at 12.95, toward the nose (screen-right) at 17.00 — never only a symmetric radial puff, never a white screen. Shake impulses have a start, a peak (trauma 0.55 at 17.00) and decay to zero offset. Proposal for C8: one muted visual pass before the full mix.
- **Check:** QA-VFX-02, QA-CAM-08, QA-VIS-01

### L04-0017 · global
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\Combat\Responsive combat states and fair network feedback.md`
- **Gist:** Split an action into input, acceptance, active, contact, confirmation and cleanup events, each with its own clock domain, identity and expiry.
- **Verdict:** REFERENCE
- **Applies to:** brief §8.2 clock ownership; SpiderDirector323; CinemaAudio264 crossing and LATE window; QA-LIF-07, QA-AUD-02
- **How:** Its gameplay advice (buffers, hitstun, rollback) is outside the cut; its event discipline matches §8.2: cuts, audio and subtitles on real t from the server's `startedAt`, bodies on τ. A client that starts late skips expired cues through the crossing/LATE window instead of replaying anticipation, and QA-LIF-07 compares the damage number with the kick on one client, not across machine clocks.
- **Check:** QA-LIF-07, QA-AUD-02

## 90 Research Archive\Campaigns\Deep Archive\Studies (continued)

### L04-0018 · S03, S07
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\TikTok VFX and combat animation field notes.md`
- **Gist:** Sampled-frame notes: plain walls and colour-contrasted rigs explain elevation; guard and attack poses need negative space; curve shape, speed and camera up-vector are separate.
- **Verdict:** APPLIED
- **Applies to:** S03 (roll and up-vector), S07 (target guard silhouette); camera `keys` rig (C1, C7); QA-CAM-02, QA-VIS-01
- **How:** The curve lesson fixes how camera keys are evaluated: Catmull–Rom gives the path shape, the per-segment ease gives speed along it, and S03's 180°→0° roll uses an explicitly authored up-vector (brief §6), so none depends on the curve parameter. The boxing lesson applies to S07: the target's `BlockIdle` must show air between forearms, head and torso from the east camera.
- **Check:** QA-CAM-02, QA-VIS-01

### L04-0019 · S04, S09, S10b, S14c
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE04 Fire ice smoke and impacts as distinct materials.md`
- **Gist:** Material identity comes from shape, motion and persistence; an impact runs contact, directional displacement, then aftermath, with layers ending at different times.
- **Verdict:** APPLIED
- **Applies to:** C4 contact FX at 5.10, 14.75, 17.00, 17.50 and the beam-end dust after 24.95; SpiderFX323U; QA-VIS-01, QA-VFX-03
- **How:** Every contact effect starts on the contact frame (no dust before it), throws its displacement along the force and ends in stages (2-frame flash, then sparks, then dust, all gone within 1.5 s). The train is metal: roof contacts (landing 5.10, stomp 14.75, slam 17.50) lead with sparks and a thin grey grit puff, not a sand cloud; only the concrete beam end sheds a real dust fall after the stop.
- **Check:** QA-VIS-01, QA-VFX-03

### L04-0020 · S13, S14a, S14c
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE05 Smooth model silhouettes topology and sculpting.md`
- **Gist:** Silhouette geometry and surface shading are separate faults; judge curved models at their real camera distance under neutral and glossy light before adding polygons.
- **Verdict:** REFERENCE
- **Applies to:** gate G1 (brief §4.3); S13, S14a, S14c (close views of the nose); SpiderStage323; QA-VIS-02
- **How:** 323 models nothing (Monorail188 meshes copied and scaled ×1.6), so the sculpting advice is unused; its review method is G1's: stills of the car at 4, 12 and 40 studs under the 323 light, plus the S14c approach that stops the nose 5.5 studs from the lens, failing visible facets per the owner's smooth-model rule. Only scale (1.4–1.8) and colour may change.
- **Check:** QA-VIS-02

### L04-0021 · S02, S08b, S13, S16
- **Path:** `90 Research Archive\Campaigns\Deep Archive\Studies\VE09 Cinematic sets lighting and camera clearance.md`
- **Gist:** Plan set and camera together: a shot contract, simple masses first, deliberate foreground, no tangencies, role-separating light and scoped temporary lights.
- **Verdict:** APPLIED
- **Applies to:** S02, S08b, S13, S16; brief §4.5 actor lights; SpiderStage323, SpiderDirector323 restore; C1, C4; QA-LIF-02, QA-CAM-04, QA-CAM-05
- **How:** Role light is §4.5's warm key on Spider-Man (255,196,160, .7) and cool rim on the target (120,150,255, 1.0), never rimming the city, so look-alike suits separate. S02 is the note's rooftop-silhouette image, judged against simple masses before detail (build step 1); S08b's streaming facades are its deliberate foreground. Proposal for C1: a tangency check — no strand, ring or roof edge lined up with a head in S13 and S16.
- **Check:** QA-LIF-02, QA-CAM-04, QA-CAM-05

## 90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15

### L04-0022 · S14b, S16
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Arcane VALORANT - silhouette, energy body and cosmetic spectacle.md`
- **Gist:** Sampled stills of a skin reveal: a large energy body reads by silhouette before interior activity, and a small figure beside it sells scale.
- **Verdict:** REFERENCE
- **Applies to:** S14b, S16 (the strand fan); C1, C4; QA-CAM-05, QA-VIS-02
- **How:** The transferable idea is scale by relationship: in S14b and S16 the eight strands and the train read as one large shape because the small hero at the nose anchors them, so C4 keeps the strands as clean opaque spokes (owner rule 5) with no glow or particle fill that would blur the outline. The weapon designs, shooter HUD and cosmetic-power discussion are not used.
- **Check:** QA-CAM-05, QA-VIS-02

### L04-0023 · S01, S11b, S16
- **Path:** `90 Research Archive\Campaigns\Development Showcase Studies 2026-10-15\Beyond the Dark - architectural depth and focal hierarchy.md`
- **Gist:** Two official stills show a destination pulled forward by leading architectural lines, three scales of detail, and modules sharing one joining language.
- **Verdict:** REFERENCE
- **Applies to:** S01, S11b, S16; SpiderStage323 (track build); gate G1; QA-VIS-02
- **How:** S11b uses destination-by-leading-lines: the beam and the pylon row (about every 40 studs) converge on the cantilevered stub at z −400, with the lit street visible through the gap below it. S16 keeps three depth scales (train and strands, canyon walls, the avenue receding in haze). The module lesson applies to the copied 92-stud beam segments: cross-sections and trim must align at each join, checked in G1 stills before lighting hides a seam.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts

### L04-0024 · global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Animation diagnosis and contact polish.md`
- **Gist:** Diagnose before re-animating: name each defect precisely, separate world travel, pose, procedural correction and presentation, match stride to travel, land from incoming velocity.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 evaluation order (§9.2–9.3); SpiderUltPreview323 layer toggles; landings at 5.10, 15.60, 17.30; S12b stride; brief §12 report; C2, C7, C8; QA-ANI-04, QA-ANI-05, QA-ANI-06
- **How:** The composer's order is the note's four layers (root segment = travel, body layers = pose, constraints = correction, then camera/FX/audio), and the harness can toggle each so a pop is assigned to one layer. Landings start from the incoming pose and velocity (5.10 within 15 % of the train, then the declared 1.2-stud skid), never a canned reset. The report uses FIXED/IMPROVED/TESTED/FOUND/NEXT.
- **Check:** QA-ANI-04, QA-ANI-05, QA-ANI-06

### L04-0025 · S03, S05, S06
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Camera paths with readable action.md`
- **Gist:** Write each shot's subject, start and end composition and reason to cut; key orbits by explicit angle, centre, radius and aim; plan the camera's return.
- **Verdict:** APPLIED
- **Applies to:** S03, S05, S06; brief §9.7; C1, C7; QA-CAM-02, QA-CAM-07, QA-LIF-03, QA-LIF-05
- **How:** S06 is keyed as the note asks: a continuous azimuth (35°→110°), radius 3.2→3.6 and height +0.3→+0.8 around one centre (his head) with a separate aim, and S05's arc keys angle about z_mid (radius 9→13), so no shot interpolates two orientations. S03's roll is an authored up-vector, not a deprecated roll helper. Restore follows §9.7 (the subject falls back to the current Humanoid); test the 28.50 frame and the first controllable frame together.
- **Check:** QA-CAM-02, QA-CAM-07, QA-LIF-03, QA-LIF-05

### L04-0026 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Combat UI quality within approved art direction.md`
- **Gist:** A reusable prompt for fixing a named UI problem inside the Inked Steel direction: state models, truthful values, safe areas and motion that explains change.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — menu and HUD components outside the cinematic layer; its one cinematic remark (subtitles must fit the intended framing) is carried by L04-0008.
- **Check:** —

### L04-0027 · S10b, S14c, C-01..C-31
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for models maps UI and cinematic contact.md`
- **Gist:** Production brief: one focal point per beat, a quiet frame before a major event, paired-contact ledgers, and camera path kept separate from impact response.
- **Verdict:** APPLIED
- **Applies to:** brief §7.3 contact ledger; §8.2 (path on τ, shake on t); hushes before 17.00 and at 24.83; C1, C3, C5; QA-ANI-10, QA-AUD-03, QA-CAM-08
- **How:** Its paired-animation ledger (participants, support, start, held interval, release) is §7.3's C-rows, which C3 expands per frame, and its camera rule holds: the planned path runs on τ, the impact shake on real t, separately switchable. Its "quiet frame before the big event" is the hush that empties the beds 0.12 s before 17.00 and at 24.83; its modelling, texture and UI contracts are unused.
- **Check:** QA-ANI-10, QA-AUD-03, QA-CAM-08

### L04-0028 · global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Production prompt for readable arena spectacle and animation contracts.md`
- **Gist:** Build effects around a readable cause, animate contact before effects, document every cue's owner and cleanup, and design interrupted exits as carefully as normal ones.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 (lease guid check, exit paths); spec `fx` rows and §8.1; C7, C8; QA-LIF-03, QA-LIF-05, QA-ANI-02, QA-VIS-01
- **How:** §9.7's guid lease is the note's "a late callback must confirm it still owns the presentation": restore writes the camera only while `CameraLease323` matches. Proposal for C7: document each event and `fx` row with owner, trigger, repeat policy and cleanup, plus an enter / active / normal-exit / interrupted-exit diagram. The 17.00 flash may not hide a limb correction: the strike constraint's re-aim must pass QA-ANI-02 with effects off.
- **Check:** QA-LIF-03, QA-LIF-05, QA-ANI-02, QA-VIS-01

### L04-0029 · S04, S09, C-04, C-16, C-20
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Prompts\Weapon rigs and constrained animation review.md`
- **Gist:** Map every contact's state and reference space, give each relationship one owner, and match the evaluated world transform when ownership or parent space changes.
- **Verdict:** APPLIED
- **Applies to:** root `transfer` segments at 5.10 (S04) and 14.72–15.20 (S09); C-04, C-16, C-20; SpiderChoreography323; C2, C3, C7; QA-ANI-03, QA-ANI-04, QA-ANI-05
- **How:** Every contact names its space: roof plants, the edge hand (C-16) and wall steps (C-20) in train space; web anchors in city space. At each space change — the landing at 5.10 (city ballistic → train keys) and the vault release by 15.20 (city pendulum → train parabola) — the `transfer` segment matches world position and velocity (≤ 0.05 studs, 5 %), so the moving platform never causes a snap.
- **Check:** QA-ANI-03, QA-ANI-04, QA-ANI-05

## 90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies

### L04-0030 · S10a, S10b, S11a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Arena footage and combat information.md`
- **Gist:** Arena frames must show the opponent, the available actions and the fantasy; separate commitment, contact and aftermath, and log server contact apart from visuals.
- **Verdict:** REFERENCE
- **Applies to:** S10a–S11a (finisher sequence); C8 evidence pack; QA-LIF-07, QA-VIS-02
- **How:** The HUD and map advice is outside the cut; its five-moment capture transfers to the finisher: commitment (spring 16.60), contact (17.00, logged against the server's damage event), aftermath (the 17.50 slam burst and S11a cab sparks, visibly residual), restored readability (the dazed target clear at z 16 by 17.95). Proposal for C8: label these four stills in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`.
- **Check:** QA-LIF-07, QA-VIS-02

### L04-0031 · S10a, S10b, S12b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Battleground combat footprints and persistent HUD.md`
- **Gist:** A directional trace plus a localized endpoint explains an attack: the trail shows where movement went, the burst marks the event, debris carries the aftermath.
- **Verdict:** APPLIED
- **Applies to:** S10a/S10b (C-25), S12b (W-Z); C4; QA-VIS-01, QA-VFX-02
- **How:** The kick reads as trace plus endpoint: limb Trails from the spring (16.60) draw the path, the hit stack sits on witness K at 17.00, and only low-brightness sparks and grit remain after it; the 17.50 slam gets its own endpoint. The zip (19.97–20.30) uses the web line as its trace and a landing puff at 20.30, not a glowing tunnel. The persistent-HUD half is unused (HUD hidden).
- **Check:** QA-VIS-01, QA-VFX-02

### L04-0032 · S01, S02, S11a, S12a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Character identity and signature staging.md`
- **Gist:** Four character samples; for a rooftop watcher, decide what he watches and let head angle give the silhouette intent; plan a vehicle as a route.
- **Verdict:** APPLIED
- **Applies to:** S01, S02, S11a, S12a; C1, C2; QA-CAM-06, QA-VIS-01
- **How:** S02 is its rooftop study: he watches the train below, the perch gives a steep downward relation, and the head snap at 1.85 (Neck yaw 35°, pitch −25°) gives the silhouette intent, with only a bounded breathing layer (0.8° at 0.4 Hz). The train is planned as a route: toward the lens in S01, left to right in S12a, and only the authored lurch in S11a.
- **Check:** QA-CAM-06, QA-VIS-01

### L04-0033 · S01, S08b, S09, S11a, S14a, S14b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Charge mechanical contact and environment storytelling.md`
- **Gist:** Sampled stills of a short film: environment supports the action, reaction inserts clarify intent, and localized sparks reveal exactly where force acts.
- **Verdict:** APPLIED
- **Applies to:** train and contact sparks in S01, S08b, S09, S11a, S13–S14c; C4; QA-VIS-01, QA-VFX-04
- **How:** Every spark source has a named origin and stays local: the undercarriage–beam line (S01, ≤ 8/s), toe brushes (S08b), the stomp point (14.75), the cab seams under the lying target (17.60), under the nose from 21.8. Each is a concentrated burst, a short scatter blown toward +z by the train's wind, then a fade — never spread across the frame. S14a's strain close-up before S14b's wide is the note's human insert before the mechanical consequence.
- **Check:** QA-VIS-01, QA-VFX-04

### L04-0034 · S05, S06, S07, S10a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Directional slashes and shape hierarchy.md`
- **Gist:** Each effect needs one dominant gesture — line, crescent or spiral — tied to its source, with texture direction matching motion and the action axis set first.
- **Verdict:** REFERENCE
- **Applies to:** C4 smear Trails (heel, uppercut, kick); S05→S06 axis; QA-VIS-01
- **How:** Each smear Trail carries one gesture matching its strike — a flat arc for the heel (10.24–10.52), a rising stroke for the uppercut (11.13–11.33), a straight forward streak for the kick (from 16.60) — tapering toward the tail so the newest edge leads, never a backward-pointing tip. S05 establishes the attacker–target axis side-on before S06's orbit, so the orbit never has to re-teach it.
- **Check:** QA-VIS-01

### L04-0035 · S04, S07, S09, S10a, S12a, S12b, S13
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Doctor Strange color roles and temporal staging.md`
- **Gist:** Give each effect function a stable shape; document how an effect follows a hand and when it becomes world-placed; repeated visuals never repeat gameplay.
- **Verdict:** APPLIED
- **Applies to:** every W-id (W-A, W-P, W-V, W-Y1/2, W-Z, W-N1, W-S1…S10) and the cocoon; S12a→S12b; SpiderFX323U via SpiderWebs316; QA-WEB-01, QA-WEB-02
- **How:** Each web is the note's designed attachment: the start follows the firing wrist (`W.wrist`: left for W-A, right for W-V and W-Z), and at `stick` the end switches from flying to fixed — a city anchor, or a body part for W-P, W-Y1/2 and the pin splat W-N1 — with no drift afterwards. Its scale advice orders S12a (small runner, wide) before S12b (his intent at 45°). Spell colours and the time loop are unused.
- **Check:** QA-WEB-01, QA-WEB-02

### L04-0036 · S07, S08a, S08b, S10b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Fight coverage reactions and reflected staging.md`
- **Gist:** Label each shot's job — setup, contact, reaction, new threat, recovery; reactions never start before contact; a background figure can set up the next threat.
- **Verdict:** APPLIED
- **Applies to:** S08b (target silhouette at 14.0), S07, S08a, S10b; brief §7.5; C1, C3; QA-ANI-10, QA-CAM-05, QA-VIS-01
- **How:** S08b uses the background threat: the target's silhouette enters the top of the frame at 14.0 while the hang plays, smaller and cooler-lit than Spider-Man and never directly behind his head. Every hit reaction starts on its impact frame (HitPack sampled from impact at 10.40, 11.25, 12.95, 17.00), never earlier. §7.5's blocking map is its set map; the mirror technique is unused.
- **Check:** QA-ANI-10, QA-CAM-05, QA-VIS-01

### L04-0037 · S06
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Flash orbital scale and Lantern construct staging.md`
- **Gist:** Owner Injustice clips: keep a continuity anchor across scale changes; an orbit should reveal one relationship, with tracking kept separate from camera position.
- **Verdict:** REFERENCE
- **Applies to:** S06; brief §9.6 (scaled aim heights); C1; QA-CAM-02, QA-CAM-05
- **How:** Its orbit review transfers to S06: a slow, eased orbit around a nearly frozen world (train at 10 %, `Slash1` at 0.1×) makes the speed contrast; the aim stays on one region (his head + 0.4 toward the fist) and pulls to the fist once, at 8.9; aim heights on the target come from its measured scale (§9.6), not a fixed height. Earth laps and Lantern constructs are unused.
- **Check:** QA-CAM-02, QA-CAM-05

### L04-0038 · —
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Inventory motion and temporary affordances.md`
- **Gist:** An inventory concept: a lifted card, a contextual discard target and a settle explain drag-and-reorder; truthful state and cancellation matter more than easing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — inventory and loadout interaction; there are no menus in the cinematic layer.
- **Check:** —

### L04-0039 · S05–S10
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Map detail that supports arena combat.md`
- **Gist:** Map detail is a hierarchy — fighting area, navigation structure and identity layer — tuned to the camera and movement it must support.
- **Verdict:** REFERENCE
- **Applies to:** S05–S10 (roof-fight compositions); brief §4.3 train dressing, §7.5 plant margins; C1; QA-VIS-01
- **How:** The arena-map advice is mostly outside the cut; the hierarchy transfers to the roof fight: the roof is the fighting area (body kept plain light silver with one stripe), the car gaps and edges are the navigation structure (plants ≥ 0.6 from gaps, ≥ 0.5 from edges), and the streaming facades are the identity layer, kept lower in contrast than the two suits; the north crossing's open sky behind the 11.25 launch is the planned relief.
- **Check:** QA-VIS-01

### L04-0040 · S07, S09, S10a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Maul performance and weapon contact.md`
- **Gist:** Treat body and weapon as one system; review contact with trails off and markers on; finish in order: mechanics, contact, spacing, camera, then trails.
- **Verdict:** REFERENCE
- **Applies to:** brief §9.10 build order; smear Trail windows; SpiderUltPreview323 witness markers; C2, C4, C8; QA-ANI-10, QA-VIS-01
- **How:** Its finishing order is §9.10's: Act II bodies are reviewed effects-off before step 6 adds webs and VFX. Proposal for C8: during contact review the harness draws temporary witness markers (fist ends, sole centres, the target's chest point) instead of Trails. Smears stay short and resolve into a held pose (heel 10.24–10.52, uppercut 11.13–11.33, kick into the 17.00 hold); saber specifics are unused.
- **Check:** QA-ANI-10, QA-VIS-01

### L04-0041 · S05, S06, S07, C-09..C-13
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Naruto contact chains and clone staging.md`
- **Gist:** A held standoff precedes rapid exchanges; close views give intent and wides restore spacing; each beat is carried by a named limb contact.
- **Verdict:** APPLIED
- **Applies to:** S05→S06→S07; C-09..C-13; C3; QA-ANI-10, QA-ANI-11
- **How:** The cut follows this rhythm: a held standoff (S05) before the exchange, a close view for intent (S06), then the 30° side-on two-shot restoring spacing (S07). Each beat names its carrying contact — near miss (C-09, 0.5 ± 0.15 air), fists on the guard (C-10, C-11), heel on guard (C-12), fists under the chin (C-13). Clone staging is unused (the owner rejected tinted copies).
- **Check:** QA-ANI-10, QA-ANI-11

### L04-0042 · S02, S10b, S11a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Promotional animation and controlled spectacle.md`
- **Gist:** Show a visible cause before a release, plan foreground-to-landmark depth, avoid stacking orbit, roll and zoom, and leave a readable beat after the peak.
- **Verdict:** APPLIED
- **Applies to:** S02 (1.85–2.65), S10b→S11a, dialogue placement; C1, C2, C5; QA-VIS-01, QA-AUD-02
- **How:** Each release has a visible cause: the head snap at 1.85 and `LAUNCH_COIL` (weight forward over the toes, no backward drift) before the 2.65 step-off; the head-first look at 17.95 before the run. After the strongest event the cut holds a readable interval (the 3-frame hold, then 17.05–17.55 following the flight to the slam). No subtitle overlaps 16.60–17.55: DLG_04 ends 15.51 and DLG_03 starts 18.45.
- **Check:** QA-VIS-01, QA-AUD-02

### L04-0043 · S10b, S11a, S12a
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Release staging and cinematic contact.md`
- **Gist:** A release needs a stable anchor, a visible cause and consequence, one cue kept through the peak, and a wide that re-establishes everyone's position.
- **Verdict:** APPLIED
- **Applies to:** C-25 (17.00) → the 17.50 slam; S12a; C3, C4; QA-VFX-02, QA-ANI-14, QA-VIS-01
- **How:** The finisher keeps one cue through its peak: the 2-frame warm flash never blanks the target's silhouette, and the flight continues the kick's vector (−z, screen-right) to the expected consequence, the Nose-roof slam at 17.50 (z ≈ 19). The planted left toe anchors the spring (16.60), and S12a is the wide that re-establishes everyone after S11b. Sparks fade first, dust and the cab trickle last.
- **Check:** QA-VFX-02, QA-ANI-14, QA-VIS-01

### L04-0044 · global
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Research questions that drive quality.md`
- **Gist:** A queue of research questions; long prompts help only when they remove ambiguity about ownership, poses, camera return, references and pass criteria.
- **Verdict:** REFERENCE
- **Applies to:** the 323 package (brief, C1–C8, ledgers); chapter rule "write data, not adjectives" (01 §0.3)
- **How:** Its last question is the owner's 100k-word request: length helps only where it removes ambiguity, so the package is judged by its ownership table (§7.1), named poses (§7.4), lease (§9.7), receipts and §10 thresholds, not by repeated superlatives; each chapter claim should resolve to a §9.3 row or a QA id. Its other questions (camera-move comparisons, optimisation baselines) are carried by L04-0006 and L04-0009.
- **Check:** —

### L04-0045 · S07, S08a, S10b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Showcase contrast and combat readability.md`
- **Gist:** Split a strike into direction, contact and energy layers with separate ends; keep the brightest area small and at impact; large white cores erase bodies.
- **Verdict:** APPLIED
- **Applies to:** C4 hit stacks (C-12, C-13, C-14, C-25); brief §1.2 rule 6; QA-VFX-02, QA-VFX-04, QA-VIS-01
- **How:** The brightness budget is applied: the brightest small area is the contact point (flare at the witness) with darker warm sparks and the ring around it, and the only near-white element is the 2-frame warm flash (lights ≤ 2, bloom threshold ≥ 1.25) — never a large white core over a torso. Each layer ends on its own (flare, ring, sparks, dust). Its "geometry-led primary form" line is superseded by the owner's 2026-10-17 non-mesh rule.
- **Check:** QA-VFX-02, QA-VFX-04, QA-VIS-01

### L04-0046 · S13, S14a, S14b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Storm weather hierarchy and cinematic release.md`
- **Gist:** Storm's weather reads large through layered scales — hands as source, branches, atmosphere, a ground endpoint — and through a camera that goes close, then wide.
- **Verdict:** REFERENCE
- **Applies to:** S13, S14a, S14b; C1, C4; QA-CAM-05, QA-VIS-02
- **How:** The scale ladder transfers to the stitch: S13 frames the human-sized source (his hands spread at the nose), S14a goes closer to the strain, and S14b widens to what that effort controls — eight strands ending in splats on both walls, the environmental endpoints. Strands stay thin and opaque so his hands remain the visible controller. Storm's palettes and tactical UI are unused.
- **Check:** QA-CAM-05, QA-VIS-02

### L04-0047 · S02, S11a, S11b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Stormtrooper corridor staging and blaster readability.md`
- **Gist:** Characters' attention can establish a threat before it appears; narrow contrasting bolts read; muzzle, bolt, impact and smoke are separate cues.
- **Verdict:** REFERENCE
- **Applies to:** S02 (head snap 1.85), S11a→S11b (look forward 17.95, reveal 18.25); C1, C2; QA-VIS-01
- **How:** Its attention-first staging serves two reveals: at 17.95 Spider-Man looks forward head-first in S11a, and S11b then shows what he sees — the beam ending at z −400; at 1.85 his head snaps down to the train before the leap. Narrow, high-contrast web lines against the warm sky play the role of its readable bolts. Weapon handling and the corridor set are unused.
- **Check:** QA-VIS-01

### L04-0048 · S07, S09, S10a, S10b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Sword arcs and compact attack readability.md`
- **Gist:** Preparation, arc and recovery must separate; a trail clarifies the path only during the strike; clear motion trails after teleports; recovery lands somewhere useful.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U limb Trails; S07, S09, S10a/S10b; C2, C4; QA-VFX-03, QA-VIS-01
- **How:** Each limb Trail is enabled only inside its window (heel 10.24–10.52, uppercut 11.13–11.33, somersault 15.20–15.55, kick 16.60–17.30) with a leading edge and fading tail, and is cleared when enabled, so a double placed or transferred earlier (stage build, city→train) never draws a stray streak. After each strike the body arrives in a planned stance (e.g. by 10.70 after the heel) rather than snapping to idle.
- **Check:** QA-VFX-03, QA-VIS-01

### L04-0049 · S04, S09, S10b
- **Path:** `90 Research Archive\Campaigns\Intensive Research 2026-10-15\Studies\Thor identity and weapon led motion.md`
- **Gist:** Thor's kit: hammer grip and release ownership, a staged return catch, trails that avoid misleading lines, and slam bursts aligned with contact.
- **Verdict:** REFERENCE
- **Applies to:** landings at 5.10 (S04), 15.60 (S09), 17.30 (S10b); C2, C4; QA-ANI-07
- **How:** The Thor kit is unused; its slam rule transfers to the three landings: the dust burst sits on the contact frame and never hides soles sinking into the roof, so QA-ANI-07 runs with effects off. Its hand-to-projectile ownership handoff repeats the web-attachment rule in L04-0035.
- **Check:** QA-ANI-07

## 04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles

### L04-0050 · S07, S10a, S10b
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Batman - economical gadget combat.md`
- **Gist:** Batman profile: compact body-led strikes whose recovery serves the next decision, whole-body kicks, and aerial kicks split into launch, flight and landing.
- **Verdict:** REFERENCE
- **Applies to:** S10a/S10b flying kick phases; S07 strike recoveries; C2; QA-ANI-01, QA-ANI-09
- **How:** The Batman kit is unused; two rules transfer. The flying kick has three named phases — last support (left toe at 16.60), the root's 1.8-stud parabola with the legs extending along the travel (never a held pose skating sideways), first landing contact (three-point, 17.25–17.30). No strike snaps both shoulders to a symmetric idle on its contact frame (the note's twitch source); after the jab, cross and heel the arms continue to a planned guard.
- **Check:** QA-ANI-01, QA-ANI-09

### L04-0051 · S07, S09
- **Path:** `04 Characters and Pop Culture\Motion Atlas\Character Combat Profiles\Wonder Woman - defensive purpose and weapon transitions.md`
- **Gist:** Diana profile: defensive purpose, distinct bracelet-block silhouettes, an ownership ledger for shield, sword and lasso, and contact flashes that never mask crossing arms.
- **Verdict:** REFERENCE
- **Applies to:** S07 target guard (C-10, C-11); web paths from the wrist (W-V, W-Y1/2); C3, C4; QA-ANI-10, QA-VIS-01
- **How:** The Diana kit is unused; two rules transfer. The target's `BlockIdle` arms stay distinct, with no deep forearm interpenetration, and the block-impact puffs at 9.40 and 9.70 start exactly where the fist meets the forearm rather than covering a crossing fault. Like her lasso, each web leaves its wrist on a path clear of the firer's own head and torso (W-V fired back and up past his shoulder at 14.55).
- **Check:** QA-ANI-10, QA-VIS-01

## 02 R6 Animation\Motion Atlas\Manga Anime and Cartoon

### L04-0052 · all cuts (§8.1)
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\01 Translate manga panels into causal R6 shots.md`
- **Gist:** For every cut, write what is known, what becomes visible and what happens between pictures; keep one persistent cue and continuous effect history.
- **Verdict:** APPLIED
- **Applies to:** every cut in §8.1; C1, C4, C6; QA-CAM-01, QA-VFX-03, QA-VIS-01
- **How:** Each cut gets its three statements: S10a→S10b at 16.80 cuts mid-tuck so the extension and contact stay on screen, S08a→S08b at 13.40 follows the edge catch (13.30) rather than hiding it, and left-to-right travel is the persistent cue through S05–S10. Particles and web lines run on τ in world or train space and never restart at a cut. C6 receives the overhead staging sketches.
- **Check:** QA-CAM-01, QA-VFX-03, QA-VIS-01

### L04-0053 · S07, S08a, S10b, C-12, C-13, C-14, C-25
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\03 Build impact accents without inventing source timing.md`
- **Gist:** Define contact as a sentence, an effect-free pose pair and a graphic; give accents an envelope; state what a hold freezes and its frame rate.
- **Verdict:** APPLIED
- **Applies to:** brief §8.2 holds; C-12, C-13, C-14, C-25; C2, C4, C8; QA-ANI-10, QA-VIS-01
- **How:** §8.2 names what each hold freezes: τ stops for bodies, train, camera path and FX while shake and audio stay on real time, and no player is frozen. Frames are on the 60 fps grid (2 = 0.033 s, 3 = 0.05 s); the owner's frame counts state no rate (see Open questions). Proposal for C8: compare no-effect, contact-only and full variants at C-25.
- **Check:** QA-ANI-10, QA-VIS-01

### L04-0054 · global FX
- **Path:** `02 R6 Animation\Motion Atlas\Manga Anime and Cartoon\06 Choreograph effects as part of the body performance.md`
- **Gist:** Write the body event first, then give each effect layer a job, carrier, space and release; contact dust belongs to the world, not the actor.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U carrier spaces and the spec `fx` rows; C4; QA-VFX-03, QA-VIS-01
- **How:** Every FX row names its space: hit stacks, roof dust and sparks in train space (riding the car, drifting toward +z with the relative wind); web splats and beam-end dust in city space; smear Trails and actor lights on body parts. Nothing born at a contact is parented to an actor root, and each layer has its own release (the cab trickle ends at 19.1).
- **Check:** QA-VFX-03, QA-VIS-01

## 14 Studio Production\Motion Atlas\Production Bridges

### L04-0055 · global
- **Path:** `14 Studio Production\Motion Atlas\Production Bridges\06 Claude must earn animation approval with evidence.md`
- **Gist:** Approval needs evidence: report media actually opened, separate observed, owner-required and proposed, author in error-exposing passes, and grade evidence and appearance separately.
- **Verdict:** CONSTRAINT
- **Applies to:** global; brief §1.2 rule 11; build order §9.10; C2, C6, C8; QA-VIS-01, QA-VIS-02, QA-LIF-03
- **How:** The package uses its three columns: receipts mark "memory" versus inspected frames (observed), the owner rules and §10 thresholds (required), and chapter values as proposals. The build follows its passes — event plan, effects-off blockout from fixed and shot cameras, transitions and interrupts (QA-LIF-03), then non-mesh VFX — and C8 grades contact, continuity and appearance separately instead of one score.
- **Check:** QA-VIS-01, QA-VIS-02, QA-LIF-03

## 02 R6 Animation\Motion Atlas\Real Motion

### L04-0056 · S07, S10a, S10b, C-10..C-16, C-25
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\03 Judo balance and redirection as a two-body animation problem.md`
- **Gist:** Two connected bodies keep independent support; contacts have a visible start, held interval and release; witnesses use platform-local or body-local frames as appropriate.
- **Verdict:** APPLIED
- **Applies to:** SpiderChoreography323 `strike` and `hand` constraints; W-Y1/2 yank; C-04, C-10..C-16, C-25; C3, C7; QA-ANI-05, QA-ANI-10, QA-ANI-12
- **How:** The target is never parented to Spider-Man: in the twin yank (16.20–16.55) it staggers on its own planted steps while the lines pull. Each `strike`/`hand` weight rises only while the limb already travels to its witness and falls to zero right after the hold, so nothing pops on or pulls back. Witnesses are body-local on the other actor (C-10…C-14, C-25, scaled per §9.6) and train-local on roof and edge (C-04, C-16).
- **Check:** QA-ANI-05, QA-ANI-10, QA-ANI-12

### L04-0057 · S04, S08a, S09, S10b, S12b
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\04 Landing and deceleration as contact then settling.md`
- **Gist:** A landing is arrival, settling and readiness, with a stated intent to stop, continue or redirect; root deceleration and body shape need separate curves.
- **Verdict:** APPLIED
- **Applies to:** landings at 5.10, 13.25 (target), 15.60, 17.30, 20.30; C2, C3; QA-ANI-04, QA-ANI-06, QA-ANI-07
- **How:** Each landing names its intent: 5.10 continues (three-point, declared 1.2-stud skid to 5.25, hold to 5.35, rise to `READY` by 5.60); 15.60 stops into `READY_LOW`, ready for the run steps at 16.30; 17.30 stops three-point and rises 17.55–17.95; 20.30 redirects (drop over the front edge to the brace by 20.60). The body settles while the root decelerates — no second rebound — and dust rises from the support points only.
- **Check:** QA-ANI-04, QA-ANI-06, QA-ANI-07

### L04-0058 · global
- **Path:** `02 R6 Animation\Motion Atlas\Real Motion\06 Translate human and mocap reference into deliberate R6 staging.md`
- **Gist:** Record observations per interval, write a rig contract of what R6 lacks, decide retain/reinterpret/omit, smooth without losing snap, and declare the frame rate.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 reference tables (M1–M7); brief §9.5 rig contract; SpiderChoreography323 (no global smoothing, declared snaps); C2; QA-ANI-01, QA-ANI-02
- **How:** C6's per-reference table uses retain / reinterpret / omit (M3: retain the inverted frame and the held swan; reinterpret knees and elbows as rigid-block silhouettes; omit stepped animation), and §9.5 is the rig contract. No smoothing pass runs over the composed pose; strike frames keep their declared snaps (≤ 45°, ≤ 3 frames), per the owner's 2026-10-11 lesson that heavy smoothing dulled Spider197. Its frame-rate rule is raised in Open questions.
- **Check:** QA-ANI-01, QA-ANI-02

## 90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17

### L04-0059 · global
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Cross-game animation and VFX transfer.md`
- **Gist:** A matrix of sampled game references and what transfers; build each move effects-off first, then a contact core, then camera and secondary layers.
- **Verdict:** REFERENCE
- **Applies to:** brief §9.10 build order; C8 review categories; QA-VIS-01
- **How:** Its order matches §9.10 (bodies reviewed effects-off before VFX) and adds a middle pass: the minimal contact core (flare at the witness) before camera shake and secondary layers. Its six separate assessments — aesthetics, contact, continuity, readability, lifecycle, performance — map onto QA-VIS, QA-ANI-10, QA-CAM-01, QA-CAM-05, QA-LIF and §9.9. Its Eclipse/Forge tool framing does not apply (see Open questions).
- **Check:** QA-VIS-01

### L04-0060 · S10b, S13, S14a
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Forge property animation visual laboratory.md`
- **Gist:** Separate an emitter's property animation over the effect from each particle's lifetime curve; animate few properties; avoid double pulses that read as two hits.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U emitter curves; the hit light at 17.00; the 17.50 slam burst; brake sparks; C4; QA-VFX-02, QA-VFX-03
- **How:** C4 lists each property as either source-level on τ (brake-spark rate rising from 21.8 to ≤ 60/s; wind-streak rate from the train's relative speed; the hit light's single 0.3 s peak at 2) or per-particle over its lifetime (size and transparency sequences), never mixed. The finisher has one damage event, so the light has one peak and the 17.50 slam uses only sparks and grit — no flare or ring that could read as a second hit.
- **Check:** QA-VFX-02, QA-VFX-03

### L04-0061 · S05–S10
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Jujutsu Shenanigans punch and camera study.md`
- **Gist:** A stable floor reference makes travel and spacing readable; ledger each strike; finishers differ by composition and consequence; return to spatial context after the peak.
- **Verdict:** APPLIED
- **Applies to:** S05–S10 (roof edges and stripe as floor guides), S10b finisher; C1, C2; QA-CAM-06, QA-VIS-01
- **How:** The car's long roof edges and stripe play the road edges: S05–S09 keep one stable axis (east side, travel left to right) so spacing and recovery read, and §7.3 already gives each strike its support, facing, limb, witness and recovery. The finisher differs by composition (S10b's low three-quarter push-in arriving on frame 1020, the cut's only snap push-in) and by consequence (the flight to the nose and the runaway), not by brightness.
- **Check:** QA-CAM-06, QA-VIS-01

### L04-0062 · S07, C-10..C-13
- **Path:** `90 Research Archive\Campaigns\Plugin Ecosystem and Game Studies 2026-10-17\Strongest Battlegrounds and anime translation.md`
- **Gist:** Translate a move's force relationships, not its joint angles: rigid R6 arms sweep through staggered shoulder, torso and root rotation, never rapid random rotations.
- **Verdict:** APPLIED
- **Applies to:** brief §7.2 (hips lead the shoulder, the shoulder leads the fist by 1–2 frames); heel kick (≥ 300° root yaw); C2 pose library; QA-ANI-01, QA-ANI-09
- **How:** Rigid arms get their sweep from staggered body parts: §7.2's chain and the heel's ≥ 300° root yaw over 9.95–10.52 carry the action, with no small fast rotations standing in for elbows. Proposal for C2: every library pose passes a three-view check (side, front-oblique and its own shot camera) before it is keyed.
- **Check:** QA-ANI-01, QA-ANI-09

## 04 Characters and Pop Culture\Quality Expansion\Characters

### L04-0063 · S01, S11a
- **Path:** `04 Characters and Pop Culture\Quality Expansion\Characters\Poseidon.md`
- **Gist:** Mythological Poseidon dossier: a controlled body amid restless water, staged trident throws and catches, and a surf ride animated as balance on a moving support.
- **Verdict:** REFERENCE
- **Applies to:** S01 (target wind lean), S11a (lurch at 17.60); C2, C3; QA-ANI-05, QA-VIS-01
- **How:** The Poseidon kit is unused; its surf rule transfers to riding the train: a body on an accelerating support shows small hip and foot adjustments — the target's 8° wind lean in S01, and Spider-Man's short counter-lean, feet planted, when the cars pitch 1.5° at 17.60. At the 24.95 settle the brief keeps him deliberately still (exhaustion), an intended exception.
- **Check:** QA-ANI-05, QA-VIS-01

## 90 Research Archive\Campaigns\Quality Expansion\References

### L04-0064 · S07, S10b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R001 Frontlines  grounded camera and material hierarchy.md`
- **Gist:** Sampled trailer: a canyon's bounded sky opening reads as a destination, and a decisive event gains force when the frame before it is quieter.
- **Verdict:** REFERENCE
- **Applies to:** S07 (the 11.25 launch over the north crossing), S10b (hush before 17.00); C1, C5; QA-VIS-01, QA-AUD-03
- **How:** The canyon lesson is used where the brief stages it: the uppercut at 11.25 launches the target out of the enclosed canyon into the open sky over the north crossing (z 140–158), so the launch reads against sky; and the finisher is preceded by a quieter beat (beds out 0.12 s before 17.00) so the hit has room to change the image. The first-person weapon framing is unused.
- **Check:** QA-VIS-01, QA-AUD-03

### L04-0065 · S08b, S11b, S12a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R003 Doors Floor 2  visibility tension and environmental staging.md`
- **Gist:** Restrained staging with depth layers and repeated lights; a passing rhythm of stable landmarks makes speed visible.
- **Verdict:** REFERENCE
- **Applies to:** S08b, S11b, S12a; C1; QA-VIS-01
- **How:** Its "repeated landmarks make speed readable" lesson is carried by the pylon row (about every 40 studs) and the window bays: S08b's low side view streams facade windows past, and S11b's push runs over successive pylons toward the end, so speed reads against stable landmarks rather than blur. The horror withholding and dark palette are unused (golden hour).
- **Check:** QA-VIS-01

### L04-0066 · S05, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R004 Arsenal  expressive block rigs and readable weapon staging.md`
- **Gist:** Block rigs gain character from a few distinct poses; when faces are small or masked, shoulders, head angle and hands carry the expression.
- **Verdict:** REFERENCE
- **Applies to:** S05 (wrist flick, head tilt), S16 (`HERO_EASE`, salute); brief §7.4 poses; C2; QA-VIS-02
- **How:** With the mask kept, character lives in a few strong block poses (§7.4) and in shoulders, head angle and hands: the wrist flick (6.20–6.50) and 8° Neck roll (7.00) during DLG_01, `HERO_EASE` with the head turned 25°, and the two-finger salute at 27.40. No contact is shown only as a blurred frame. The weapon-staging specifics are unused.
- **Check:** QA-VIS-02

### L04-0067 · S05, S11a, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R007 Arcane Odyssey world scale, palette chapters, and heroic staging.md`
- **Gist:** Ordinary scale makes the extraordinary larger; over-shoulder shots must leave room for the opponent's response; finish on a readable consequence, not fading particles.
- **Verdict:** REFERENCE
- **Applies to:** S05 (over-shoulder start), S11a (dazed target), S16 (consequence image); C1, C3; QA-CAM-05, QA-VIS-02
- **How:** S05 starts over Spider-Man's left shoulder with the target's turn kept in open frame space, not behind his head, then arcs to side-on. Its "readable consequence" ending is S16 (stopped train at the edge, eight strands, cocooned target), and the dazed target in S11a keeps grounded shoulder contact with only a 40 % `Stunned` head layer, not a limp collapse.
- **Check:** QA-CAM-05, QA-VIS-02

### L04-0068 · S08b, S11a, S12b, S13, S14a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R008 Tower Defense X ensemble silhouettes and battlefield hierarchy.md`
- **Gist:** Ensembles need a shared objective and layered roles; a stable foreground object explains a camera riding a vehicle; colour roles stay distinct.
- **Verdict:** APPLIED
- **Applies to:** train-space cameras in S08b, S11a, S12b, S13, S14a; C1; QA-CAM-02, QA-CAM-07
- **How:** Every train-space camera keeps a piece of the train in frame as the note's anchor — the car's side wall in S08b, the nose roof in S11a, the roofline in S12b, the windshield behind him in S13/S14a — so the viewer reads that the camera rides the train while the city streams past; only the authored lurch (17.60) and S14a's ≤ 0.25° drift move them. Colour roles: warm hero key, cool target rim, cream webs.
- **Check:** QA-CAM-02, QA-CAM-07

### L04-0069 · S03, S04, S06, S14a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R012 Loomian Legacy Worlds Apart  historical portal continuity and encounter staging.md`
- **Gist:** When the background turns abstract the performer is the stable reference; arrivals get an establishing look; close shots keep one contextual landmark.
- **Verdict:** REFERENCE
- **Applies to:** S03, S04, S06, S14a; C1; QA-CAM-05, QA-VIS-01
- **How:** In S03, when the frame turns upside down, his silhouette (the swan held 3.30–3.60) is the stable reference while the city becomes a ceiling, and the train stays in frame as the destination. The arrival gets its establishing look: S04's aim blends 30 % toward the Mid roof from 4.70, so the landing place is known before 5.10. Close shots keep one landmark (S06 the target's arm; S14a the taut strands).
- **Check:** QA-CAM-05, QA-VIS-01

### L04-0070 · S01, S03, S08b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R013 Creatures of Sonaria  biome identity and nonhuman silhouette design.md`
- **Gist:** Nonhuman silhouettes and biomes; flight needs stable landmarks to show height, and weather reads when all secondary motion obeys one force direction.
- **Verdict:** APPLIED
- **Applies to:** the train's relative wind (+z in train space): S01 lean, S08b hang angle, wind streaks, dust and spark drift; S03 height references; C2, C4; QA-VIS-01
- **How:** One force direction drives every wind-like motion on the train: the relative wind (+z in train space, at train speed) sets the target's 8° lean in S01, the 35° hang angle in S08b and the drift of wind streaks, roof dust and sparks, so no layer contradicts another; in S06 it drops with the train to 10 %. In S03 the 156-high setback and the tower faces are the landmarks that show height. Creature design is unused.
- **Check:** QA-VIS-01

### L04-0071 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R016 Dungeon Quest Yokai Peak  combat scale and equipment readability.md`
- **Gist:** Sampled trailer on equipment silhouettes, arena thresholds and readable attack footprints against subdued architecture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-GAMEPLAY — area-attack footprints and loot silhouettes for dungeon combat; the cut has no area attacks or costume design, and its threshold-reveal idea is carried by L04-0032.
- **Check:** —

### L04-0072 · S04, S09, S13, S14a, S14b, S15
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R020 Fisch launch trailer  small actions, water staging, and surprise scale.md`
- **Gist:** A small action carries anticipation; a rod-and-line link must trace source to destination before showing tension; small gestures can reveal surprising scale.
- **Verdict:** APPLIED
- **Applies to:** web tension states (W-A, W-V, W-S1…S10); S13→S14b; SpiderFX323U via SpiderWebs316; C4; QA-WEB-01, QA-WEB-03, QA-WEB-05
- **How:** Its line lesson is the web state machine: each strand is first a correct link (wrist to a raycast-valid anchor), then shows tension — slack in flight, taut on the beat (W-A 4.40, W-V 14.70, each stitch strand 0.3–0.4 s after sticking), vibration under load, a whip on each snap (22.90, 23.65), gravity sag after 25.30. Its small-gesture/large-consequence idea is S13's wrist snaps answered by S14b's decelerating train.
- **Check:** QA-WEB-01, QA-WEB-03, QA-WEB-05

### L04-0073 · S03, S08b, global light
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R021 Dress To Impress Halloween  cinematic faces, motivated light, and material contrast.md`
- **Gist:** Motivated light separates dark figures without making costumes glow; identity must survive lighting changes; tilt sparingly and only with an architectural anchor.
- **Verdict:** APPLIED
- **Applies to:** brief §4.5 actor lights; S03 (inverted frame), S08b (4° roll); C1, C4; QA-CAM-07, QA-VIS-02
- **How:** The actor lights stay motivated: Spider-Man's warm key reads as the low sun down the avenue (ClockTime 17.6), the target's cool rim as sky fill, so neither looks like costume glow. The only tilts follow its rule — S03's inverted frame and S08b's constant 4° roll arrive when the situation turns unstable, each anchored by architecture. Proposal for C4: review a look-alike Spider-Man target in S07 and S06.
- **Check:** QA-CAM-07, QA-VIS-02

### L04-0074 · S03, S04, S12a, S12b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R024 Sonic Speed Simulator Sky Sanctuary  speed through architecture and route rhythm.md`
- **Gist:** Speed reads through passing landmarks and partial camera tracking; takeoff, flight and landing are one trajectory whose destination never changes across cuts.
- **Verdict:** APPLIED
- **Applies to:** S12a, S12b (run 19.00–19.95), S03–S04 (one trajectory into the 5.10 landing); C1, C2; QA-ANI-05, QA-ANI-14
- **How:** The run to the front is shown from the side (S12a wide, then S12b's follow with 0.10 s lag, which tracks only partially) so passing facades and pylons show progress, and Run2 strides are matched to train-space travel. The dive, swing and landing (S03–S04) form one trajectory whose destination — the Mid roof at train (−0.4, 0, 37.0) — is unchanged across the 4.20 cut.
- **Check:** QA-ANI-05, QA-ANI-14

### L04-0075 · S05, S09, S15, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R025 BedWars The Cage  ensemble acting, grounded contact, and a dramatic reveal.md`
- **Gist:** Ensemble block-rig acting needs roles and attention; contacts are part of the animation's structure; a reveal should leave a visibly changed state.
- **Verdict:** REFERENCE
- **Applies to:** target attention (turn 5.40–6.00, look up 14.90–15.40); the S15/S16 ending; C3; QA-VIS-01, QA-VIS-02
- **How:** Its attention rule applies to the two-person cast: the target always attends to Spider-Man — the turn at 5.40–6.00 starts with the head, and it looks up at him passing over (14.90–15.40) — never an unrelated idle loop. Its ending rule is S15/S16's visibly changed state (train stopped at the edge, cocooned target, slumped hero), not fading effects (also L04-0067).
- **Check:** QA-VIS-01, QA-VIS-02

### L04-0076 · S03, S06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R026 Wydkendrixk Roblox cinematic comparison.md`
- **Gist:** Owner's quality-bar clip: a large foreground body against a distant destination sells travel; dark close-ups need a rim; review in opaque, major-shape and full passes.
- **Verdict:** REFERENCE
- **Applies to:** S03 composition, S06 close orbit; C1, C8; QA-VIS-01, QA-CAM-05
- **How:** It informs S03: one readable foreground body (the falling hero, 6→14 studs from the lens) against a distant destination (the train far below), with open space between, sells the height. In S06's close orbit the masked head keeps a lit edge (warm key) so it does not merge into the crop. Proposal for C8: review effects in three passes — opaque bodies only, plus the largest impact and dust shapes, then fine particles and post.
- **Check:** QA-VIS-01, QA-CAM-05

### L04-0077 · S03, S13
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R027 Sukuna showcase and graphic staging.md`
- **Gist:** A reveal works by contrast with ordinary scale; judge poses as separated block masses from the shot camera; limit graphic punctuation frames.
- **Verdict:** REFERENCE
- **Applies to:** brief §7.4 signature poses; C2, C4; QA-VFX-01, QA-VFX-02, QA-VIS-02
- **How:** Its pose lesson applies: each signature pose is judged as separated block masses from its shot camera — `SWAN` with the arms clear of the head and the legs together, `TS_BRACE` with the arms clear of the torso. Its inverted black-and-white punctuation frames are not used: owner rule 4 (no comic treatments, 2026-10-20) and rule 6 (warm two-frame flash only) exclude them.
- **Check:** QA-VFX-01, QA-VFX-02, QA-VIS-02

### L04-0078 · S01–S16 (grade)
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R028 Asta ultimate and controlled spectacle.md`
- **Gist:** Start from a clean visual premise, reframe portrait promos for the game's aspect, let one directional event carry force, and plan a colour script.
- **Verdict:** REFERENCE
- **Applies to:** C4 per-shot grade (brief §4.5); S06; S10b; S15–S16; QA-VIS-03, QA-VFX-02
- **How:** Its colour-script idea fits C4's grade: a restrained golden opening (S01–S04), the cooled slow motion (S06: saturation −0.25, vignette .45) as the contrast state, the warm two-frame flash at 17.00 as the only bright strike, and a quiet warm aftermath (S15–S16) — brightness reserved for real state changes. Its portrait promo layout and overlays are unused.
- **Check:** QA-VIS-03, QA-VFX-02

### L04-0079 · S10b, S11a, S12a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R029 Batman super and mechanical choreography.md`
- **Gist:** Owner's Injustice clip: one wide frame holds attacker, target and vehicle route; reactions move masses in order; a vehicle is an animated character too.
- **Verdict:** APPLIED
- **Applies to:** the train (lurch 17.60, settle 24.95, undercarriage sparks); S12a; HitPack reactions; SpiderStage323; C3, C4; QA-ANI-10, QA-VIS-01
- **How:** The train is treated as the note's vehicle-as-character, never a rigid tween: the lurch at 17.60 (1.5° nose-down, −0.3 dy, 0.35 s recovery), the stop settle (0.15 surge, 0.3 s) and undercarriage sparks on the beam give it weight. S12a is its all-participants wide (train on its route, the open span, the runner on top). Each hit reaction moves the struck mass first, then head and pelvis, checked from the shot camera and a side view.
- **Check:** QA-ANI-10, QA-VIS-01

### L04-0080 · S02, S06, S14a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R031 Nisky Roblox animation bridge.md`
- **Gist:** A Blender-to-Studio bridge: diagnostic rigs, a pose-validation set on the target rig, curves tied to named problems, validation on the dressed character.
- **Verdict:** REFERENCE
- **Applies to:** C2 pose checks on dressed doubles; S02 head-led turn; S06/S14a close-ups; QA-CAM-04, QA-VIS-02
- **How:** Its Blender export route is not used (poses are composed in Luau, no uploads; brief §1.3), but two habits transfer: validate key poses on dressed doubles, because the player's hats, hair and accessories change clearances in S06's 3.2-stud orbit and S14a's close front; and stage arrivals asymmetrically — S02's head snap at 1.85 with the shoulders following 4 frames later.
- **Check:** QA-CAM-04, QA-VIS-02

### L04-0081 · C-03, C-05..C-08, S12b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R032 Joey Carlino foot contact study.md`
- **Gist:** Foot sliding is contact disagreeing with root travel; measure the intended support region (toe, sole or heel) and how far the root travels per plant.
- **Verdict:** APPLIED
- **Applies to:** QA-ANI-05 witness definitions (C-03, C-05..C-08, every plant); S12b strides; C3, C8; QA-ANI-05, QA-ANI-07
- **How:** Contact is measured at the declared support region: flat plants at the sole centre, the push-off C-03 at the toe corner on the capstone edge, the target's pivots (C-05…C-08, 5.40–6.00) at the pivot point, so rotating in place passes and drifting fails. Each S12b stride answers how far the root travels per plant, with no dip below the roof (≤ 0.1).
- **Check:** QA-ANI-05, QA-ANI-07

### L04-0082 · S07, S09, S10b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R034 Pierrick motion paths and weapon arcs.md`
- **Gist:** Motion paths make trajectories reviewable; name each kink's purpose before smoothing, watch the far end of long limbs, and judge path shape and spacing separately.
- **Verdict:** APPLIED
- **Applies to:** brief §7.2 arcs; SpiderUltPreview323 witness paths; C2, C8; QA-ANI-10, QA-ANI-14
- **How:** Proposal for C8: the harness plots motion paths for the witnesses, not the shoulders — fist ends for the jab and cross (a slight upward arc into C-10/C-11), the heel's sole (a horizontal circle around the support foot, 9.95–10.52), both soles in the kick — because a rigid R6 limb end magnifies small shoulder errors. Each kink must be named (preparation, recoil) before smoothing; spacing is reviewed separately from shape; Trails must follow these paths.
- **Check:** QA-ANI-10, QA-ANI-14

### L04-0083 · S02, S11a, S15, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R036 Riot character animation and readable intention.md`
- **Gist:** Characters must communicate intention before impressing: balanced asymmetry, a clear resting intention, attention before body, and eases chosen by what causes the speed change.
- **Verdict:** REFERENCE
- **Applies to:** S15 (`SLUMP`), S16 (`HERO_EASE`), the noticing beats in S02/S11a; the stop's ease; C2; QA-VIS-01, QA-VIS-02
- **How:** Its resting-intention rule separates S15 and S16: `SLUMP` (exhausted — hands toward the knees, head down, one slow breath) against `HERO_EASE` (composed — weight on the left leg, head turned 25° to the city), each readable as a silhouette. Noticing goes head first, then shoulders (S02 at 1.85; S11a at 17.95). Eases follow their cause: the stop's quadratic ease-out (23.80–24.95) is not a landing's impact-then-settle.
- **Check:** QA-VIS-01, QA-VIS-02

### L04-0084 · global camera
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R039 Roblox cutscene tutorial and camera handoff.md`
- **Gist:** Stage cutscenes relative to the actors, test camera paths with static proxies, treat FOV as an angle, and restore the camera only while owning it.
- **Verdict:** APPLIED
- **Applies to:** brief §9.6 (target scale and aim), §9.7 lease guid, §9.10 step 1, lens convention; C1, C7; QA-LIF-05, QA-CAM-04, QA-CAM-05
- **How:** Its warnings are all covered: camera paths are reviewed first with static mannequins (§9.10 step 1) and then separately from body motion; the target's scale (clamped 0.8–1.6, §9.6) moves aim points so no lens looks through a tall target's head (C1 checks 0.8 and 1.6); restore writes the camera back only while `CameraLease323` is ours. Lenses are vertical FOV degrees, never millimetres.
- **Check:** QA-LIF-05, QA-CAM-04, QA-CAM-05

### L04-0085 · S13, S14a, S14b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R040 Gravity cinematics and spatial legibility.md`
- **Gist:** Connect a gesture to its environmental response; establish ordinary support, break it with one clear event, then escalate while keeping one stable relationship.
- **Verdict:** REFERENCE
- **Applies to:** S13–S14b (strand taut → recoil → speed drop); B1 → B11 → B13–B14; C2, C4; QA-VIS-01
- **How:** Its gesture-and-response rule is the stitch: each wrist snap (R1 20.70 … L4 22.10) is answered by that strand going taut 0.3–0.4 s after sticking, a 2–4° shoulder recoil and a step down in train speed (54 → 47), so control reads as cause and effect; the delay itself reads as mass. Its ordinary → break → escalate shape matches B1 (cruise) → B11 (the 17.60 lurch) → B13–B14. The gravity visuals are unused.
- **Check:** QA-VIS-01

### L04-0086 · S15, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R043 Charge mechanical contact and restrained acting.md`
- **Gist:** Film stills: keep one dominant contact relationship, contrast organic and mechanical motion, show displacement before sparks, and end on a gesture tied to the action.
- **Verdict:** REFERENCE
- **Applies to:** S15–S16 aftermath gestures; C2; QA-VIS-01
- **How:** Its aftermath rule shapes S15–S16: every gesture follows from the stop — the arms drop as the strands slacken (25.30), a slump with one slow breath, the look back at the cocoon on "That should hold" (26.10–26.50), then the salute (27.40) — never a generic idle loop. Its localized-spark lesson is carried by L04-0033.
- **Check:** QA-VIS-01

### L04-0087 · S05–S10, S12b, S16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R045 Coffee Run lateral staging and environmental rhythm.md`
- **Gist:** Lateral, simply tracked staging makes travel, clearance and poses readable; returning to a familiar place frames the change; keep the hero's values off same-coloured backgrounds.
- **Verdict:** APPLIED
- **Applies to:** S05–S10 (east side, travel left to right), S12b, S16; C1, C4; QA-CAM-06, QA-VIS-01
- **How:** The fight is staged laterally — S05–S10 side-on from the east, travel left to right, long lens (S07 at 30°), plus S12b's side-on follow — so spacing and poses read without camera spin. S16 returns to the avenue S01 opened on, now with the train stopped. Proposal for C4: separate the red suit from the warm sky and the 17.00 flash with blue panels and edge light, not glow.
- **Check:** QA-CAM-06, QA-VIS-01

### L04-0088 · S04, S08a, S08b, S10b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R046 Hero drawn poses and dimensional staging.md`
- **Gist:** Give every limb of a grounded pose a job — support, gather, brace, counter — and keep evidence of momentum when a character loses and regains support.
- **Verdict:** APPLIED
- **Applies to:** `THREE_POINT_LAND` (5.10, 17.30); the S08a→S08b reversal; C-16; C2; QA-ANI-05, QA-VIS-02
- **How:** `THREE_POINT_LAND` gives each limb a job: the right hand plants and supports, the tucked legs gather the mass, the left arm swings back as counterweight, the head stays up toward the next target. The reversal is its three-pose test: support lost (12.95–13.15), the one-hand catch at 13.30 that keeps the momentum (body swung back 35°, damped sway), then the look and web shot (14.30–14.55) — no reset to a neutral hang.
- **Check:** QA-ANI-05, QA-VIS-02

### L04-0089 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R048 Charge making of and surface hierarchy.md`
- **Gist:** Making-of stills: facial form before wrinkles, sculpt versus topology, separate review representations, and detail budgeted to the viewing distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender sculpting, facial detail and topology; 323 models no faces or meshes (brief §1.3), and its separate-review-views idea is carried by L04-0020.
- **Check:** —

### L04-0090 · S05, S15, S16, C-16
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R050 Snow acting workflow and hand contact.md`
- **Gist:** A small acting task exposes contact and intention problems; review with a diagnostic view; act a line's intention, not every word.
- **Verdict:** APPLIED
- **Applies to:** DLG_01 (S05), DLG_05 (S15/S16), C-16; C2, C5; QA-AUD-02, QA-ANI-05
- **How:** Each quip gets one or two gestures tied to its intention, not motion on every word: DLG_01 — the wrist flick (6.20–6.50) and head tilt (7.00); DLG_05 — the look back at the cocoon on "That should hold" (26.10–26.50) and the head turn to the city on "Nice view, though" (≈ 27.20). Subtitles stay a separate layer. The hand on the roof edge (C-16) is approved only after a side view shows the palm on the edge, not floating.
- **Check:** QA-AUD-02, QA-ANI-05

### L04-0091 · S07, S09, S10a
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R053 Red slash hierarchy.md`
- **Gist:** One strong crescent carries a slash; the brightest edge has a job; keep world motion and texture motion separate; residue supports, never competes.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U limb Trails and web Beams (texture behaviour); C4; QA-VIS-01
- **How:** Its double-motion rule applies to the non-mesh carriers: a limb Trail's texture stretches over the ribbon rather than scrolling, and web Beams keep any texture scroll at zero unless it is the intended effect, so no pattern crawls against the limb or line. The bright edge sits at the leading end; residue is short and staggered (the owner's quick-dissipation preference). Its mesh-slash modelling and UV advice is superseded by the 2026-10-17 non-mesh rule.
- **Check:** QA-VIS-01

### L04-0092 · S10b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R054 Explosion timing and scale.md`
- **Gist:** An explosion changes jobs over time — announce, expand, decay — so core, perimeter, sparks and smoke need their own timing chart driven by elapsed time.
- **Verdict:** APPLIED
- **Applies to:** the 17.00 hit stack and the 17.50 slam burst; SpiderFX323U time-based decays; C4; QA-VFX-03, QA-VFX-04
- **How:** C4 gives the 17.00 stack an event chart per layer: onset on frame 1020, the flare's two-frame peak, the shock ring's expansion, sparks (≤ 26 at scale 1.45, a few dominant directions toward the nose), and the hit light decaying from 2 over 0.3 s — every curve driven by elapsed time, which removes the teardown's frame-rate-dependent hit light. Core and ring never peak together; nothing outlives 1.5 s.
- **Check:** QA-VFX-03, QA-VFX-04

### L04-0093 · S07, C-12, S10b
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R060 Red slash contact shapes.md`
- **Gist:** A slash's look depends on camera angle — edge-on it collapses to a line; compare action and camera planes, and tie contact accents to real hits.
- **Verdict:** APPLIED
- **Applies to:** the S07 heel smear (10.24–10.52) against S07's lens height; the S10b kick Trail; C1, C4; QA-VIS-01
- **How:** Its projection test flags the heel: the spinning heel sweeps a near-horizontal plane at chest height while S07's lens sits at train y 2.6, almost in that plane, so the smear can collapse to a line. Proposal for C1/C4: review 10.24–10.52 from S07; if the arc vanishes, accept it as an accent or give the heel Trail vertically separated attachments.
- **Check:** QA-VIS-01

### L04-0094 · S04, S06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R063 Cross impact and ground geometry.md`
- **Gist:** A compact graphic centre organizes a large release; straight forms mark contact and curves the release; nearly coplanar ground layers flicker.
- **Verdict:** REFERENCE
- **Applies to:** the 5.10 roof dust ring and the 8.02 sense ripple; C4; QA-VIS-01
- **How:** The cross symbol is unused (there is no area attack); two points transfer: a ring should grow from a clear centre (the sense ripple from his head at 8.02; the 5.10 dust ring from the three contact points), and flat ring particles on the roof sit just above the surface, oriented to it, so they neither flicker into the metal nor float.
- **Check:** QA-VIS-01

### L04-0095 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R068 Earth spikes material and contact.md`
- **Gist:** Emerging earth effects need a substrate-appropriate material, a believable base transition and a deliberate, quick ending.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — its substrate-matched response (metal sparks, concrete dust) is carried by L04-0019; the cut has no emerging terrain.
- **Check:** —

### L04-0096 · S06
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R071 Transformation aura and character framing.md`
- **Gist:** An aura should make the character more present: keep head, hands and chest readable, anchor big columns to the body, avoid snaps afterwards.
- **Verdict:** REFERENCE
- **Applies to:** the S06 sense ripple (8.02); C4; QA-VIS-01
- **How:** There is no transformation in the cut; its one aura-like effect, S06's sense ripple at 8.02, follows the rule — it expands once from his head, pale and at transparency ≥ .75, so his face and the slow head turn (8.15–8.55) stay the subject.
- **Check:** QA-VIS-01

### L04-0097 · S11a, S13, S14a, all webs
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R073 Tesla arcs spatial endpoints.md`
- **Gist:** Electrical arcs work as a graph of stable anchors with a varying middle; test attached effects on stationary, translating and rotating objects.
- **Verdict:** APPLIED
- **Applies to:** web vibration (W-P yank 10.85, W-Y1/2 16.20, stitch strain in S14a); train-mounted emitters (cab sparks from 17.60, brake sparks); SpiderFX323U; QA-WEB-01, QA-VFX-03
- **How:** Its anchor rules govern two things: a web's yank or strain vibration moves only the middle of the line while both endpoints stay fixed (wrist and anchor or body part); and every train-mounted emitter (cab sparks from 17.60, brake sparks under the nose) lives in train space and is checked with the train stopped, cruising and pitching through the 17.60 lurch, so nothing drifts between local and world space.
- **Check:** QA-WEB-01, QA-VFX-03

### L04-0098 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R076 Daily rewards hierarchy.md`
- **Gist:** Owner screenshot of a daily-reward calendar: an asymmetric climax card, consistent card anatomy, and passive countdowns that must not look clickable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — reward-screen layout; no menus appear in the cinematic layer.
- **Check:** —

### L04-0099 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R079 Ability key hierarchy.md`
- **Gist:** Owner crop of ability cards under a slanted meter: stable key tabs, peer labels and distinct cooldown versus unavailable states.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — combat HUD cards, hidden during the cut (owner rule 9).
- **Check:** —

### L04-0100 · —
- **Path:** `90 Research Archive\Campaigns\Quality Expansion\References\R087 Anime unit inventory.md`
- **Gist:** A portfolio inventory board: thin accent frames, currency readouts, risky adjacent equip actions and an untested empty state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-UI — inventory menu design outside the cinematic layer.
- **Check:** —

## 14 Studio Production\Quality Expansion\Workflows

### L04-0101 · global (body animation)
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Animation principles and Blender quality.md`
- **Gist:** The twelve principles as a practice: write each shot's physical sentence, compress rigid rigs through pose not scaling, block before spline, and verify in runtime.
- **Verdict:** CONSTRAINT
- **Applies to:** C1/C2 shot headers; brief §7.4 poses; brief §3.3 (no stepped animation); S06; SpiderChoreography323; QA-ANI-01, QA-ANI-05, QA-VIS-01
- **How:** Its per-shot record (subject, objective, supports, screen direction, strongest pose, exit) heads each C1/C2 shot section. Rigid R6 compression comes from root drop and tucked legs (`THREE_POINT_LAND` root −1.6, `READY_LOW` −1.0), never from scaling a double; stepped keys are a blocking-review aid only, never final (brief §3.3). Its "brief stillness, fast release, no prolonged slow motion" matches the owner's "boom boom bam" and the single authored slow motion in S06.
- **Check:** QA-ANI-01, QA-ANI-05, QA-VIS-01

### L04-0102 · S06, all cuts
- **Path:** `14 Studio Production\Quality Expansion\Workflows\Cutscene directing and camera craft.md`
- **Gist:** Directing method: one dramatic question, a job per shot, specs with coordinate frames, cuts never interpolated, and an owned camera with subtitles on one clock.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-CAM-01 (teardown defect 2); brief §9.7 (Focus written each frame), §8.2 (subtitles on real t), §3.2; S06 orbit; C1, C5, C7; QA-CAM-01, QA-CAM-04, QA-AUD-02, QA-LIF-03
- **How:** Its rules are the brief's camera contract: cuts are never interpolated (the teardown's five whip cuts), each frame writes `Focus` with CFrame and FOV (§9.7), and subtitles share the cue clock and clear on interrupt. S06 is its Mawarikomi case: an orbit around his head, outside both bodies (≥ 0.5 studs), releasing the stored motion when real time returns at 9.05.
- **Check:** QA-CAM-01, QA-CAM-04, QA-AUD-02, QA-LIF-03

## 02 R6 Animation\Development Encyclopedia\Animation Research

### L04-0103 · global (composer)
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\02 Compose procedural motion without accumulating stale poses.md`
- **Gist:** Give each joint one composition owner that combines a fresh authored base with requested offsets, never multiplying into the previous frame's result.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 (fresh base per frame, §9.3 layer → constraint order, one writer per joint); `look` constraint; noise layers; C7; QA-ANI-01, QA-ANI-03
- **How:** The composer rebuilds each pose every frame from authored sources — clip samples at τ, key layers, noise — then applies `plant`, `hand`, `strike`, `look` in the §9.3 order; it never multiplies into the previous Motor6D Transform, so a constant `look` cannot wind up. Proposal for C7: a frame-ownership diagram (base, final writer, update phase, offset frame per constraint) and a harness case holding S02's head look constant for 2 s to prove zero drift.
- **Check:** QA-ANI-01, QA-ANI-03

### L04-0104 · global (participants)
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\03 Prove animation replication with three observers.md`
- **Gist:** Compare performer, server and observer views of one action to separate replication, playback and movement faults before editing keyframes.
- **Verdict:** REFERENCE
- **Applies to:** UltimateClient101 participant routing; C8 Play checklist; QA-LIF-07, QA-VIS-04
- **How:** The cut replicates no animation: each participant's client composes it locally from the same spec and the server's `startedAt` (local Transform writes never replicate), and bystanders see nothing. Its protocol becomes C8's two-view Play check — caster client and target client compared at shared events (17.00 contact, 24.95 stop) — plus one late-starting client.
- **Check:** QA-LIF-07, QA-VIS-04

### L04-0105 · S11a, S12b, S15
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\04 Design a per-joint blend matrix for combat.md`
- **Gist:** Write a joint-coverage matrix per action and phase; hand ownership over only between compatible support states; change one variable per comparison.
- **Verdict:** APPLIED
- **Applies to:** spec body-layer masks and blend windows (§9.3); S11a, S12b, S15; C2, C3, C7; QA-ANI-01, QA-ANI-05
- **How:** C2 and C3 add its coverage matrix per beat: which layer owns Root, Neck, Right, Left, RLeg and LLeg in entry, strike, recovery and return — S12b's Run2 owns the legs while a key layer owns the pumping arms; S15's `HurtIdle` owns torso and arms over legs held by `plant`; S11a's 40 % `Stunned` touches only the head and upper body. Layer handovers happen between compatible support states, never by lengthening a fade.
- **Check:** QA-ANI-01, QA-ANI-05

### L04-0106 · —
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\06 Export equipment animation with a stable joint topology.md`
- **Gist:** Equipment animation needs a frozen joint topology, recorded rest offsets and handoffs that preserve the prop's world pose between parents.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-BLENDER — Blender export of weapon rigs; the cut holds no props and exports nothing (brief §1.3); its world-pose-at-handoff rule is carried by L04-0029.
- **Check:** —

### L04-0107 · S04, S05, S07, S09
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\07 Preserve anime timing through curve representation changes.md`
- **Gist:** Changing curve representation alters motion between keys; annotate intended holds, check angular direction, and let full spins travel the long way.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 root `keys` and `ballistic` spins: heel (≥ 300° yaw, 9.95–10.52), target turn (180°, 5.40–6.00), tuck flip (4.90–5.05), back-tuck (15.20–15.55); C2, C7; QA-ANI-01, QA-ANI-02, QA-ANI-03
- **How:** This is the teardown's root cause (Euler rows re-decomposed: the 179° hip flip) and it binds the composer: slerp takes the short way, so the heel's ≥ 300° yaw must be keyed as a scalar yaw curve (or keys ≤ 120° apart) converted per frame, and the target's 180° turn needs a middle key. Airborne flips use `ballistic` `spin = {axis, turns}`; annotated holds survive cleanup.
- **Check:** QA-ANI-01, QA-ANI-02, QA-ANI-03

### L04-0108 · C-04, C-16, C-30
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\09 Evaluate R6 contact reachability before adding IK.md`
- **Gist:** Before solving contacts, define the witness, classify each interval, test the rigid chain's reachable region, rank competing targets and use support-relative targets on moving platforms.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 `plant`, `hand`, `strike` (two-DOF rigid aims with residual reporting); C-04, C-16, C-30; C3, C7; QA-ANI-05, QA-ANI-07, QA-ANI-10
- **How:** The composer's constraints follow it: the witness is the limb's far end (sole, palm, fist end); each constraint holds only in its declared interval and in its support's space — train space for every roof, edge and nose contact, so nothing lags the moving train — and reports residual error instead of moving the root. Where contacts compete (C-04, C-30) C3 names the one that yields.
- **Check:** QA-ANI-05, QA-ANI-07, QA-ANI-10

### L04-0109 · global (lifecycle)
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\11 Treat animation assets and track caches as stateful resources.md`
- **Gist:** Separate asset, loaded track and playback occurrence; tie caches to a character generation; make readiness explicit with bounded fallbacks and per-occurrence handlers.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 readiness (§9.8), clip decode cache (§9.4), `_restore`; QA-LIF-03, QA-LIF-04, QA-LIF-06
- **How:** No AnimationTracks are loaded, but the resources follow its model: clip libraries are decoded once per director `new()` into a cache owned by that occurrence (§9.4); assets have explicit states with a bounded wait (`Stage:Ready()`, black for at most 1.00 s, then grey stand-ins with one warning, §9.8); every connection belongs to the occurrence and is released by an idempotent `_restore`, so back-to-back runs end with identical counts.
- **Check:** QA-LIF-03, QA-LIF-04, QA-LIF-06

### L04-0110 · global (interrupts)
- **Path:** `02 R6 Animation\Development Encyclopedia\Animation Research\12 Test interruptions as animation state transitions.md`
- **Gist:** Treat interruptions as transitions with named reasons, ranked test cases, planned visual exits and idempotent, token-checked cleanup.
- **Verdict:** CONSTRAINT
- **Applies to:** QA-LIF-03 interrupt matrix; SpiderDirector323 `_restore` and lease token; C8; QA-LIF-02, QA-LIF-03, QA-LIF-05
- **How:** QA-LIF-03's interrupt times sit on its ownership boundaries: 3.0 (mid-dive, inverted roll), 12.0 (target airborne between holds), 17.02 (inside the 3-frame hold), 24.0 (eight live strands plus brake sparks). Proposal for C8: add a respawn mid-hang (13.30–14.72) and a second `Destroy`. On any exit the camera lease is released at once and no cosmetic tail outlives teardown.
- **Check:** QA-LIF-02, QA-LIF-03, QA-LIF-05

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction

### L04-0111 · S07, C-10..C-13
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\01 Direct intentional anime timing without excusing twitch.md`
- **Gist:** Label every suspicious interval as accent, hold, transition, settle or unexplained; fix flurries by giving the lead, response and finish different jobs.
- **Verdict:** APPLIED
- **Applies to:** S07 strikes (9.40, 9.70, 10.40, 11.25); brief §8.2 holds; C2; QA-ANI-01, QA-ANI-02
- **How:** S07 already avoids its evenly timed flurry: jab (lead) and cross (response) change sides, the spinning heel (accent) changes level and direction, the uppercut rises. C2 labels every interval as accent, hold, transition or settle — any unlabelled motion is a defect — and each strike gets one return destination with no in-out-in reversal. §8.2 states which channels each hold pauses (bodies, train, camera path, FX; not shake or audio).
- **Check:** QA-ANI-01, QA-ANI-02

### L04-0112 · global (receipts)
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Animation Direction\04 Compare combat references without false quality scores.md`
- **Gist:** Compare one claim at a time with a card per reference — source, interval, review mode, transfer question, exclusion — and criterion states instead of scores.
- **Verdict:** CONSTRAINT
- **Applies to:** C6 receipts (brief §1.2 rule 11); QA-VIS-02 comparisons; C8
- **How:** C6's receipt rows gain its two fields: one transfer question (e.g. the Rivals swing sheet 18.3–19.3 s: where is the free arm at release?) and one exclusion (a sampled sheet cannot show sole contact). QA-VIS-02 stills are judged per criterion — intent, silhouette, support, continuity, recovery, presentation — as clear, questionable or not observable, never as one score, and like with like (our 17.00 kick beside the Rivals kick sheet, 25.8–27.3 s).
- **Check:** QA-VIS-02

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games

### L04-0113 · S07
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\03 Ryu - clean staging and a legible attack chain.md`
- **Gist:** A plain stage exposes range; give each action a reach envelope and make one action's end compatible with the next one's start before blending.
- **Verdict:** APPLIED
- **Applies to:** S07 clip chain (M1 9.30 → M2 9.59 → anticipation 9.95 → M3 10.24 → WebPull 10.60 → M4 11.13); brief §7.5 spacing; C2, C3; QA-ANI-01, QA-ANI-04, QA-ANI-10
- **How:** C2 builds the S07 chain this way: before any blend it compares each clip's end with the next clip's start — support leg, root yaw, arms, target direction — for M1→M2, M2→heel anticipation, M3→WebPull and →M4, adding a short authored transfer where they disagree instead of a long fade. Reach comes from the §7.5 step-ins (z 34.4 → 32.6), never from snapping the root to meet the guard.
- **Check:** QA-ANI-01, QA-ANI-04, QA-ANI-10

### L04-0114 · B5–B10
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\04 Naruto and Sasuke - purposeful hand-to-hand choreography.md`
- **Gist:** Choreograph each beat as an answer to the previous one, store each contact's spacing, facing and region, and never snap roots to make bodies meet.
- **Verdict:** APPLIED
- **Applies to:** the B5–B10 beat chain; C3 acting notes; QA-ANI-10, QA-ANI-12
- **How:** Each fight beat answers the last: the slip (9.05–9.25) answers the lunge, the guard answers the jab and cross, the heel breaks the guard, the hammer answers the launch, the stomp answers the hang, the vault answers the stomp. C3 stores each contact's distance, facing and arm-end region in train space, so no root snaps are needed (also L04-0041).
- **Check:** QA-ANI-10, QA-ANI-12

### L04-0115 · S07, S10a, S10b, C-12, C-25
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\05 Jin Mori - kick silhouettes and intentional exposure.md`
- **Gist:** Build a kick from three masses — torso, support leg, attack leg — with counter-diagonals, state grounded or airborne, and test silhouette boards at gameplay size.
- **Verdict:** APPLIED
- **Applies to:** the heel (9.95–10.70, C-12), the flying kick (16.60–17.30, C-25), `FLYING_KICK_EXT`; C2, C4; QA-ANI-09, QA-ANI-15, QA-VIS-02
- **How:** Both kicks use its three masses: the attack leg's diagonal against a counter-leaning torso (`FLYING_KICK_EXT` torso back 35°, arms swept back clear of the legs), with the heel's chamber made from body turn and support shift, not a knee. The heel is grounded; the flying kick has takeoff 16.60 and landing 17.25–17.30. Proposal for C2: four unlabelled silhouette boards per kick (anticipation, extension, recoil, recovery).
- **Check:** QA-ANI-09, QA-ANI-15, QA-VIS-02

### L04-0116 · S06, S12b
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Anime and Fighting Games\06 Naoya - speed staging without invisible gameplay.md`
- **Gist:** Speed reads through contrast between stillness and sudden displacement; trace high-speed root paths with a clear start and end; keep rigid-head reactions bounded.
- **Verdict:** APPLIED
- **Applies to:** S06 (stillness → snap at 9.05, fist pass 9.10), S12b zip (19.97–20.30), target head reactions; C1, C2, C3; QA-ANI-01, QA-ANI-11, QA-ANI-14
- **How:** S06 is its contrast: near-stillness at 10 % until 9.05, then real time snaps back and the fist whips past at 9.10, while the camera keeps normal speed. The zip (19.97–20.30) is a traced path — straight, slightly rising toward the nose anchor — with departure and arrival both visible, not a teleport. Hit reactions turn the target's head as a rigid block within QA-ANI-01's step limit.
- **Check:** QA-ANI-01, QA-ANI-11, QA-ANI-14

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies

### L04-0117 · S07, S08a, S10b
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Claude combat animation brief.md`
- **Gist:** Execution brief: write each strike's action contract, review bodies without effects from several views, preview hits, misses and interrupts, then add non-mesh accents.
- **Verdict:** CONSTRAINT
- **Applies to:** C2 strike phase tables (jab, cross, heel, uppercut, hammer, flying kick); brief §9.10 step 3; C3, C8; QA-ANI-09, QA-ANI-10, QA-VIS-01
- **How:** Each strike's C2 phase table opens with its action contract — intent, direction, contact witness, grounded or airborne, support leg, root owner (§7.1), duration, exit — e.g. the heel: grounded, left support, keys own the root, C-12 on the forearms at 10.40, exit to a planned stance by 10.70. Bodies pass an effect-, sound- and shake-free review from front, side, three-quarter and shot cameras before VFX (§9.10 step 3); C8 logs pass / revise / unknown, not a score.
- **Check:** QA-ANI-09, QA-ANI-10, QA-VIS-01

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab

### L04-0118 · S07
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\03 Compose anime fight rhythm without jitter.md`
- **Gist:** Align gameplay, body and presentation timelines; give a phrase one dominant beat; change something meaningful each strike; rank emphasis instead of maxing it.
- **Verdict:** APPLIED
- **Applies to:** the S07 phrase (9.30–11.75); brief §8.2 hold hierarchy; C2, C4, C5; QA-ANI-10, QA-VIS-01
- **How:** S07 is one phrase with one dominant beat, the uppercut launch at 11.25, and each strike changes something (sides, level, direction). Emphasis is ranked, not maxed: jab and cross get no hold and small puffs; heel and uppercut 2-frame holds and medium stacks; only the finisher (17.00) gets 3 frames, the big stack and the hush. Its three timelines are §8's DamageAt, τ and t.
- **Check:** QA-ANI-10, QA-VIS-01

### L04-0119 · global (QA)
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Production Lab\04 Audit R6 combat animation with reproducible evidence.md`
- **Gist:** Audit with a bounded claim, a preserved baseline, the first failing boundary, witnesses with units, complementary review passes and a defect ledger with evidence states.
- **Verdict:** CONSTRAINT
- **Applies to:** C8 probe catalogue and `build log.md` (brief §12); SpiderUltPreview323; QA-ANI-01, QA-LIF-01, QA-VIS-04
- **How:** C8's probes meet its standard: units and sampling stated (joints at 60 Hz, contacts at 240 Hz), each probe proven on a known-bad baseline (the teardown's 81 over-30° frames on SpiderData319), and each build-log defect moving from observed to repaired in spec, verified in harness, then verified in Play. High-risk intervals come first: clip-segment starts, the 17.00 hold, the 20.60 brace, the eight repeated stitch shots.
- **Check:** QA-ANI-01, QA-LIF-01, QA-VIS-04

## 02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat

### L04-0120 · S07, S08a, S10b
- **Path:** `02 R6 Animation\Development Encyclopedia\Combat Animation Studies\Roblox Combat\02 Tze - early Jujutsu Shenanigans impact readability.md`
- **Gist:** Sampled early-game frames: show attack direction before the flash, place the impact at the contact region, and check the first clear frame afterwards for follow-through.
- **Verdict:** APPLIED
- **Applies to:** C4 hit-stack placement at witnesses (C-10…C-14, C-25); C8 ablation pass; QA-VFX-02, QA-VIS-01
- **How:** Every hit stack sits at its contact witness — fist end on the forearm (C-10, C-11), heel on the guard (C-12), fists under the chin (C-13), the target's fists on his back (C-14), K on the chest (C-25) — never at a root, which reads as a body collision. Proposal for C8: check the first clear frame after each flash (e.g. 17.04) and run its one-layer-off ablation.
- **Check:** QA-VFX-02, QA-VIS-01

## 08 Scripting and APIs\Development Encyclopedia\Engineering Recipes

### L04-0121 · S00, global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\03 Streaming readiness for distant cinematic stages.md`
- **Gist:** Entering a distant stage is a transition: required anchors, a bounded wait, an authored fallback, a fixed stage frame and a missing-instance policy.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderStage323 `Ready()`; SpiderDirector323 black hold ≤ 1.00 s; stand-ins (§9.8); AssetStreaming310; spec web anchors (§4.6); C7, C8; QA-LIF-01, QA-LIF-03, QA-LIF-06
- **How:** §9.8 is this recipe: `Stage:Ready()` checks a required set (city, track and train placed, meshes no longer Loading/None); black holds at most 1.00 s, then grey stand-ins play with one warning. The stage frame O is fixed and every web anchor is a solved spec point, so missing scenery cannot move the origin or aim a line at world zero. Proposal for C8: a cold-client run without Spider323Assets.
- **Check:** QA-LIF-01, QA-LIF-03, QA-LIF-06

### L04-0122 · global (camera lease)
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\06 Camera leases and recovery when cinematics overlap.md`
- **Gist:** Treat the camera as a leased resource: tokened writes, release only your own state, a fixed recovery order, base path separate from shake, owner-counted visibility.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderDirector323 lease (§9.7), restore order, hidden players, shake composition; C7, C8; QA-LIF-02, QA-LIF-05, QA-CAM-08
- **How:** `CameraLease323` is its token: every frame and the restore check it, so a newer owner keeps the camera. Proposal for C7: restore in its order — invalidate the session, stop the Update binding, remove letterbox, subtitles and post, unhide players, release the lease — with shake added after the base path, so `CameraShake = false` leaves the path identical.
- **Check:** QA-LIF-02, QA-LIF-05, QA-CAM-08

### L04-0123 · global (diagnostics)
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\09 Bounded observability that explains a bad cinematic.md`
- **Gist:** Trace one action's lifecycle with IDs, generations, phases and reason codes in a bounded local ring, without personal data or per-frame logging.
- **Verdict:** REFERENCE
- **Applies to:** SpiderDirector323 warn-once paths (§9.8); harness report; C7, C8; QA-LIF-01, QA-LIF-05, QA-LIF-06
- **How:** The director's warn-once paths become bounded reason codes: `stage_timeout` (black reached 1.00 s), `standins` (Spider323Assets missing), `lease_lost` (camera restore skipped), `update_error` (pcall caught, scene ended), each with the session guid and real t, no player names or payloads. Proposal for C7: keep them in a small fixed ring the harness can print, so a bad run is explainable without per-frame logging.
- **Check:** QA-LIF-01, QA-LIF-05, QA-LIF-06

### L04-0124 · global (τ clock)
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Engineering Recipes\11 Timeline intervals keep R6 contact and VFX on one clock.md`
- **Gist:** Fire cues on half-open interval crossings, never equality; drive body, camera and VFX from one scene time; define seek and late-start policies.
- **Verdict:** CONSTRAINT
- **Applies to:** SpiderChoreography323 `C.Tau`; SpiderFX323U and CinemaAudio264 cue firing; late start; C7; QA-VFX-03, QA-LIF-01, QA-AUD-03
- **How:** Every spec event fires on the crossing (τprev, τ] — never on equality — so a 30 Hz client or the 17.00 hold cannot skip or double-fire a burst; bodies, train, camera path, webs and bursts read one τ, with cuts, audio, subtitles and shake on t (§8.2). On a late start, persistent states (webs, train, cocoon) evaluate at their current phase and expired bursts are skipped.
- **Check:** QA-VFX-03, QA-LIF-01, QA-AUD-03

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library

### L04-0125 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Animation Craft.md`
- **Gist:** Catalog of about fifty animation-craft video candidates (timing, body mechanics, graph editor, quaternions, foot sliding), almost all downloaded but not reviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an unreviewed video list; its quaternion/Euler and foot-slide items are the ones a C2/C7 writer would open first, with a receipt.
- **Check:** —

### L04-0126 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Cinematic Transitions.md`
- **Gist:** Two GDC talks (Uncharted 4 physics animation, The Last of Us melee) listed as downloaded but unreviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a two-item list of unreviewed talks.
- **Check:** —

### L04-0127 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Combat Animation.md`
- **Gist:** Catalog of official fighting-game and anime combat clips with linked sampled studies, plus unreviewed GDC talks.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a list; its studied clips are carried by L04-0113…0116.
- **Check:** —

### L04-0128 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Fighting-game Animation.md`
- **Gist:** Two GDC animation talks (bootcamp tricks, a Skullgirls live demo) listed as downloaded but unreviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a two-item list of unreviewed talks.
- **Check:** —

### L04-0129 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Gameplay Animation.md`
- **Gist:** Three Overwatch animation talks and recordings listed as downloaded but unreviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an unreviewed list of another game's talks.
- **Check:** —

### L04-0130 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\R6 Animation.md`
- **Gist:** Catalog of about forty R6 and Moon Animator fight, weapon and cutscene videos; two have sampled studies, the rest are unreviewed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — an unreviewed list; its studied distovi item is carried by L04-0134 (the Janxt study is outside this batch).
- **Check:** —

### L04-0131 · —
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Roblox Combat.md`
- **Gist:** Five screened Roblox combat sources, with notes on which became studies and which were excluded.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-RECORD — a source list; its Tze study is carried by L04-0120.
- **Check:** —

### L04-0132 · S04, S10b (M6)
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Reference Video Library\Traversal and Combat.md`
- **Gist:** Two Insomniac GDC talks on Marvel's Spider-Man cinematic production and Miles Morales performance research; one is downloaded but unreviewed.
- **Verdict:** REFERENCE
- **Applies to:** C6 (M6 receipts); S04, S10b; QA-VIS-02
- **How:** The downloaded Insomniac talk on Marvel's Spider-Man cinematic production is the vault's only primary production source behind M6, but it is unreviewed, so nothing in 323 may cite it yet. Proposal for C6: view its relevant section and write a receipt; until then M6 ideas (the S04 swing camera, the S10b finisher) stay labelled as SM2 reveal frames and memory.
- **Check:** QA-VIS-02

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies

### L04-0133 · all webs, S07, S09, S10a
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\Slythe - musical trails and color hierarchy.md`
- **Gist:** Sampled frames: layer a central actor, a primary path, secondary notes and short bursts; Beams connect points while Trails record history.
- **Verdict:** REFERENCE
- **Applies to:** SpiderFX323U carrier choice; C4; QA-WEB-01, QA-VIS-01
- **How:** Its carrier rule maps onto the cut: a line between two known points is a Beam job — every web, wrist to anchor or body part, through SpiderWebs316 — while a record of where a limb went is a Trail job (the four smear windows); neither substitutes for the other. The musical composition is unused.
- **Check:** QA-WEB-01, QA-VIS-01

### L04-0134 · global (pose library)
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Sampled Showcase Studies\distovi - R6 attack pose planning.md`
- **Gist:** Sampled tutorial frames: plan idle, anticipation, strike and follow-through poses, use arm-end witnesses for punches, and colour test-rig faces to expose bad rotations.
- **Verdict:** REFERENCE
- **Applies to:** C2 pose library; brief §9.5 sign table; SpiderUltPreview323; QA-ANI-01, QA-VIS-02
- **How:** Its coloured-face test rig suits §9.5's sign table — proposal for C8: a harness mannequin with front, back and side faces coloured, posed through every library pose, so a flipped sign (e.g. Left Shoulder −Z raising versus lowering the arm) shows at once. Its separate anticipation, strike and follow-through cards back C2's rule that preparation and recovery are distinct states, not smaller copies of the contact pose.
- **Check:** QA-ANI-01, QA-VIS-02

## 03 VFX\Development Encyclopedia\Spatial Non-mesh VFX

### L04-0135 · S06, S10b
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\01 Camera orbit exposes billboard assumptions.md`
- **Gist:** Particle orientation rules decide whether an effect keeps its meaning as the camera circles; define the camera domain and test front, side, rear and close.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U `ParticleEmitter.Orientation` per effect; the S06 orbit and the S10b push-in; C4; QA-VIS-01
- **How:** C4 sets each emitter's orientation by its camera-domain test: wind streaks and sparks `VelocityParallel` (streaks along their motion from any side); the roof dust ring flat and world-oriented (`VelocityPerpendicular` with a slight upward velocity) so it lies on the metal; the sense ripple and hit flare `FacingCamera` as perceptual accents. S06's 75° orbit and S10b's push-in are the review sweeps where a card ring could collapse to a line.
- **Check:** QA-VIS-01

### L04-0136 · S07, S09, S10a, S10b
- **Path:** `03 VFX\Development Encyclopedia\Spatial Non-mesh VFX\11 Curved ribbons expose sampling and twist errors.md`
- **Gist:** A Trail is a strip swept by two attachments: define edge meaning, sample tight curves, control twist, keep widths honest and break history before teleports.
- **Verdict:** APPLIED
- **Applies to:** SpiderFX323U limb Trails (heel 10.24–10.52, back-tuck 15.20–15.55, kick from 16.60); C4; QA-VIS-01, QA-VFX-03
- **How:** C4 specifies each limb Trail as it asks: which attachment edge leads; a small `MinLength` for the heel's tight circle and the back-tuck; `FaceCamera` off where the stroke plane carries meaning (heel, kick); narrow widths so a fist never reads as a blade; and a history break (`Clear`) before any reposition. The back-tuck's full rotation is checked from front and side for a twisted or folded strip.
- **Check:** QA-VIS-01, QA-VFX-03

## 90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17

### L04-0137 · global (C7)
- **Path:** `90 Research Archive\Campaigns\Roblox Development Encyclopedia 2026-10-17\Using the API and code archive.md`
- **Gist:** Use the API archive for a concrete question: check each member's security, context and deprecation, adapt examples into owned candidates, and report evidence states.
- **Verdict:** CONSTRAINT
- **Applies to:** C7 API citations; owner rule 12 (no plugin-only writes at runtime); C8 reporting; QA-LIF-01
- **How:** C7 cites each engine member it calls from the pinned archive with its security, context and deprecation fields — the same check that enforces owner rule 12 (no plugin-only writes such as CollisionFidelity or RenderFidelity at runtime) and rules out deprecated camera interpolation helpers; R15 migration advice is not applied to the R6 doubles. C8 reports passed, failed and unrun checks separately.
- **Check:** QA-LIF-01

## Batch totals

- **Entries:** 137, equal to the 137 paths in `ledger_batches/batch_04.txt`, in the same order, ids L04-0001…L04-0137. All 137 paths existed under their listed names on 2026-10-22 (the R0xx cards already carry the dash-free names), so no entry needed `resolved from:`.
- **Verdicts:** APPLIED 55 · CONSTRAINT 22 · REFERENCE 41 · SUPERSEDED 0 · NOT-APPLICABLE 19 (NA-RECORD 8, NA-UI 7, NA-BLENDER 2, NA-GAMEPLAY 1, NA-DUPLICATE 1).
- **Partly superseded content** is flagged inside entries rather than as whole-note verdicts, because each note's main lesson still applies: the "geometry-led primary form" line in L04-0045 and the mesh-slash modelling advice in L04-0091 (owner non-mesh rule, 2026-10-17); the inverted black-and-white punctuation frames in L04-0077 (owner rule 4, no comic treatments, 2026-10-20).
- **Media:** this writer opened no video or frame sheet; every observation about footage comes from the notes' own written sample descriptions, and no entry claims a viewing.

## Notes that change the cutscene most

1. **L04-0107 (curve representation):** quaternion slerp takes the short way, so the heel's ≥ 300° root yaw (9.95–10.52) and the target's 180° turn (5.40–6.00) cannot be two keys; C2/C7 must author spins as scalar angles or dense keys, or the composer recreates a 319-style flip.
2. **L04-0093 (slash projection):** the heel's near-horizontal smear plane sits almost level with S07's lens (train y 2.6) and can collapse to a line; C1/C4 must check and adjust.
3. **L04-0054, L04-0097, L04-0029, L04-0108 (spaces on a moving train):** every roof contact, emitter and dust burst lives in train space with the relative wind; city↔train transfers at 5.10 and 15.20 must match position and velocity; constraints use support-relative targets.
4. **L04-0124 (cue crossing):** events fire on (τprev, τ] crossings so the holds and low frame rates neither skip nor double-fire bursts; late starts rebuild persistent states and skip expired bursts.
5. **L04-0060, L04-0092 (one hit, one peak):** the hit light has a single time-based peak and the 17.50 slam uses sparks and grit only, so it cannot read as a second hit; this also removes the teardown's frame-rate-dependent hit light.
6. **L04-0118, L04-0111 (ranked emphasis):** S07 is one phrase with the uppercut launch as its dominant beat; holds, stacks and the hush are graded, not maxed.
7. **L04-0102, L04-0122 (camera contract):** no interpolation across cuts, `Focus` written every frame, a tokened lease with a fixed restore order, shake composed after the base path.
8. **L04-0053, L04-0058 (declared frame rate):** see open question 1.

## Open questions for the lead

1. **Frame rate behind the owner's frame counts.** The owner's kick standard (strike 3–6 frames, 2-frame contact hold) and the 2026-10-11 line (snappy strikes of 4–8 frames) state no frame rate, and brief §0 fixes 60 fps. At 60 fps the heel's strike window (M3 from 10.24 to contact 10.40) is 9.6 frames, the flying kick's extension (16.80–17.00) is 12 frames, and the locked 2-frame holds last 0.033 s. L04-0053, L04-0058, L04-0101 and L04-0111 (and the vault's owner-precedence footers) require a declared rate. *Default answer:* keep every locked time and hold; C2 defines "strike frames" as the final sweep in which the striking limb covers most of its path and keeps that sweep at 3–6 frames at 60 fps (0.05–0.10 s), counting the earlier part of the clip as late anticipation; QA-ANI-09 adds a strike-sweep frame count; the assumption goes into the build log. If the owner meant 30 fps, only the §8.2 hold lengths would change, which only the lead can authorize.
2. **Required authoring tools.** `99 Vault Administration/Rules/INDEX.md` ("Required tools", updated 2026-10-17) names Eclipse Animator for animation and camera authoring and VFX Forge for effects, and owner rules outrank the brief (§11.1); the brief composes poses, cameras and effects in Luau at runtime with no uploaded Animation assets (§1.3, §9). L04-0059 and L04-0060 assume the plugin route. *Default answer:* keep the runtime composer (Eclipse clips would normally be published as Animation assets, which §1.3 excludes), record the deviation and its reason in the build log and the final report, and ask the owner to confirm; Forge may be used only to preview emitter settings that SpiderFX323U then reproduces in code.
