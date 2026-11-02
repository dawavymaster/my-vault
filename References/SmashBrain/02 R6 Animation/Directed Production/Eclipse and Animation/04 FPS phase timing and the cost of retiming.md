---
title: "FPS phase timing and the cost of retiming"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# FPS phase timing and the cost of retiming

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Seconds are the common language

Write every important beat in seconds and include the authoring FPS. “Hold for two frames” means 0.0833 seconds at 24 FPS, 0.0667 at 30 and 0.0333 at 60. That difference is substantial for a contact accent. A viewport running at 60 rendered frames per second does not automatically turn a 24-FPS authored hold into a different duration. Separate scene FPS, key spacing, playback speed and actual frame delivery.

The reviewed Eclipse companion converts using effective Blender FPS, fps divided by fps_base, and the Eclipse file FPS. Its sampling job gathers authored positions, samples evaluated motion and refines intervals. This describes the pinned implementation, not a promise that every source tangent is transferred exactly. [Engine source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py).

## A proposed 30-FPS action ledger

For an isolated practice kick, start with six frames of preparation, four frames of committed travel, two frames of contact emphasis and nine frames of recovery. That is a 0.70-second action, with 0.20 seconds of preparation and 0.30 seconds of recovery. These are a starting exercise within the owner's timing range, not universal combat values or permission to change gameplay. Keep any preceding character acting outside this action interval. A forty-second cinematic does not need a forty-second attack. Use boundaries 0→6→10→12→21 with phase intervals end-exclusive; shared endpoint keys do not add extra duration.

At each phase record the support foot, root travel, torso orientation, attacking limb, target contact, camera obligation, VFX onset and sound intention. If a phase has no visible change or narrative function, decide whether it is a deliberate hold. If the audience cannot understand the target before contact, add or redesign the setup rather than stretching every key equally.

## Retime dependencies together

Suppose contact moves from 2.40 to 2.70 seconds. The contact-linked impact, light flash, target reaction and sound onset should be reviewed at the new contact time. A background flame independent of the punch need not move. A dust trail tied to distance traveled may need its emission behavior reconsidered instead of simply offsetting a timestamp. Keep an event dependency column so a timing revision does not scatter stale cues through the sequence.

Scaling all time by the same factor changes force perception. An anticipation can grow while the strike remains short. A recovery can lengthen to communicate exhaustion. A character may hesitate before committing without making the actual punch soft. Prefer retiming phases with a reason over applying a single ease to the entire clip.

Keep attack timing separate from camera timing. The camera can arrive early, wait through a decision, or lag slightly to reveal a consequence. It should not mechanically accelerate whenever the fist accelerates. If both shake and the strike peak occupy the same tiny interval, assess whether the contact is still visible.

## Boundary and export checks

Compare first and last keys, event times and duration after transfer. Watch for a one-frame offset when one application treats frame zero as the beginning and another starts its visible range at frame one. State the chosen convention in the test receipt rather than adding a compensating key by habit. Also inspect repeat boundaries: the end pose may match the start pose while velocity still jumps.

Use a time ledger for edits: old beat time, new beat time, affected actor tracks, affected effects, affected camera tracks and evidence of recheck. If a cue is baked into an exported module, regenerating the animation alone may not update that cue. The [Forge timing study](../../../03%20VFX/Directed%20Production/Modeling%20and%20Cinematic%20VFX/07%20Forge%20cue%20lifecycles%20and%20retiming%20boundaries.md) addresses the lifecycle side. No retimed game content was produced by this note.
