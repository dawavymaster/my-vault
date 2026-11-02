---
title: "Thinking before moving: the readable decision beat"
tags: [research, animation, acting, timing, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Thinking before moving: the readable decision beat

**Purpose:** stop the "everything happens at once" failure the owner reported on 2026-10-16 ("some stuff happen too fast and are hard to grasp"). The fix is not slowing everything down. The fix is to show the *decision* that comes before each new action.

## Mechanism (own words)

Hooks's book (per AWN's announcement of it) is built on the links between **thinking and physical action** and between **thinking and emotion**. Acting teachers commonly quote the neurologist Donald Calne: reason tends to end in conclusions, and emotion tends to end in action. For animators this means:

- A character *notices* (attention shifts), *evaluates* (a brief hold or a micro-adjustment), *decides* (the anticipation starts), then *acts*.
- The audience reads intelligence from the gap between noticing and acting. If the gap is missing, the character looks like a puppet on a timeline. If it is too long, the character looks slow-witted or the scene drags.
- Emotion sets the *size* and *speed* of the resulting action. Thinking sets its *timing*.

The eyes lead in film. A faceless R6 head cannot dart its eyes, so **the head leads** instead, and then the torso, then the root (the "look, turn, step" order).

## R6 translation: the attention cascade

Times below are at 30 fps (Roblox Animation Editor timeline). Convert explicitly if Eclipse runs at 60.

| Phase | Joint | Amount | Timing |
|---|---|---|---|
| Notice | Neck yaw/pitch toward stimulus | 15–45° | Starts 0–2 frames after the stimulus; move in 3–5 frames, ease out |
| Evaluate | Hold the head; torso unchanged | Tiny drift ≤1.5° (see [moving holds](10%20Moving%20holds%20without%20twitch.md)) | 6–15 frames (0.2–0.5 s). Shorter for a fast/confident hero, longer for a heavy/cautious one |
| Decide | Torso (RootJoint yaw) follows the head | 50–80% of the head angle | Starts 2–4 frames after the head settles |
| Commit | Root steps or turns; arms load the anticipation | — | Starts as the torso passes the halfway point |

The **evaluate** hold is the frame range Claude most often deletes. Keep it, even in a fast fight. A 4–6-frame decision beat between two attacks reads as a choice. Zero frames reads as a combo string.

A *surprise* reverses the order: the root or torso reacts first (a startle: root drops 0.1–0.2 studs, arms lift 10–20° in 2–3 frames), *then* the head finds the cause. That inversion is what makes surprise read as surprise.

## Failure checklist

- [ ] Every new action is preceded by a visible attention change (the head moves first), unless it is deliberately a startle.
- [ ] The evaluate hold exists and is not frozen solid (drift, not a dead hold).
- [ ] The head, torso and root do not start rotating on the same frame. Identical start frames read as robotic "turret" motion.
- [ ] No two big decisions are stacked within 0.3 s, unless the stacking itself is the point (panic, frenzy).
- [ ] At normal speed, can a viewer say what the character noticed? If not, stage the stimulus (see [shot pacing](29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md)).

## Sources and what was read

- AWN, announcement of *Acting for Animators*: https://www.awn.com/news/acting-animators-book-arrives-stores. The search snippet was read: the book explores thinking-to-action and thinking-to-emotion links.
- Search result attributing the emotion/action vs. reason/conclusion line to Donald Calne (AZ Quotes): https://www.azquotes.com/author/24366-Donald_Calne. Used only as an attribution lead.
- British Library catalogue record of the 5th edition's chapters: https://eld.bl.uk/catalog/020985586. The chapter list (action, objective, emotion, empathy, psychological gesture, character rhythm) was seen through the search summary.

## Evidence limits

The timing table is original guidance derived from these principles plus standard animation practice. It has not been measured from reference footage. Calibrate the evaluate-hold length per hero against actual relevant footage from the vault before authoring.

## Next exercise

In a test rig, block a 3-second "hears a noise behind, turns, raises guard" shot twice: once with the head, torso and root starting together, and once with the cascade above. Export both, watch them at normal speed, and write which one reads as a decision.

Related: [Track B index](INDEX.md) · [Objective and obstacle](01%20Acting%20means%20pursuing%20an%20objective%20against%20an%20obstacle.md) · [Moving holds](10%20Moving%20holds%20without%20twitch.md) · [Translate a difficult glance into R6](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/59%20Translate%20a%20difficult%20glance%20into%20a%20readable%20R6%20attention%20change.md)
