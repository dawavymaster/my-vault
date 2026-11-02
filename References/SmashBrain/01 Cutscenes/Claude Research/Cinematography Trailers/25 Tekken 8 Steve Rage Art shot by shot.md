---
title: "Tekken 8 Steve Rage Art shot by shot"
tags: [research, cinematography, super-move, tekken, boxing, measured, claude-campaign, track-j]
date: 2026-10-25
---

# Tekken 8 Steve Rage Art shot by shot

**Purpose:** a measured breakdown of a **grounded melee** super. There are no portals or locations, only a boxer's combination in a dimmed arena. That makes it the right model for SMASH brawlers (Batman, Black Panther, Captain America, Garou, Arman Tsarukyan).

## Evidence
- File: `SmashBrain/90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/Zc-yMi05vBA/reference.mp4`, "TEKKEN 8 – Steve Fox Reveal & Gameplay Trailer" (Bandai Namco official upload, 134.4 s).
- Method: scene detection at threshold 0.2 over 97 to 110 s (12 segments, ASL 1.08 s), plus frames every 0.3 s from 97.0 to 109.0 s. Sheet: [Rage Art frames](Media/Tekken8%20Steve%20Rage%20Art%20frames%2097-109s.jpg).
- Gameplay rule context (Wikipedia, Tekken 7): a Rage Art is available only in Rage (low health), is used up for the round, triggers a cinematic if the first hit connects, and deals roughly 30% damage, with Tekken 7 later scaling damage against the user's remaining health.

## Shot table (as observed)

| # | Time (s) | Shot | What it does |
|---|---|---|---|
| 1 | 97.0–97.5 | Fight line, normal arena lighting | Last gameplay frame |
| 2 | 97.5–100.1 | **Low-angle push on Steve, stage dimmed blue-violet with HUD rings**, subtitle line "Now this is what I call fun!", then a face CU at 99.1 | Activation with dim stage (note 18), character line, about 2.6 s |
| 3 | ~99.4–100.0 | Fight line wide, Steve's first punch connecting | **Connect proven on the fight line** |
| 4 | 100.1–103.3 | Mid-distance orbiting shots of a body-head combination, sparks at each contact, victim launched (high angle at 101.2 to 101.5) | Exchange, with the camera circling (legal axis change on screen) |
| 5 | 103.3–105.5 | Closer OTS shots of hooks to the head, impact bursts, a radial blur at 105.1 | Escalation: closer framing, bigger bursts |
| 6 | 105.6–106.4 | CU of Steve's face, then MCU with line "And that's a… knockout!" | Pre-finisher acting beat, character voice |
| 7 | 106.9–107.8 | **Near-freeze on the final punch** with radial streaks | Graphic hold (note 19) |
| 8 | 108.1 | Wide swoosh arc sweeping the frame | Release |
| 9 | 108.4–109.1 | Fight line wide, victim landing, Steve posing, lighting restored | Handback composition |

The super window is about 11 s (97.5 to 108.4 s).

## Patterns worth copying
1. **Stage dim instead of a new location**, so grounded heroes stay in the arena.
2. **Framing escalation:** wide orbit, then OTS mid, then CU face, then a freeze on the fist. The camera gets closer as the combo builds.
3. **A voice line inside the super**, placed in a held CU, not over the fastest action.
4. **Orbit to cross the axis** during the exchange instead of cutting across it.
5. **Lighting restore timed with the return to the fight line.**

## Application to Smash Universe
- **Black Panther's Panther's Hunt** (note 61) can use the dim, three directional pounces with orbit between them, and an overhead drop.
- **Voice lines:** SMASH heroes have voice lines (Hero voice lines note), and the owner wants own-lines subtitled. Put one line in a held CU beat. Keep it moderation-safe (owner rules on wording).
- The 0.9 s freeze is acceptable as a *graphic hold* on contact, but the owner forbids slowing the final punch for Flash. Prefer a short hold (10 to 20 frames) and a fast release.

## Failure checklist
- [ ] A melee super that teleports to a random location with no reason (prefer the dim).
- [ ] Framing that never escalates (same distance throughout).
- [ ] A voice line over the busiest exchange, so it's lost.
- [ ] Stage stays dim after handback.

## Sources
- Vault media above (official Bandai Namco upload), sampled locally.
- Wikipedia "Tekken 7" (Rage Art and Rage Drive rules), read via the page text: https://en.wikipedia.org/wiki/Tekken_7 (secondary, a lead for mechanics).

## Evidence limits
Trailer footage, sampled. Rage Art rules come from Wikipedia about Tekken 7, so Tekken 8 specifics may differ.

## Next exercise
Re-time an existing SMASH melee ultimate's camera to the "escalating closeness" ladder (wide, OTS, CU, freeze) and compare.

![Rage Art frames](Media/Tekken8%20Steve%20Rage%20Art%20frames%2097-109s.jpg)

Related: [Stage dim](18%20Stage%20dim%20and%20abstract%20space%20during%20supers.md) · [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [Black Panther shot list](61%2040-second%20shot%20list%20Black%20Panther%20Panthers%20Hunt.md) · [INDEX](INDEX.md)
