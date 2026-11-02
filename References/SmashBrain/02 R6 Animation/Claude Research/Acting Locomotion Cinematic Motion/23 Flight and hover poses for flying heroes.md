---
title: "Flight and hover poses for flying heroes"
tags: [research, animation, flight, hover, cutscene, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Flight and hover poses for flying heroes

**Purpose:** give Claude a flight vocabulary for **cutscenes** (Superman-type, Iron Man-type, Green Lantern-type heroes). Owner rule (2026-10-21): flying characters' gameplay animations stay *exactly* the same. Nothing here authorises changing them.

## Mechanism (own words)

- **Flight character comes from takeoff and landing contrast.** In Game Anim's write-up of Marc Chu's ILM talk on *Iron Man*, director Jon Favreau's guidance is reported as: Superman takes off fast and lands slow, while Iron Man takes off slow and lands fast. Tony's takeoffs also had to visibly improve across the film. ILM based Iron Man's flight feel on a Snowspeeder and used **FK only** for flight. Wind-tunnel capture with the actor's feet tied together proved useful only as reference.
- **Why is the hero airborne?** JustSketchMe's flying-pose advice says to decide whether the hero is fleeing, rushing in or rescuing, because the reason drives the pose. Capes and hair should react to the flight path. Speed lines should be used sparingly.
- **State structure** (Fab superheroine flight pack listing): several flying stances by speed or personality, each with its own **takeoff and landing** (a subtle and an iconic landing), plus transitions to idle. The Harpy Eagle pack separates **hover, glide and idle**.
- **Physics intuition:** a hovering body without wings needs a believable "source of lift". The pose should balance around it. Thrusters under the hands and feet imply a CoG between them; "Kryptonian" flight implies the body leading with the head or fist.

## R6 translation: five flight poses

All are relative to the HRP, which carries world travel. Values are proposals.

| Pose | Root/torso | Arms | Legs | Motion |
|---|---|---|---|---|
| **Hover (calm)** | Torso upright or −3°, root height steady | Relaxed, 10–20° abduction (Iron Man: palms down, arms 30–40° abducted and pitched slightly forward) | Together; one leg pitched forward 5–10° (asymmetry) | Bob 0.1–0.2 studs at 0.4–0.6 Hz; legs lag the bob by 4–6 frames (overlap) |
| **Hover (alert)** | Torso forward 5–10°, square to the target | Guard or a fist ready | Slightly apart, both pitched back 5–10° | Bob reduced to 0.05; small yaw tracking of the target |
| **Cruise** | Body horizontal: HRP pitched 70–85° forward | Superman: one fist forward (shoulder pitch about 170–180°), the other at the side. Iron Man: both arms back along the body, palms back | Straight back, together, the rear one 5° lower | Slight roll sway ±3° over 1.5–2 s; cape/props trail |
| **Brake / stop** | HRP pitch swings back toward upright over 6–12 frames, overshooting 10° back | Arms flare forward and out (air-brake) | Legs swing forward under the body | Iron Man stops *fast* (6–8 frames); Superman *slow* (15–25 frames) |
| **Dive / strike approach** | Head-first, HRP pitched about 100–110° (past horizontal) | Fist leads, the other arm tucked | Tight together | Accelerate; the last 4–6 frames before impact are the fastest (no ease-in on contact) |

**Takeoff (Superman-type, fast):** crouch anticipation (root drop 0.4–0.6, arms back) for 6–10 frames, then launch. One frame of full stretch (arms up, body vertical), and the HRP travels 8–15 studs in the first 6 frames. Ground VFX: dust ring, non-mesh.

**Takeoff (Iron Man-type, slow):** thrusters ignite (VFX first, 4–8 frames), then the body lifts 0.5 studs, wobbles (a roll correction of ±4° once), stabilises, and *then* accelerates.

**Landing:** "iconic" means the hero lands into a deep crouch (owner tuck rule, root drop about 1.0) with one fist or knee to the ground (a Superman/Iron Man superhero landing), holds 8–15 frames, then rises over 15–20 frames. "Subtle" means the hero decelerates to a hover just above the ground, and the feet touch over 4–6 frames with a small root dip of 0.1.

## Failure checklist

- [ ] Are gameplay flier animations untouched (cutscene-only takes)?
- [ ] Does the takeoff/landing speed contrast fit the character?
- [ ] Does the hover have a lift logic (where is the support?) and a pose balanced around it?
- [ ] Does the hover bob avoid sinusoidal sync of all parts? The legs lag.
- [ ] Is the cruise pose readable from the shot camera? A pure side view of a horizontal R6 is a thin plank; prefer 3/4 from below or above.
- [ ] Are capes physical meshes animated with lag, and travel effects non-mesh trails or particles?

## Sources and what was read

- Game Anim, "ILM on building Iron Man" (Chu talk notes; Favreau takeoff/landing quote; FK-only flight): https://www.gameanim.com/2008/12/31/ilm-on-building-iron-man/. Fetched.
- JustSketchMe, "Create a flying pose": https://justsketch.me/create-a-flying-pose/. Fetched.
- Fab, superheroine animation pack listing (flight stances, takeoff/landing variants): https://www.fab.com/listings/ecab9538-137f-447a-8bb6-790b0aa40462. Search summary.
- Superhive, Harpy Eagle pack docs (hover, glide, idle clip separation): https://superhivemarket.com/products/harpy-eagle/docs. Search summary.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (fliers unchanged; Batman glide cape-to-wings morph).

## Evidence limits

No flight footage was viewed in this session. Pose values are original. Before authoring, inspect the vault's character footage for the specific flier (for example the Superman packet in Character Direction) and the existing approved flier animations.

## Next exercise

Read (without changing) the current gameplay flier animation data for one hero and note its hover bob. Design a cutscene takeoff that ends in the same hover pose, so a cutscene-to-gameplay handback is seamless.

Related: [Track B index](INDEX.md) · [Jumps and landings](24%20Jumps%20and%20landings%20as%20locomotion%20punctuation.md) · [Superman character direction](../../../04%20Characters%20and%20Pop%20Culture/Directed%20Production/Character%20Direction/INDEX.md) · [Aerial combat relationship](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/68%20Aerial%20combat%20needs%20a%20readable%20relationship%20between%20two%20moving%20bodies.md)
