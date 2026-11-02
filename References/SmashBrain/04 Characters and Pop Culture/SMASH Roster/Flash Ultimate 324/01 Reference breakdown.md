---
title: "Flash Ultimate 324 — 01 Reference breakdown"
tags: [flash, ultimate, cutscene, references, choreography, camera, update-324]
date: 2026-10-24
status: research
---

# Flash 324 — reference breakdown (fight choreography and the revolving run camera)

Owner request (2026-10-24, verbatim): "Improve the FLash's cutscene, the fighting animations really suck. Kicks really suck, copy some stuff you see online and incorporate that revolving camera technique when he's running."

This note says what each reference does and what we take for the R6 cutscene. Everything is in our own words; no text is copied from the sources. Sources were read as articles and instructional pages (no video files were downloaded). The two vault stills below were viewed directly.

Related: [The Flash](../The%20Flash.md) · [02 Build and QA](02%20Build%20and%20QA.md) · [R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Spider-Man 323 C1 camera](../Spider-Man%20Ultimate%20323/chapters/C1%20Camera%20direction.md)

## What was looked at

| Reference | Source type | Viewed |
|---|---|---|
| Quicksilver kitchen sequence (X-Men: Days of Future Past) | production articles (fxguide, CGW / Rising Sun Pictures, Digital Trends) | text |
| CW *The Flash* speed and time-slow shots | fxguide production article on the series' speed effects | text |
| Snyder Justice League Flash time-slow beat | press coverage (Inverse) | text |
| *The Flash* (2023) speed shots | befores & afters (Wētā FX) | text |
| Kick mechanics: spinning hook, 540 / tornado, axe kick | Wikipedia (540 kick, roundhouse), MartialTalk threads, lowkickmma axe-kick guide, Evolve axe-kick guide, a biomechanics paper (redalyc) | text |
| Anime speed reads (smears, impact frames, "invisible cut") | animation explainers (GarageFarm smear frames, Sakuga explainer) | text |
| Vault stills `04 Characters and Pop Culture/References/dc-cinematic-20261014/11_Flash_Running.png`, `12_Flash_Braking.png` | owner reference images | viewed |

## Speed and camera references

### Quicksilver kitchen (slow-world orbit)
- **What it does.** Time is nearly frozen for everyone except the speedster. The camera drifts around him while water drops, bullets and debris hang in the air. He moves at a casual, readable pace, so the joke is the contrast: the world is stopped and he is relaxed. The production shot high frame rate on rigs that circled the actor, then rebuilt the room in CG so the hanging water could react to surfaces.
- **What we take.** The world freezes (particles at a time scale near zero, the target holds still) while Flash keeps moving in a slow, clear stride, and the camera circles him. The frozen world must have things *in* it (suspended dust, paper, sparks) or the freeze does not read.

### CW *The Flash* (time-slow and lightning tied to motion)
- **What it does.** The show ramps footage between real time and slow motion. The digital double takes the shots where time slows around him. The lightning is generated from his motion and speed, so it streams off the limbs that are moving fastest.
- **What we take.** A **speed ramp**: real time → slow (orbit) → a hard snap back to real time on the cut into the hits. Lightning comes off the body and the feet and follows his motion, not a fixed cage.

### Snyder Justice League (the time-slow run)
- **What it does.** Slow-motion speedster action with lightning crackling over the body, and the sound almost muted, so the moment feels inside his head.
- **What we take.** During the orbit the grade cools and desaturates slightly and the depth of field narrows on Flash (him sharp, the city soft). The return to real time gets the colour and punch back.

### *The Flash* (2023) — separate the speedster's clock from the camera's
- **What it does.** The VFX team treated the speed of the Flash, the speed of the camera and the speed of the world as three different clocks, and kept changing how they relate inside one shot.
- **What we take.** This is exactly our implementation: the **camera runs on real time** (a smooth orbit), **the bodies run on a slowed clock τ**, and at the cut τ jumps back to the real clock. Because the sprint cycle repeats every 13 frames, the jump is chosen as a whole number of strides so the pose is identical across the cut (no pop).

### Bullet-time / time-slice orbit
- **What it does.** The camera circles a subject that is frozen (bullet time) or barely moving (time slice). A moving subject in a near-frozen world often looks more alive than a dead freeze.
- **What we take.** Time-slice, not a freeze: Flash keeps striding at about a quarter speed while the camera completes most of a circle around him. Keep the subject centred and the circle steady so the eye stays on him.

### Anime speed reads (smears, impact frames, invisible cuts)
- **What it does.** Speed is suggested rather than shown: smear or multiple-limb frames during a flurry, a short hard impact frame on contact, and "teleport" cuts where the attacker is simply somewhere else on the next beat.
- **What we take, Roblox-safe.** No mesh afterimages (owner: no Flash afterimages, non-mesh only). Flurries alternate fists every 2 frames at 30 fps (4 at 60) so the arms read as pumping, with the existing fist-blur beams and streaks. Dashes stay 3–4 frames of blur. Contacts keep a 1–2 frame hold and a short hero-tint flash (existing FX), no comic treatment.

## Kick mechanics (what makes a kick look like a kick)

### Roundhouse (rear leg, to the ribs or head)
- Knee chambers high first, hips stay square during the chamber.
- The support foot pivots on its ball about 90–180° so the heel turns toward the target. This is what turns the hips over.
- The hips roll over, the leg extends to horizontal, the shin or instep lands. The torso leans away as a counterweight, and the arms swing the other way.
- The leg re-chambers fast and is set down on purpose.
- **R6 build:** root yaw 70–100° about the planted foot (the foot spins in place), kicking leg rolled out at the hip to ~80–95°, torso lean away 20–35°, arms counter-swing. Contact hold 2 frames.

### Spinning hook kick (heel to the head)
- The front foot plants and pivots, the body turns away from the target, and the head turns first so the eyes find the target over the shoulder.
- Order of rotation: head, shoulders, hips, then the kicking leg.
- The knee rises high and tight, the leg extends past the target and then whips back so the heel hooks through. The support knee stays soft. The leg recoils fast.
- **R6 build:** a 360° root yaw over 9–12 frames (≤ 30°/frame at 30 fps) about the planted foot; the neck leads the torso by ~25°; the leg rolls out to ~100° at the hip in the last quarter of the spin; torso leans away ~35°; contact = heel side of the foot on the head; recoil and set down.

### Tornado / 540 (jumping spin kick)
- A swing of the non-kicking leg and the arms drives the take-off and spin. About one full turn happens in the air before the kick fires.
- **R6 build (airborne, Flash after the juggle):** a 360° yaw in the air with the legs tucked, then the kicking leg snaps out on the last quarter turn; arms wrap in for the spin and fling out for the strike.

### Axe kick (heel driven down)
- The straight leg rises overhead (often in an arc across the body), the momentum stops at the top and reverses, and the heel is driven straight down. The body leans back as the leg rises and folds over it as the heel falls.
- **R6 build (the spike that ends barrage 1):** the leg swings up past vertical over 5–6 frames, a 1-frame hang at the top, then drops ~150° in 3–4 frames onto the airborne target's chest; the torso pitches forward over the kick.

### Spinning back kick (barrage 2, from behind)
- Turn the back to the target, look over the shoulder, chamber the knee to the chest, then drive the heel straight back in a line. The torso tips forward as the counterweight.
- **R6 build:** root yaw ~180°, neck looks back, kicking leg chambered (pitched forward into the torso per the crouch standard) then driven to −85° (straight back), torso pitch forward 30–40°, arms forward.

## How this turns into our rules for 324
1. Every strike: load → 2–3 frame strike (30 fps) → 1–2 frame contact hold → recovery; flurries at 2-frame spacing.
2. Every kick follows the owner standard (anticipation 0.15–0.3 s with a weight shift and coil, root yaw or torso pitch ≥ 15° inside the last 0.3 s, a pivoting support foot that stays planted, counter-lean, opposite arm swing, 2-frame hold, a planned set-down).
3. Real reactions: the target's torso snaps first in the hit direction, the head follows, the arms fly, heavy hits push a declared step.
4. The run: a **revolving camera** (time-slice orbit around Flash while the world is slowed, lightning on him, him in focus), then a hard cut back to real time into the brake and the barrage.
5. Camera limits from Spider-Man 323: ≤ 6° aim change and ≤ 2.5 studs per 60 Hz frame inside a shot, roll 0 unless declared, movie letterbox (10 %).

## Sources
- fxguide, *X-Men: Days of Future Past* (Quicksilver): https://www.fxguide.com/?p=50744
- CGW, Rising Sun Pictures makes time stand still: https://www.cgw.com/Press-Center/Web-Exclusives/2014/Rising-Sun-Pictures-Makes-Time-Stand-Still.aspx
- Digital Trends on the Quicksilver scene: https://digitaltrends.com/?p=725746
- fxguide on the CW series' speed effects: https://www.fxguide.com/?p=55644
- befores & afters, Wētā FX on *The Flash* (2023): https://beforesandafters.com/2023/07/21/how-weta-fx-made-a-missile-peel-around-supergirl-and-two-flash-characters-do-the-dos-a-dos/
- Inverse on the Snyder Flash time-slow beat: https://www.inverse.com/entertainment/the-flash-bad-cgi-vfx
- 540 kick: https://en.wikipedia.org/wiki/540_kick · Roundhouse kick: https://en.wikipedia.org/wiki/Roundhouse_kick
- Spinning hook kick discussion: https://www.martialtalk.com/threads/spinning-hook-kick-foot-first-or-hip-first.132627/
- Axe kick: https://lowkickmma.com/axe-kick · https://evolve-university.com/blog/ultimate-guide-to-the-axe-kick-in-muay-thai/ · https://www.redalyc.org/pdf/3010/301042304013.pdf
- Smear frames: https://garagefarm.net/jp-blog/smear-frames-enhancing-motion-in-animation · Sakuga explainer: https://nihonnarratives.substack.com/p/sakuga-animation
