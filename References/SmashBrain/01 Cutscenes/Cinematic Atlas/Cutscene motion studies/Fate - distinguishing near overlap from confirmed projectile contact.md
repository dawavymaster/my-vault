---
title: "Fate - distinguishing near overlap from confirmed projectile contact"
tags: [research, cutscenes, motion-study]
date: 2026-10-16
evidence: dense-sampled-frames
implementation_tested: false
---

# Fate - distinguishing near overlap from confirmed projectile contact

Related: [Cutscene motion studies index](INDEX.md)

## Observed interval and original production study

At 22.167 seconds, the opponent is near the floor while the blue-rimmed orb is higher and to the left. At 22.250 the body remains low. At 22.333 the torso has risen, and the following samples show a crouched recovery that brings the head nearer the orb's screen position. At 22.500, the circular shape sits close to the upper body. At 22.583, a bright blue-green expansion overlaps the head and upper torso; by 22.667 the body leans back beneath a less compact circular effect. Those images establish an apparent encounter and response, but they do not reveal the exact collision frame, damage event or underlying hitbox.

This interval is a useful warning against using a single attractive impact image as an animation specification. A similar overlap can result from projectile travel, target recovery, camera movement or some combination. The background and view remain broadly comparable, making relative positions easier to inspect, but screen proximity alone does not certify three-dimensional contact. The target's changing height is a major part of the visible setup. Removing that recovery motion from an adaptation would change when the projectile appears to arrive.

For an original approved G study, maintain separate tracks for target presentation, projectile presentation and accepted gameplay outcome. Mark the desired visible encounter in the storyboard, then test whether the actor pose actually places the relevant silhouette there. A normal move must not acquire a forced recovery, launch or immobilization solely to recreate this arrangement. If the target remains freely moving, the effect must adapt to the actual result rather than forcing the reference pose.

The failure check is a contact audit with three overlays: projectile center, visible target envelope and authoritative result marker. Inspect the moment before apparent overlap, the first visible response and the following recovery. A successful prototype should explain a miss without playing a confirmed-hit reaction. It should also avoid placing the brightest ring behind the head when the intended contact is in front. Deliver both a successful encounter and a near-miss recording. The source provides evidence for staged alignment; the proposed audit supplies the missing proof that a game implementation preserves meaning under variable positions.

## Evidence and limits

Source: [Injustice 2 - Introducing Dr. Fate!](https://www.youtube.com/watch?v=Ix6TGSFEkSo); saved publisher channel: Injustice.

Twenty sampled positions were inspected for this interval. No continuous video playback or audio review occurred. The body distinguishes visible observations, uncertainty and proposed tests; none of those production tests was executed. Requested seek positions are not audited source-frame presentation timestamps.

Focus samples: [22.16667s](Evidence/fate/frame-001330-22.16667s.jpg), [22.25000s](Evidence/fate/frame-001335-22.25000s.jpg), [22.33333s](Evidence/fate/frame-001340-22.33333s.jpg), [22.41667s](Evidence/fate/frame-001345-22.41667s.jpg), [22.50000s](Evidence/fate/frame-001350-22.50000s.jpg), [22.58333s](Evidence/fate/frame-001355-22.58333s.jpg), [22.66667s](Evidence/fate/frame-001360-22.66667s.jpg).

Contact sheets: [Sheet 1](Evidence/fate/sheet-1.jpg) · [Sheet 2](Evidence/fate/sheet-2.jpg).

## Connected motion questions

- [Fate - separating a projectile from its launching pose](Fate%20-%20separating%20a%20projectile%20from%20its%20launching%20pose.md) — separates projectile travel from target motion.
- [Fate - overlapping a new hand accent with an outgoing orb aftermath](Fate%20-%20overlapping%20a%20new%20hand%20accent%20with%20an%20outgoing%20orb%20aftermath.md) — checks whether the next attack starts before the previous result can be read.
