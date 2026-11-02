---
title: "Critique pattern: too fast or too slow"
tags: [research, animation, roblox, critique, timing, track-h, claude-campaign]
date: 2026-10-25
---

# Critique pattern: too fast or too slow

**Purpose:** resolve the most frequent and most contradictory Roblox critique. The same clip gets "too fast" from one reviewer and "perfect speed" from another.

## Evidence (own words, leads)

| Thread | Said | Context |
|---|---|---|
| 773260 | "I can't tell what just happened"; "no point in an animation you can't see" | Spinning sword flip |
| 1044234 | Reviewer slowed to 0.25× to understand the combo; the author refused: "fight animations are fast" | Triple combo |
| 1063269, 260359, 3630207 | "A little too fast" / "make the punch faster" / "needs more acceleration into the punch" | Mixed |
| 1032790 | "Make it a bit faster" vs. "the slowness fits a greatsword" | Sword swing |
| 1325333 | Five replies: idle too fast, looks stressed | Idle |
| 747224 | "Too slow for a roll"; fix: roll fast, anticipation into the roll slow | Roll |
| 1339167 | One moment goes slow (jumping back to the ground) while the rest is fast | Training routine |

## Mechanism (own words)

Viewers judge **readability**, not duration. A move reads when each phase gets time in proportion to its job: the anticipation tells you what's coming, the action happens fast, the hold shows the result, the recovery returns control. "Too fast" usually means the anticipation and hold are missing; "too slow" usually means the action itself is slow or a mid-move moment drags (1339167). The roll advice in 747224 states the fix exactly: fast action, slow anticipation.

## Exact contrast targets (60 fps)

| Move class | Anticipation | Action | Hold | Recovery |
|---|---|---|---|---|
| M1 jab | 6-10 f | 3-4 f | 2 f | 10-16 f |
| Heavy (X/C/V) | 12-24 f | 4-6 f | 3-4 f | 18-30 f |
| Kick (owner standard) | 9-18 f (0.15-0.3 s) | 3-6 f | 2 f | 12-24 f (0.2-0.4 s) |
| Roll/dodge | 4-6 f | 10-14 f | 0 | 6-10 f |
| Calm idle | — | period 180-240 f (3-4 s) | — | — |

Rule: anticipation ≥ 2 × action for strikes; no single segment drags longer than its neighbours unless it's a deliberate hang (e.g. the Haymaker apex the owner asked for).

## Application to Smash Universe

When the owner says "too slow" or "too fast", measure phases first; do not uniformly re-speed the clip (that keeps the same bad proportions). Owner feedback for the Haymaker asked for anticipation, apex hang and settle, i.e. contrast, not duration.

## Failure checklist

- [ ] Whole clip re-timed by a single speed factor.
- [ ] Phase table not measured.
- [ ] A mid-move segment slower than the anticipation by accident.
- [ ] Idle period chosen without intent.

## Sources and what was read

DevForum (leads): 773260, 1044234, 1063269, 260359, 3630207, 1032790, 1325333, 747224, 1339167 (https://devforum.roblox.com/t/ID). All replies read.

## Evidence limits

No timing was measured in the critiqued videos.

## Next exercise

Measure phase frame counts for three existing SMASH moves and compare them with the table.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [Spacing grids](05%20Keyframe%20spacing%20grids%20and%20pose%20clusters.md) · [A03 startup, active, recovery](../R6%20Combat%20Animation/03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)
