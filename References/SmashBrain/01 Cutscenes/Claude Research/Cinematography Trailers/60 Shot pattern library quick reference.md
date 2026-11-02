---
title: "Shot pattern library quick reference"
tags: [research, shot-pattern, library, cinematography, deliverable, claude-campaign, track-j]
date: 2026-10-25
---

# Shot pattern library quick reference

**Purpose:** one lookup table of named, reusable shot patterns for SMASH cutscenes, each with when to use it, starting numbers, the budget rule and the note holding the detail. Use it when writing a shot list (note 43). Pattern names go in the shot list's Move or Out columns.

## Openers and activation
| Pattern | Use when | Starting numbers | Budget / rule | Detail |
|---|---|---|---|---|
| **P01 Trigger freeze** | first 0.2–0.5 s of every ultimate | freeze 12–25 f, world-space flash in element colour | always; visible to all players | 22, 27 |
| **P02 Activation CU on an abstract field** | identity plus power source | MCU, low 10–15°, FOV 26–35, 0.8–2.6 s | once | 18, 22, 23, 24 |
| **P03 Power-source smash zoom** | ring, claws, Eye, fist | FOV 45→18 in 4–6 f, Expo or Quint Out | once | 17 |
| **P04 Hero shot from the feet** | mass, status | FS, very low, FOV 55–70 | 1–2 | 05 |
| **P05 Predator telephoto** | stalking, reading the prey | MS, FOV 12–20, light handheld | — | 02 |

## Connect and exchange
| Pattern | Use when | Starting numbers | Budget / rule | Detail |
|---|---|---|---|---|
| **P06 Fight-line connect** | prove the hit in the arena | FS side-on, both bodies, FOV 40–50 | mandatory | 22 |
| **P07 Cut on action** | every in-fight cut | cut at 25–60% of anticipation→contact, 2 f overlap | default | 07 |
| **P08 Receiver shot** | after each contact | MS on the victim, ≥ 6 f after contact | mandatory | 07 |
| **P09 Orbit across the axis** | change sides legally | 30–120° around the pair, eased | as needed | 03, 06 |
| **P10 Escalating closeness** | build within an exchange | WS orbit → OTS MS → CU → ECU | per movement | 25 |
| **P11 Over-the-shoulder strike** | aggressor's perspective | OTS, FOV 30–40 | — | 04 |
| **P12 Overhead geometry** | rings, circles, craters, patterns | WS overhead, FOV 40–50, managed up-vector | 1–3 | 05 |
| **P13 Mechanic in one wide** | explain a power's rule | WS held 1.5–2 s | per new mechanic | 24 |

## Accents
| Pattern | Use when | Starting numbers | Budget / rule | Detail |
|---|---|---|---|---|
| **P14 Hitstop jolt** | standard contact | 3–9 f freeze, roll kick 3–6°, FOV +6–10 | each contact | 19 |
| **P15 Graphic hold** | the finisher | 10–20 f, camera frozen | **one** per cutscene | 19 |
| **P16 Palette impact frame** | the biggest contacts | 2–4 f inverted or tinted, silhouettes | ≤ 3 flashes total | 15, 21 |
| **P17 Fist to lens** | point-blank strike | FOV 75–85, fist 0.8–1.0 studs away, centred, 4–12 f | once | 20 |
| **P18 FOV punch** | impact force | +8° (finisher +14°) in 2 f, Back return 10–14 f | with hitstop | 17, 52 |
| **P19 Trauma shake** | force, rumble | trauma add 0.12 / 0.3 / 0.6–0.8; rotation only; scale by FOV/70 | not during freezes | 16 |
| **P20 Roll kick / Dutch** | impact jolt or villain mood | kick 3–8°; static 8–15° | sparing | 12 |
| **P21 Apex float** | jump peak | speed 0.35× for 10–18 f | ≤ 2 slow motions | 09 |
| **P22 Pre-impact breath** | anticipation before a big hit | 0.5× for 6 f, snap to 1.0 at contact | never slow the contact itself | 09 |

## Transitions
| Pattern | Use when | Starting numbers | Budget / rule | Detail |
|---|---|---|---|---|
| **P23 Graphic match cut** | place, scale or time jump | anchor at the same screen point (±2% width), same size, continuing motion | 1–2 | 08 |
| **P24 Whip pan with hidden cut** | ballistic follow, location change | 60–120° in 3–6 f, blur pulse, 2–4° overshoot settle | ≤ 2 | 10 |
| **P25 Corridor transition** | between remote locations | tunnel or streak 0.3–0.6 s, repeatable motif | — | 23 |
| **P26 Stage dim** | grounded super's middle | Brightness −0.25 to −0.4, Saturation −0.5, 6–10 f in and out | middle section only | 18 |
| **P27 Dolly zoom** | realisation, time stop, looming | `FOV = 2·atan(k/d)`, 0.8–1.6 s, FOV 2–118 | once | 11 |
| **P28 Bullet-time drift** | frozen-time fiction | orbit 10–90° around frozen bodies | fiction-driven | 19 |
| **P29 Element return gate** | back to the arena | beam, portal or tinted flash 2–4 f | mandatory before handback | 21, 24, 30 |

## Closers
| Pattern | Use when | Starting numbers | Budget / rule | Detail |
|---|---|---|---|---|
| **P30 Aftermath pull-out** | consequence and release | MS→WS over 2–3 s, dim lifts | always | 30 |
| **P31 Settle pose** | character after the win | FS low 10°, 2–3 s | always | 30 |
| **P32 Shoulder-match handback** | return control | WS, FOV 70, shoulder yaw and pitch, hold 0.6–1.0 s, blend 0.25–0.4 s | mandatory | 30, 55 |

## Combination rules
- No more than **two** accent patterns on the same frame (for example hitstop plus FOV punch). Never stack shake, roll, punch and a flash together.
- Every cutscene uses P01, P06, P08, P29 and P32 (the gameplay-truth patterns).
- Budgets per 40 s: flashes ≤ 3, slow motion ≤ 2, graphic hold 1, dolly zoom 1, whip ≤ 2, fist-to-lens 1.

## Sources
Synthesis of this track's notes (each row links its source note). Measured references: notes 14, 23 to 25, 28.

## Evidence limits
The numbers are starting points to tune in animatics, not validated constants.

## Next exercise
Tag every shot of the three example shot lists (notes 61 to 63) with pattern IDs, and check that the combination rules hold.

Related: [Claude cinematography prompt pack](64%20Claude%20cinematography%20prompt%20pack.md) · [Shot list format](43%20Shot%20list%20format%20for%20SMASH%20cutscenes.md) · [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [INDEX](INDEX.md)
