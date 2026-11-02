---
title: Frame budgets across 30 and 60 fps and real fighting-game frame data
tags: [research, animation, r6, timing, frame-data, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Frame budgets across 30 and 60 fps and real fighting-game frame data

**Purpose:** anchor SMASH move timings to published fighting-game numbers and convert them cleanly between the Roblox editor's timebase and the 60 fps used in this folder's ledgers.

## Mechanism

Fighting games describe every attack in frames at 60 fps:

- **Startup:** frames before the hit can connect.
- **Active:** frames in which it can connect.
- **Recovery:** frames after it, before the attacker can act again.

Dustloop-style counting includes the first active frame in startup. Dreamcancel's guide excludes it. Always state which convention a number uses. Because the frame is a fixed unit, designers can reason about advantage: blockstun minus (remaining active + recovery). It is also why "make the punch 6 frames" is meaningless without the rate.

The Roblox Animation Editor page states that animations run at 30 fps and the timeline reads `seconds:frames` (0:15 is half a second). Community animators report choosing 60 fps or higher for finer key placement ([DevForum thread](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068)). One contributor later corrected their own claim that 30 fps makes good animation much harder. Pick a rate per project, record it, and convert by time, not by frame count.

## Published reference numbers (60 fps)

| Game / move | Startup | Active / total | Note |
|---|---|---|---|
| Street Fighter 6, Ryu standing light punch | 4 | 3 active | Secondary tables via search; the official page blocked fetching |
| KOF-style benchmark, fastest normals | 3 | — | Dreamcancel's guide |
| Tekken 8, Kazuya jab (1) | i10 | total 29, recovery 19 | Wavu wiki; +1 on block, +8 on hit |
| Tekken 8, Kazuya df+2 | i14 | total 46 | Launcher-class; −12 on block |
| Tekken 8, Kazuya EWGF | i11–12 (actual 14) | total 36 | — |
| Smash Ultimate, Mario jab 1 | 2 | total 19 | ultimateframedata |
| Smash Ultimate, Mario forward tilt | 5 | total 25 | — |
| Smash Ultimate, Mario forward smash (heavy) | 15 | total 47 | — |
| Smash Ultimate, Mario up smash | 9 | total 39 | — |
| Smash Ultimate, Mario forward air | 16 | total 59 | landing lag 17 |
| Smash Ultimate, Mario standing grab / forward throw | 6 / 13 | 34 / 27 | — |
| Smash Ultimate, Mario dash attack | 6 | total 37 | — |
| Smash Ultimate, spot dodge | — | 20/25 listed | intangible frames 3–17 |

The patterns, not the exact values, are what transfer:

- **Fast pokes:** 2–4 frames of startup in 2D and platform fighters, about 10 in Tekken.
- **Heavies:** 14–16 frames of startup.
- **Total length:** recovery usually exceeds startup by 2–4×. A move "looks fast" because startup is short, while its commitment lives in recovery.

## SMASH conversion table (current dated rules)

| SMASH value (owner rule) | Seconds | 60 fps frames | 30 fps frames |
|---|---|---|---|
| M1 cadence (training bot uses the normal chain) | 0.37 | 22 | 11 |
| M1 hitstun (2026-10-17) | 0.30 | 18 | 9 |
| Parry stun (2026-10-17) | 0.35 | 21 | 10.5 → key at 0:10 and 0:11 |
| X/C/V grab hold cap (2026-10-17) | 0.35 | 21 | 10.5 |
| Knockdown get-up window (Animations 323) | 0.25 | 15 | 7.5 |
| Post-combo pause (2026-10-25) | 1.10 | 66 | 33 |
| Owner "snappy strikes 4–8 frames" (Spider197, rate not recorded) | 0.067–0.133 at 60, 0.133–0.267 at 30 | — | Ask before assuming |
| Owner kick standard: anticipation 0.15–0.3 s, strike 3–6 f, contact hold 2 f, recovery 0.2–0.4 s | — | 9–18 / 3–6 / 2 / 12–24 | Treat the strike and hold as 60 fps unless the source says otherwise |

**Odd halves at 30 fps** (0.35 s = 10.5 frames) are why authoring at 60 fps is safer for SMASH. Every owner value above lands on a whole 60 fps frame.

## R6 translation

At 60 fps, an M1 of 22 frames leaves room for:

- 5–7 frames of startup, with the hit on frame 6–8;
- 2 frames of contact hold;
- 12–14 frames of recovery that double as the next hit's anticipation.

A rigid limb covering a 90° arc in 3 frames moves 30° per frame. The hand travels about 0.8 studs per frame at the 1.5-stud lever. That is the "snap" the owner asks for. Over 1 frame the same arc reads as a pop. Over 8 frames it reads as a wave. The [easing note](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) gives spacing per frame.

## Failure checklist

- [ ] Copied a frame count without its fps.
- [ ] Authored at 30 fps and rounded 10.5 frames inconsistently between moves.
- [ ] Made startup long to "add weight". Weight belongs in recovery and settle (see [anticipation](04%20Anticipation%20inside%20a%20responsive%20move.md)).
- [ ] Changed a server timing (hitstun, contact second) while polishing the visuals.

## Sources and what was read

- [Dreamcancel frame data guide](https://dreamcancel.com/?p=2109): read the definitions, the advantage formula and the KOF values.
- [Critpoints, frame data patterns](https://critpoints.net/2023/02/20/frame-data-patterns-that-game-designers-should-know/): read the link/chain/cancel relationships. It contains no numeric tables.
- [Ultimateframedata, Mario](https://ultimateframedata.com/mario): read the per-move startup/total values. The columns are unlabeled, so values were matched by position.
- [Wavu wiki, Kazuya](https://wavu.wiki/t/Kazuya_movelist): read the startup/block/hit/recovery values (first 100k characters).
- SF6 values came from search-result tables only. The official [frame page](https://www.streetfighter.com/6/en-us/character/ryu/frame) returned 403.
- [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor): read the 30 fps statement and the timeline notation.

## Evidence limits and next exercise

Patch versions change frame data. Use these numbers as shape guidance, not as SMASH balance targets. **Exercise:** list every SMASH hero's M1 contact second from `HeroCatalog084 m1.contacts` and convert each to 60 fps frames. Flag any whose contact lands before frame 5 (no visible anticipation possible) or after frame 12 (feels late at a 22-frame cadence).

Related: [Index](INDEX.md) · [Startup active recovery](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md) · [Retiming without moving meaning](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
