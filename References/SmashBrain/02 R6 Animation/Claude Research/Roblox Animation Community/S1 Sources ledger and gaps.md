---
title: "Sources ledger and gaps"
tags: [research, animation, roblox, sources, evidence, track-h, claude-campaign]
date: 2026-10-25
---

# Sources ledger and gaps

**Purpose:** record what Track H actually read, how, and what it could not reach, so later work knows which claims rest on official text, which on community leads, and which on nothing tested.

## Method

- Web searches used: 6 of the ~15 budget (one DevForum, three YouTube-restricted, one Moon docs, one Reddit attempt that the search tool refused).
- Everything else came from **direct URLs and link-following**: DevForum category and tag listings (browsing, not search endpoints), topic JSON for each thread, the Roblox creator-docs source files on GitHub (raw files), YouTube watch pages (title, description and chapters only), Roblox store listings via the economy API, and one GitHub README.
- No video was watched. No Studio, Blender or plugin was opened. Nothing was installed, bought or signed up for.

## Official / primary sources read

| Source | URL |
|---|---|
| Animation Editor | https://create.roblox.com/docs/animation/editor |
| Use animations | https://create.roblox.com/docs/animation/using |
| Curve Editor | https://create.roblox.com/docs/animation/curve-editor |
| Animation events | https://create.roblox.com/docs/animation/events |
| Inverse kinematics | https://create.roblox.com/docs/animation/inverse-kinematics |
| Characters overview (AvatarJointUpgrade) | https://create.roblox.com/docs/characters |
| Enums: PoseEasingStyle, PoseEasingDirection, EasingStyle, AnimationPriority, KeyInterpolationMode, CameraType | https://create.roblox.com/docs/reference/engine/enums/ (each name) |
| Classes: AnimationTrack, Animator, Keyframe, KeyframeMarker, KeyframeSequence, Pose, Camera, Humanoid, CurveAnimation, AnimationClip, IKControl | https://create.roblox.com/docs/reference/engine/classes/ (each name) |
| Roblox staff: Animation Engine runtime changes (2021) | https://devforum.roblox.com/t/1320674 |
| Roblox staff: new runtime rollout, property removal (2022) | https://devforum.roblox.com/t/2018704 |
| Roblox staff: deprecating Humanoid:LoadAnimation (2020) | https://devforum.roblox.com/t/857129 |
| Roblox: Animation Graph state machines beta (2026-10-08) | https://devforum.roblox.com/t/4921939 |
| Roblox: US 18+ DevEx rate (2026) | https://devforum.roblox.com/t/4607091 |
| Roblox: AJU Phase 2 (2026-05-27) | https://devforum.roblox.com/t/4656414 |
| Eclipse official tutorial (description, chapters) | https://www.youtube.com/watch?v=kBKwmw2hcSk |
| Moon Animator 2 official basics (description, chapters) | https://www.youtube.com/watch?v=q8tGNMo_jHg |
| Store listings: Eclipse (86116556258301), Moon 2 (4725618216), two plugins | Roblox economy API |

## Community leads read (DevForum, first post plus replies)

- **Tutorials (about 47):** 225752, 115242, 1293802, 476330, 580884, 887018, 2800541, 53495, 1181691, 1629318, 2847027, 50470, 1625809, 564782, 4014790, 1331996, 2184881, 2580301, 3099339, 1990745, 2043839, 1555936, 2395900, 2226262, 2183255, 2693793, 1528099, 3840053, 4042154, 34729, 3917078, 3001411, 3178584, 4934601, 3843087, 1684667, 3012149, 3366018, 2543851, 3607406, 2521323, 1001900, 2662256, 4918289, 2066384, 1880010, 3630207.
- **Creations-feedback critiques (38):** 1046242, 507636, 880352, 1835722, 1044234, 1779706, 1370001, 1989692, 1057538, 747224, 2781799, 1046647, 708728, 260359, 1198114, 1032790, 1325333, 2460670, 1523778, 2792567, 1339167, 888046, 1322282, 1079491, 2148838, 1485842, 1594734, 515380, 1406766, 1053791, 1136718, 1931850, 1344382, 2541312, 2815403, 1087970, 1063269, 773260.
- **Help threads (37):** 467401, 1910609, 2067202, 2080035, 2014785, 739424, 2499323, 3091970, 3193170, 1748447, 2810812, 1283901, 1866052, 2273713, 2184134, 1796563, 1122745, 1147558, 2948591, 2648599, 1346686, 2185497, 763800, 2036627, 3277097, 1863307, 2653489, 1580231, 1792276, 295828, 1502126, 436052, 1782830, 3067389, 2079706, 2930941, 2692568.
- **2025-2026 resources (16):** 4608370, 4324334, 4448160, 4410810, 4690100, 4657616, 4684412, 4143911, 4549781, 4607425, 4523771, 4615117, 4079574, 4943274, 4369035, 4541141.

All at https://devforum.roblox.com/t/ID.

## YouTube pages (descriptions/chapters only, about 50)

Including: dyNbP_kV4qs, WZyvOpIiaYE, 0vjAiAR-YFk, -Bxc4gJluC0, ptqLrHx4MMM, Ltd-lpGAB78, bF6ZrG2XReI, Q0JeNJn7WOo, X0t-XwtU9UY, jgnj9Ul52jo, NJWmvn0dspo, 2y6aVz0Acx0, HEoUhlesN9E, QAU_8GEgSwI, LNidsMesxSE, R0rAx7SSZkg, XszytuULp38, faUSlGZ7iko, rksbvwG7x9o, doxI8cHYL4o (https://www.youtube.com/watch?v=ID). Eight IDs returned no data (private or removed).

## Gaps

| Gap | Why | Consequence |
|---|---|---|
| Reddit (r/Robloxanimation, r/robloxgamedev) | Reddit blocks the fetcher and the search tool refuses the domain | No Reddit technique harvested; wave-1 gap remains |
| Video content | Only descriptions read; no video watched | All "tutorial teaches X" claims are from titles and chapters |
| Eclipse official Google doc and Discord | Sign-in required | Eclipse map is from chapters and store text only |
| GitHub API | Rate-limited (shared IP) | eclipse-blender repo tree not listed; README only |
| Moon official documentation | None found | Moon map built from community guides |
| Studio/plugin testing | Out of scope (files only) | Every value is a proposal; each note names its runtime exercise |
| Battlegrounds-game footage | Not in this track's scope | See Track G |

## Evidence limits

Community threads skew towards beginners and praise. Official text was read as fetched on 2026-10-25 and can change.

## Next exercise

When Reddit or video review becomes possible with the owner's permission, start with the five highest-viewed tutorials in the YouTube list and add timestamped observations to the matching notes.

Related: [Track H index](INDEX.md) · [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [B40 sources ledger](../Acting%20Locomotion%20Cinematic%20Motion/40%20Sources%20and%20evidence%20ledger.md)
