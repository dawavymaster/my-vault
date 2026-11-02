---
title: "Empathy in a 40-second fight cutscene"
tags: [research, animation, acting, cutscene, story, claude-campaign, track-b]
date: 2026-10-25
---

# Empathy in a 40-second fight cutscene

**Purpose:** a SMASH ultimate cutscene is a power fantasy, but it still lands harder if the player *feels with* the hero for a moment. This note gives the smallest viable dose of empathy for a 40-second sequence.

## Mechanism (own words)

Hooks separates **empathy** (the audience feels *with* a character because they recognise the character's experience) from **sympathy** (the audience feels *sorry for* them). His teaching argues that empathy comes from seeing a character *strive*: the effort, the cost and the choice. Perfection does not produce it. A hero who wins with zero effort produces admiration at best.

For a combat cutscene this means:

- Show **one moment of cost or effort**: a strain, a stagger recovered from, or a breath before the finisher.
- Show **one moment of choice**: the hero *decides* to do the big move (see [decision beat](02%20Thinking%20before%20moving%20the%20readable%20decision%20beat.md)). It should not just happen at second 30.
- Let the opponent be a real threat for at least one beat, so the win is earned.

## R6 translation

| Empathy device | R6 implementation | Budget in a 40 s cutscene |
|---|---|---|
| Effort | The anticipation holds longer than usual (0.4–0.6 s) with a slight tremor *only on the root*: ±0.02 studs at about 8 Hz for ≤0.5 s. Torso pitched into the load. | 1 instance, before the finisher |
| Cost | A recovery after taking a hit: root drop of 0.3–0.5 studs, a hand to the knee (arm pitched down and forward about 50–70°), then rising over 0.6–0.9 s | 0–1 instance |
| Choice | Head looks at the opponent, then down or away (0.3 s), then back, then commits. The "look-away-look-back" reads as resolve. | 1 instance |
| Breath | A torso pitch oscillation of 2–3° over a 1.2–1.6 s period, visible in a held medium shot | During a decision hold |

The **tremor** is a deliberate exception to the no-twitch rule. It must be tiny, confined to one channel (the root), time-limited, and motivated by load. If any reviewer would call it a glitch, remove it. Rotational jitter on the arms reads as rig error, not effort.

**Owner precedence:** the owner wants snappy fights, "little slow-motion, no dead holds" (Spider197, 2026-10-11). The empathy dose must stay small: at most about 2–3 seconds of the 40, spent on the decision before the finisher.

## Failure checklist

- [ ] Is there exactly one clear effort or choice moment, not zero and not five?
- [ ] Does the opponent threaten the hero at least once (a hit lands, or a block strains)?
- [ ] Is the effort moment shot close enough to read (medium or closer)?
- [ ] Is any tremor confined to the root, under 0.5 s, and readable as load rather than a glitch?
- [ ] Did the empathy beat create a dead hold? If the camera and the body both stop for more than 0.8 s, add a camera push or breath.

## Sources and what was read

- Hooks masterclass listing ("how empathy works and how to evoke it"): https://pure.southwales.ac.uk/en/activities/masterclass-ed-hooks-acting-for-animators-part-i-and-part-ii/
- British Library chapter list (empathy, sympathy as separate chapters): https://eld.bl.uk/catalog/020985586
- AWN FMX 2015 interview listing (good and bad acting in animation): https://www.awn.com/animationworld/watch-ed-hooks-talks-good-and-bad-acting-animation-fmx-2015. Only the listing was seen; the video was not watched.

## Evidence limits

The empathy/sympathy distinction is reported from the chapter structure and general knowledge of Hooks's teaching. His exact wording was not read. Tremor and breath numbers are proposals that need visual testing on an actual exported take.

## Next exercise

Mark the empathy beat in the four [beat sheets](INDEX.md) of this track. Remove it from one test take and compare the two versions with a fresh viewer, or with a written reviewer prompt from the [prompt pack](38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md).

Related: [Track B index](INDEX.md) · [Receiving a heavy blow](36%20Beat%20sheet%20receiving%20a%20heavy%20blow.md) · [Duration that earns its place](../../../01%20Cutscenes/Directed%20Production/Direction%20and%20Trailers/01%20Duration%20that%20earns%20its%20place.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
