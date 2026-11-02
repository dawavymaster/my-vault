---
title: Character weight classes as timing multipliers
tags: [research, animation, r6, weight, character, timing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Character weight classes as timing multipliers

**Purpose:** make a speedster, a brawler and a giant feel different with the same R6 body and the same server timing, by changing how presentation time is distributed inside a move.

## Mechanism

- **Weight perception** comes mostly from inertia: how long a body takes to start, how far it overshoots and how long it takes to settle. Cooper's fundamentals group this as **Inertia & Momentum** (Feel) and **Settling** (Fluidity).
- **Fighting games keep identity in the frame data:** a heavy's forward smash has 15 frames of startup versus a jab's 2, with long totals (47 f).
- **God of War's Kratos (Velazquez GDC 2019 coverage):** the team found a normal human motion set looked odd on Kratos's unusual build, so animation had to fit the body.
- **SMASH:** all heroes share the blocky R6 body (owner 2026-10-24), so identity must come from **timing distribution and pose amplitude**, not proportions. Server timings (contact seconds, hitstun) are fixed per hero, so weight lives *inside* those windows.
- **Owner examples:** Flash and the speedsters have special idle twitch and running clones; Battle Beast is a heavy mace-wielder at sB 1.18.

## R6 translation: a weight-class table (proposals)

Total move time and contact second stay fixed. These multipliers redistribute frames *within* startup and recovery:

| Class | Example heroes | Anticipation share | Release (fastest) frames | Contact hold | Overshoot | Settle | Root compression | Arc width |
|---|---|---|---|---|---|---|---|---|
| **Speedster** | Flash, Reverse-Flash, A-Train | 0.6× (minimal wind-up) | 1–2 | 1 f | 3–5° | short, 6 f | 0.05 | Tight, straight lines |
| **Agile fighter** | Spider-Man, Batman | 1.0× | 2–3 | 2 f | 5–8° | 8–10 f | 0.1–0.2 | Medium; acrobatic additions |
| **Brawler** | Superman, Omni-Man-type | 1.2× | 3 | 2 f | 8–10° | 10–12 f | 0.2–0.3 | Wide, torso-driven |
| **Heavy / giant** | Battle Beast, Bane | 1.4–1.6× | 3–4 | 2–3 f | 10–15° (the body is pulled by the weapon) | 14–18 f, with one root bob of 0.05 | 0.3–0.5 | Widest; big torso yaw |

**How to fit a 1.5× anticipation into a fixed contact second:** take frames from the *early* startup (the transition out of guard) rather than adding them. The heavy starts its wind-up immediately, with no idle frames, and arrives at the loaded extreme later; the release still takes 3–4 frames. Then lengthen the settle by eating into the "ready" frames of recovery. The input unlock does not move, but the body is still settling as control returns. A small, intentional amount of that reads as heft. Keep the last 4 frames before unlock already in a guard-compatible pose so the next action does not pop.

**Speedsters:** do not just play the standard clip faster. Remove the wind-up, keep a crisp 1-frame contact, and spend the saved frames on a sharper silhouette at contact or on the hero's signature effect (the approved Flash clones). Owner rule: Flash's clones are see-through real-model clones with no tint.

**Heavies and hitstop:** heavy classes can take +2 frames of client hitstop on their finishers ([hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)). They also look right with a slightly lower camera-trauma decay (shake lasts longer).

## Failure checklist

- [ ] Weight class changes server contact times or hitstun.
- [ ] Heavies made heavy by adding dead frames before the wind-up (input lag).
- [ ] A speedster equals the standard clip at higher playback speed (no identity).
- [ ] All heroes use identical overshoot and settle.
- [ ] A heavy's settle still moving when input unlocks by more than a few degrees (the next move pops).

## Sources and what was read

- [gameanim.com five fundamentals](https://www.gameanim.com/?p=52801): read the sub-concepts.
- [Ultimateframedata Mario](https://ultimateframedata.com/mario): read the jab versus smash frame values.
- Velazquez GDC 2019 coverage: search result snippets only ([Game Developer](https://www.gamedeveloper.com/art/video-animating-i-god-of-war-i-)); not watched.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (shared R6 body, Flash clones), [Character weight without slowing everything](../../Studio%20Practice/Animation%20Studio%20Methods/07%20Character%20weight%20without%20slowing%20everything.md).

## Evidence limits and next exercise

The multipliers are proposals. **Exercise:** take one shared M1 timing. Author speedster, brawler and heavy variants with identical contact frames and record them side by side at normal speed. Ask whether a viewer can rank them by weight with VFX off.

Related: [Index](INDEX.md) · [Anticipation](04%20Anticipation%20inside%20a%20responsive%20move.md) · [Weapon arcs](32%20Weapon%20and%20prop%20arcs%20without%20a%20wrist.md) · [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md)
