---
title: "Matrix: controls and input layout across the genre"
tags: [research, battlegrounds, genre, matrix, controls, input]
date: 2026-10-25
---
# Matrix: controls and input layout across the genre

**Purpose.** Show which keys genre players already know, so SMASH doesn't fight their muscle memory by accident. Read this before changing any keybind or touch layout.

## Matrix (from Roblox game descriptions and wikis)
| Verb | TSB | JJS | HBG | UBG | Deepwoken | SMASH now |
|---|---|---|---|---|---|---|
| Light attack | Left click (4-hit) | M1 (4-hit) | Left click | M1 light punch | M1 (3 swings then flourish) | M1 (4-hit) |
| Heavy / alt attack | none | none | none | M2 heavy punch | R or M3 critical | none |
| Block | F (hold) | F (hold) | F | F | F (tap parries, hold blocks) | F |
| Parry | none (perfect block on timing) | via counter moves | none | perfect dodge (dash) | F tap | parry window 0.18 s on block timing |
| Dash | Q + direction | Q + direction | Q + direction | Space + direction | Q roll | Q (2 s), hero-specific |
| Escape while knocked | Q while ragdolled | Q (side dash) while stunned | Q while ragdolled | none listed | G vent (tempo) | none (no knockdown except G) |
| Abilities | 1-4 | 1-4 + R special | 1-4 | ultimate only | mantras on hotbar | X / C / V |
| Ultimate | G | G (awaken) | G | Q | none | G |
| Run | double-tap W | double-tap W or auto-run | not listed | not listed | not listed | Shift sprint |
| Uppercut | jump + M1 (hold jump) | hold jump during chain | not listed | none | Ctrl + M1 | none |
| Downslam | jump + M1 | M1 while falling | jump + left click | none | flourish on aerial | none |
| Emote | B wheel | top-bar menu | B | slots | none | none in combat |
| Feint | none | special (some kits) | none | M2 + M1 | M2 during windup | none |

Console (JJS wiki): skills on the shoulder buttons and triggers, the special on the d-pad, a lock-on button, and a cycle between normal, first-person and enlarged zoom. Mobile: draggable, resizable buttons with "Lock Layout" and "Reset Layout"; TSB and HBG added pinch-to-resize and an on-screen shift-lock toggle in later updates.

## Reading the matrix
- **F block, Q dash, G ultimate and a four-hit left click** are near-universal. They are the genre's QWERTY.
- **Abilities on 1-4** is the standard; SMASH's X/C/V is unusual. It isn't wrong (fingers stay on the home row), but genre players will press 1-4 first.
- **Uppercut and downslam are free, kit-independent variants** of the M1 tied to jumping. SMASH has nothing in those slots.
- **There is no separate parry key** in TSB/JJS/HBG. Perfect timing on block or a dedicated counter move does that job. Deepwoken is the parry-key exception and is a much slower game.

## Application to Smash Universe
- Keep F, Q and G exactly as they are.
- **Proposal:** accept 1/2/3 as alternative binds for X/C/V (both work, cards show the active key). Genre players can then play without relearning, and current players keep X/C/V. Rebinding settings matching the JJS pattern would cover the rest.
- Decide deliberately whether jump + M1 should do anything ([13](13%20M1%20finisher%20variants%20and%20vertical%20intent.md)). Right now a genre player's first downslam attempt does nothing, which reads as a bug.
- Mobile: copy draggable and resizable buttons with lock and reset ([38](38%20Mobile%20and%20console%20parity.md)).

## Failure checklist
- [ ] A keybind change moves block, dash or ultimate away from F, Q or G.
- [ ] Ability cards show a key the player didn't bind.
- [ ] Jump + M1 silently does nothing with no visual or audio feedback.
- [ ] Mobile layout cannot be resized or reset.

## Sources
- Roblox game descriptions (platform data, 2026-10-25): TSB https://www.roblox.com/games/10449761463 ; JJS https://www.roblox.com/games/9391468976 ; HBG https://www.roblox.com/games/13076380114 ; UBG https://www.roblox.com/games/13621938427
- JJS Quality-of-Life tabs (lock-on, layouts, zoom): https://jujutsu-shenanigans.fandom.com/wiki/Template:QoLTabs
- Deepwoken Combat page: https://deepwoken.fandom.com/wiki/Posture
- TSB KJ update notes (mobile resize, shift-lock button), Sportskeeda: https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- SMASH defaults: [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md)

## Evidence limits
Descriptions list the default binds only; actual rebinding support varies and was not checked in play.

## Next exercise
Run a five-minute hallway test: hand a genre player SMASH with no instructions, log every key pressed in the first minute, and count presses of 1-4, jump + M1 and B.

Related: [Track G index](INDEX.md) · [64 Slot mapping](64%20Mapping%20genre%20slots%20to%20X%20C%20V%20G%20and%20Q.md) · [38 Mobile and console](38%20Mobile%20and%20console%20parity.md)
