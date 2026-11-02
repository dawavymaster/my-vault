---
title: Head and gaze during strikes and spins
tags: [research, animation, r6, head, gaze, intent]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Head and gaze during strikes and spins

**Purpose:** use R6's single Neck joint to show intent and stability: where the fighter is looking, before and during the attack.

## Mechanism

Fighters look at the target, not at their own fist. A DevForum reviewer told a first-time R6 animator exactly this. Another reviewer flagged that the head "snaps a little quickly". The head is also the audience's anchor. When it stays stable while the body whips, the action reads as controlled. When it swings with every limb, it reads as flailing.

Dancers and martial artists **spot** during spins: the head stays on a point while the body turns, then whips around faster than the body and re-acquires the point. This keeps orientation readable and is a strong visual cue in spinning kicks.

## R6 translation

The Neck pivots at the torso's top centre. Head yaw and pitch are relative to the torso, so **to keep the head fixed in world space while the torso yaws ψ, counter-yaw the neck by −ψ**, up to about ±70° (beyond that the 2×1×1 head visibly twists off the shoulders).

| Moment | Head behaviour | Numbers |
|---|---|---|
| Guard | On target; chin slightly down | pitch +5 to +10 (down) |
| Anticipation | **Leads**: turns to the target 2–6 frames before the body (intent) | Lead by 2–6 f |
| Torso unwind | Counter-rotates to stay world-fixed on the target | neck yaw = −(torso yaw change), clamp ±70 |
| Contact | Locked on the target; tiny 1–2° nod in the strike direction at contact + 1 f | — |
| Follow-through | Settles last, at the smallest amplitude | ≤2° overshoot |
| Spin (360°) | Spot: hold world direction until neck yaw reaches its limit (about 60–70°), then whip around in 3–4 frames to the next spot | Whip at 40–60°/frame, faster than the body |
| Being hit | **Snaps first**, in the hit direction: the first flinch frame | 20–40° in 1–2 frames |
| Heavy strike charge | Slight chin tuck and pitch down, eyes up at the target (menace) | pitch +10 to +15 |

**Easing on the head:** use Cubic/Sine InOut except for the spot whip and hit snap (Linear/Quad In for 2–3 frames). Never Elastic on the head; the 2-stud-wide block exaggerates every reversal.

## Failure checklist

- [ ] The head tracks the fist through the arc.
- [ ] Head locked to the torso during big torso turns (the whole upper body turns as one block).
- [ ] Neck yaw beyond ±70° (the head looks unscrewed).
- [ ] The head snaps faster than the strike itself outside hit reactions (the community "head snaps quickly" note).
- [ ] No spotting in a 360° spin, so orientation is lost.
- [ ] The head oscillates during holds.

## Sources and what was read

- [DevForum, first punch critique](https://devforum.roblox.com/t/starting-my-animating-journey-1/998241): community leads that people look forward and not at the fist, and that the head snapped too quickly.
- Spotting is a standard dance and martial-arts technique, stated here from general knowledge; no external page was opened for it in this pass.
- Neck pivot from the standard R6 joint frame ([note 01](01%20R6%20joint%20map%20and%20rotation%20axes.md)).

## Evidence limits and next exercise

The ±70° limit is a visual judgement proposal. **Exercise:** author a 360° spin kick with (a) the head locked to the torso and (b) spotting with a 3-frame whip. Review both at normal speed from the gameplay camera and note which keeps the attack direction readable.

Related: [Index](INDEX.md) · [Spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md) · [Spinning kick ledger](L3%20Pose%20ledger%20-%20spinning%20kick.md) · [Hit reactions](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md) · [Translate a difficult glance into a readable R6 attention change](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/59%20Translate%20a%20difficult%20glance%20into%20a%20readable%20R6%20attention%20change.md)
