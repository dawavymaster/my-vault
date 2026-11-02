---
title: "Beats structure for a 40-second hero cutscene"
tags: [research, cutscene, story, beats, pacing, claude-campaign, track-b]
date: 2026-10-25
---

# Beats structure for a 40-second hero cutscene

**Purpose:** a reusable skeleton for SMASH's roughly 40-second ultimate cutscenes, built from acting beats rather than from a list of cool moves. It sits between the owner's cinematic master prompt and the shot list.

## Mechanism (own words)

A **beat** is the smallest unit of acting change. One character pursues one tactic until it succeeds or fails. Hooks's scene structure (action → obstacle → objective) gives each beat its engine. A beat ends when the tactic changes, and the *turn* is the beat where the scene's direction flips.

For short-form action, a common outline is **hook → escalation → turn → climax → button**. The button is a short final beat that lands the tone (a pose, a line, a look).

## Recommended 40 s skeleton (proposal)

| Time | Beat | Acting job | Typical shot count | Owner constraints that apply |
|---|---|---|---|---|
| 0.0–3.0 | **Hook / intro** | The hero declares identity: the signature gesture at full size | 1–2 | Letterbox; subtitles plain white |
| 3.0–10.0 | **Engage** | First tactic against the opponent. The opponent is a real obstacle (blocks, counters) | 3–5 | Snappy strikes, 3–6 frames at 30 fps; no dead holds |
| 10.0–20.0 | **Escalate** | Combo flurry with real hit reactions, building toward the turn | 5–8 | Flurries with hit reactions; little slow motion |
| 20.0–24.0 | **Turn** | The obstacle peaks: the opponent gains a moment, or the hero takes a cost and *decides* | 1–3 | The empathy dose (≤2–3 s) goes here |
| 24.0–34.0 | **Climax** | The ultimate move: anticipation, release, impact, consequence | 3–6 | Do not slow the final punch (Flash v254 note); readable phases |
| 34.0–40.0 | **Button** | Settle and victory pose, or a look back. The camera hands back cleanly | 1–2 | Clear end state |

The beat lengths can flex ±30%. The *order* and the presence of a turn are what matter. Total shot count is usually 14–26, an average shot length of about 1.5–3 s, faster in escalation and slower in the hook, turn and button (see [shot pacing](29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md)).

## Writing the beat sheet (template)

```
Beat N (start–end s): VERB toward TARGET | OBSTACLE: visible fact | CHANGE: what ends the beat
  Body: root / torso / head / arms summary at the key pose
  Camera: scale, angle, move
  Contacts: feet and hands planted on what
  Sound/VFX accent: one item only
```

## Failure checklist

- [ ] Is there a turn? A cutscene without one reads as a montage.
- [ ] Does the opponent act as an obstacle in at least two beats?
- [ ] Does every beat have one verb? Are two adjacent beats using the same verb (merge them)?
- [ ] Does the climax have anticipation, release, impact and aftermath as distinct phases?
- [ ] Does the button resolve the camera and character state (handback)?
- [ ] Duration padding: does any beat exist only to reach 40 s? Cut it and re-plan; do not pad.

## Sources and what was read

- Hooks scene structure (action-conflict/obstacle-objective) per Routledge and masterclass listings: https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781032266473 and https://pure.southwales.ac.uk/en/activities/masterclass-ed-hooks-acting-for-animators-part-i-and-part-ii/
- Owner cutscene preferences (Spider197, Flash v254, 40 s queue, letterbox, subtitles): [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). Read.
- Bordwell on modern shot lengths: https://davidbordwell.net/blog/2007/05/27/intensified-continuity-revisited/. Fetched.

## Evidence limits

The skeleton is an original proposal. The owner's cinematic master prompt is "flexible guidance, not a formula" (2026-10-11), and the same applies here. The timings have not been validated against owner-approved cutscenes. Compare with the vault's approved references before adopting them.

## Next exercise

Retro-fit this skeleton to two existing cutscenes. Mark where each beat starts. Identify any missing turn or obstacle, and compare with owner feedback on those cutscenes to see whether the missing beats match the complaints.

Related: [Track B index](INDEX.md) · [Objective and obstacle](01%20Acting%20means%20pursuing%20an%20objective%20against%20an%20obstacle.md) · [Empathy dose](05%20Empathy%20in%20a%2040-second%20fight%20cutscene.md) · [Information release inside an unhurried cutscene](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/01%20Information%20release%20inside%20an%20unhurried%20cutscene.md) · [Cinematic master prompt](../../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md)
