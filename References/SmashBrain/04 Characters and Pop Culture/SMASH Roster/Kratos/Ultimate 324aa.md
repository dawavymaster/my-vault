---
title: "Kratos: Ultimate 324aa — THE GHOST OF SPARTA (cutscene)"
tags: [hero, kratos, ultimate, cutscene, update-324, qa]
date: 2026-10-24
status: authored + offline QA passed; Studio install / Edit probes pending (see "Studio")
---
# Kratos: Ultimate 324aa — THE GHOST OF SPARTA

Related: [Upgrade 324aa (moveset)](Upgrade%20324aa.md) · [Kratos](../Kratos.md) · [Spider-Man Ultimate 323 build log](../Spider-Man%20Ultimate%20323/06%20Build%20log.md) · [C8 QA](../Spider-Man%20Ultimate%20323/chapters/C8%20QA%20and%20acceptance.md) · [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)

## Why a new cut

The current cut (`KratosDirector125`, 72.5 s, damage at 72.0) is three times the length of every recent ultimate, its axe / blade beats are spread over a minute, and it predates the 323 contact and plant rules. 324aa keeps the hero's identity (Leviathan Axe, Blades of Chaos, Guardian Shield, Spartan Rage) and tells it as one escalating 24-second fight in the same snowbound ruin.

**Damage contract kept:** one damage event of **100** (splash 30 in 12, destruction 10 / 100) at the decisive contact. It moves with the cut: `ImpactAt = DamageAt = 18.45` (the Leviathan slam's ground impact), `Duration = 24.0`. With the switch off the 125 values (72.5 / 64.12 / 72.0) return.

## Reference receipts (viewed)

- GDC 2019 "Evolving God of War's Combat" (`90 Research Archive/Campaigns/Deep Archive/Media/Tutorials/hE5tWF-Ou2k.mp4`): sheet every 45 s + gameplay sheet 36:30-40:30 (`Pending324/kratos324aa/ref/sheet_combat_45s.jpg`, `sheet_gameplay.jpg`). Taken: the wide planted stance with the axe low in the right hand, the round shield on the left forearm, "strike assist" (Kratos moves toward his target so hits stay centred), hit reactions with reduced translation, air juggles.
- GDC "Creating a Deeper Emotional Connection: The Cinematography of God of War" (`90 Research Archive/Campaigns/Intensive Research 2026-10-15/Media/Tutorials/z0-ddTqz0XE.mp4`, sheet every 40 s, `sheet_cine.jpg`). Taken: the "one-er" (no cuts), motivated camera moves, 24 mm wide -> 120 mm tight lens changes instead of cuts, hand-held rawness.
- Limits: sampled stills, not full viewings.

## Beats (real seconds)

| t | Beat | Camera |
|---|---|---|
| 0-2.45 | Snow. Kratos walks in (four heavy steps), axe low; "You should not have come here." | S1 starts: low over his left shoulder, walking with him (no cut until 7.6) |
| 2.95-3.68 | Coil and **Leviathan throw** (release 3.55); the axe bites the target's chest at 3.68 (frost burst), he staggers | the lens turns with the axe and pushes 42 -> 30 |
| 3.85-5.05 | Kratos walks in, hand out; **recall** 4.70 rips the axe free and pulls the target off his feet into range; **catch** 5.05 | slides back to a profile two-shot |
| 5.60 / 5.98 | Axe **chop** and **backhand** (head snaps both ways) | |
| 6.22-6.42 | Guardian Shield opens, **shield bash** | |
| 6.72-7.35 | **Spartan kick** (owner kick standard: chamber, hips through, counter-lean, 2-frame hold, re-chamber); the target flies 7.6 studs and skids to a knee | hit-stop 2 frames; FOV punch |
| 7.6 CUT | Axe slung on the back, **Blades of Chaos** drawn, **ignite** 8.75 | S2 low front three-quarter on Kratos |
| 9.0 CUT | Two **lashes** (9.25 R, 9.55 L), the **hook** 10.08, the **yank** through the air, the **rising slash** 10.68, the target's back-tuck | S3 high wide over his shoulder (the chains read in full) |
| 11.3 CUT | The target lands lunging: haymaker -> **parry** 11.72 (gold flash, hit-stop) -> **shield bash** 12.25 (hit-stop) -> blade **whirl** 12.95 -> the target drops to his knees | S4 behind the target's shoulder, on the shield |
| 13.45 CUT | **Spartan Rage**: blades sheathed, the build (tremor), the **roar** 14.35 (fire aura, the blast knocks the rising target back), four **fists** 15.95-16.64, the **uppercut** 17.05 | S5 dirty over-the-shoulder of the kneeling target; the lens pushes 30 -> 19 on the roar, then out to profile |
| 17.15-18.45 | Kratos reaches back for the axe, frost runes charge, he **leaps**, meets the airborne target at the apex and **slams** him down (18.15); **IMPACT 18.45** (frost ring, ice shards, cold mist, cracks) = **damage** | tilts up with the launch, down with the slam |
| 18.45 CUT | Aftermath: the target flat on his back, frost settling; Kratos rises, looks down: "Stay down." | S6 high wide, slow crane down |
| 21.55 CUT | He turns, slings the axe and walks away into the snow; fade | S7 ground level past the fallen head |

Titles (the 125 style): LEVIATHAN AXE, BLADES OF CHAOS, SPARTAN RAGE. Subtitles plain white, only while a line shows. Letterbox 2.39:1. Six cuts in 24 s.

## How it is built

- **Bodies:** `Pending324/kratos324aa/ult/kr_ult.py` (Blender, the Gojo316 / Sukuna314 bm_core baker): keyed poses, grounding, planted feet that never slide (rigid-leg solver), automatic re-plant steps, contact aims last; baked at **60 fps** so a planted foot cannot drift between rows. Spike smoother: 24°/frame outside the declared hit snaps, 42°/frame inside them.
- **Camera:** `kr_cam.py` (shot keys from the baked bodies; hard cuts never interpolated).
- **Runtime:** `KratosChoreography324aa` (Lua port of `kr_rt.py`): decodes `KratosCine324aa` (packed int16 rows: 62 bytes per body frame, 20 per camera frame; children `kratos`, `target`, `camera` each < 195,000 chars; lives in `ServerStorage.OnDemand310`, streamed by `AssetStreaming310.Data322`).
- **Target scale rule (0.8-2.65):** the scaled target is `x' = s*x + T(t)`. `T` is constant while any of his feet is planted, so **every plant holds exactly**, and it is re-solved only while he is off the floor (9 grounded stretches; at each stretch's key second his spacing to Kratos is exact; stand-off `c*(s-1)` studs, 1.75 for his own haymaker, .3 otherwise). Airborne he keeps his chest height. Kratos is never scaled; after the slam he lands `3.2*(s-1)` studs further aside (while still airborne). The 323 composer's contact rule corrects the striking limbs: the contact frame's joint correction onto the nearest point of the scaled receiver (torso / head / legs, or Kratos' shield face), grown and released by a bell, never chasing.
- **Hit-stops:** 2 frames on the kick, the parry and the shield bash, caught up at 1.5x over the next 4 frames (no time lost; the camera and the server stay on real time).
- **Director:** `KratosDirector324aa` (GojoDirector315 structure): stage = `KratosStage125` reused in place, doubles = `CinematicActors104`, the axe placed on the double each frame (hand = Anim323's grip frame, back, or hidden while thrown), grade (cold daylight -> warm blades -> red rage -> cold impact -> drained), DOF on the long lens, shake (a faint hand-held drift + trauma on hits), FOV punches, restore of everything, a watchdog.
- **Effects:** `KratosFX324aaU` (non-mesh; props are parts or his own axe copy): snowfall, the axe flight / lodge / recall with frost, the blades and chains (each lash reaches the live target at its contact; hooked through the yank; orbit in the whirl), fire, the shield (unfold), parry flash, rage aura, fist / uppercut impacts, axe runes, the frost slam (ring, shards, mist, cracks), a short frost crust on the target. Lights <= 3, brightness <= 2.
- **Harness:** `ServerStorage.KratosUltPreview324aa` (atomic Edit sessions; children `QA323` and `ActorsShim323` copied unchanged from the Spider-Man 323 harness): `probe` runs QA323 steps / plants / contacts / camera on the cut; `compare125` measures the current cut and 324aa identically; `director` runs the real director for a stand-in player and reports timings and the census.

## QA — offline (kr_rt.py on the shipped data, 60 Hz, the C8 thresholds)

`Pending324/kratos324aa/ult/qa_offline.py --tau` (with the hit-stops), `qa_final.txt`:

| Target scale | Pops > 30°/frame (Kratos / target) | Frames > 45° inside hit snaps | Plants (windows, fails) | Contacts (12) | Camera aim > 6° / pos > 2.5 | Lens < 1.2 from a body | Bodies overlapping > .35 |
|---|---|---|---|---|---|---|---|
| 0.8 | 0 / 0 | 0 | 42 + 27, 0 | 12 / 12 | 0 / 0 | 0 | 2 frames (.36 arm / arm, .35 leg / arm) |
| 1.0 | 0 / 0 | 0 | 42 + 27, 0 | 12 / 12 | 0 / 0 | 0 | 0 |
| 1.3 | 0 / 0 | 0 | 42 + 27, 0 | 12 / 12 | 0 / 0 | 0 | 0 |
| 1.6 | 0 / 0 | 0 | 42 + 27, 0 | 12 / 12 | 0 / 0 | 0 | 0 |
| 2.0 | 0 / 0 | 0 | 42 + 27, 0 | 12 / 12 | 0 / 0 | 0 | 0 |

Contact gaps (lowest, studs; pass band -0.3 / -0.45 for weapons .. +0.35): at 1.0 K-02 .091, K-03 -.028, K-04 .305, K-05 -.011, K-10 .088, K-11 .112, K-13a-d .169 / -.097 / -.037 / .059, K-14 .148, K-15 .215; the worst at any scale is K-04 .347 (2.0).
Framing: Kratos' head (and the target where the shot is about him) in frame at every frame at 0.8 / 1.0 / 1.3; at 1.6 / 2.0 the giant's back-tuck apex leaves the top of frame for up to 0.08 s (11.30-11.38) and at 2.0 his parry recoil and the first roar frames edge out for a few frames (11.90-11.95, 15.42-15.48).

## QA — Studio (Edit harness)

(filled in after the install: QA323 probes at 0.8 / 1.0 / 1.3 / 1.6 / 2.0; before (125) vs after (324aa) on identical measures; director timing and census)

## Kill switch

Attribute `Kratos324aa` on `ReplicatedStorage.SpiderCombat.KratosMotion324aa` (shared with the moveset): `false` -> `KratosDirector324aa.new` hands the scene to `KratosDirector125`, and servers started after the change keep the 125 timings (`UltimateConfig101` skips the 324aa block).

## Owner play-test checklist

1. Use Kratos' T on a bot. Expect 24 s: the walk-in, the axe throw sticking in the bot, the recall pulling it in, axe / shield / kick, the blades, the parry, Spartan Rage, the Leviathan slam, "Stay down.", the walk away.
2. Watch the damage number: it lands on the slam's ground impact (about 18.5 s), once.
3. Watch the feet: no sliding during the walk-in, the kick, the parry and the landing.
4. Watch the contacts: the axe, shield, kick and fists touch the target; the blade tips reach it on each lash and stay hooked through the yank.
5. Use it on a big target (a Brute 1.38, the Plague Colossus 1.75 in Survival, or a giant ability) and on a small one: the same hits should land and the camera should pull back for the big one.
6. Set `KratosMotion324aa` attribute `Kratos324aa` = false, restart the test server: the old 72.5 s cut plays.
7. Afterwards press **Ctrl+S**, then **Publish**.
