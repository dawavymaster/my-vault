---
title: "Fate - separating a projectile from its launching pose"
tags: [research, cutscenes, motion-study]
date: 2026-10-16
evidence: dense-sampled-frames
implementation_tested: false
---

# Fate - separating a projectile from its launching pose

Related: [Cutscene motion studies index](INDEX.md)

## Observed interval and original production study

The orb has several distinguishable sampled states. At 21.750 seconds, a relatively faint blue circular form sits near the forward hand. At 21.833 it is more clearly enclosed, and at 21.917 a pale bright region obscures part of its interior. At 22.000, the blue rim surrounds a green central motif. Subsequent samples place the orb farther to screen right, with a blue extension between it and the casting area. By 22.250, the caster's arms are lowering while the orb remains separate in front of him. This is visible separation, not proof of a particular attachment or projectile implementation.

The changing relationship between the hands and the circle is more useful than the circle's decorative details. Early proximity establishes ownership. Later space between hand and orb establishes travel. The caster is therefore permitted to leave the extended pose without making the projectile appear unsupported. A rigidly attached effect would retain the same offset as the hand lowered, changing the apparent trajectory. Conversely, spawning a fully detached orb too early could remove the gesture that tells the viewer who produced it.

For a new construct projectile, define a visible handoff between a local formation phase and an independent presentation path. In Blender, first use a plain circle and a rough hand proxy. Review the gap in screen space as the arms extend and settle. Then add the interior symbol and trailing material only if the handoff remains clear. The planned implementation may use different representations in each phase, but the visible center and direction should agree at the boundary. No claim is made that the source uses this technique.

Create a comparison in which release occurs before, during or after the strongest extended pose, keeping every other variable fixed. Judge whether the projectile seems emitted, carried or accidentally detached. A second check should remove the trailing extension: if ownership becomes incomprehensible, the hand pose or early spacing may need strengthening. Do not infer collision from the orb's proximity to the fallen opponent in these frames. The specific acceptance evidence is a normal-speed side view, a three-quarter view and a timestamped handoff inspection showing no positional jump. Gameplay authority and any G-only target control remain separate from this visual experiment.

## Evidence and limits

Source: [Injustice 2 - Introducing Dr. Fate!](https://www.youtube.com/watch?v=Ix6TGSFEkSo); saved publisher channel: Injustice.

Twenty sampled positions were inspected for this interval. No continuous video playback or audio review occurred. The body distinguishes visible observations, uncertainty and proposed tests; none of those production tests was executed. Requested seek positions are not audited source-frame presentation timestamps.

Focus samples: [21.75000s](Evidence/fate/frame-001305-21.75000s.jpg), [21.83333s](Evidence/fate/frame-001310-21.83333s.jpg), [21.91667s](Evidence/fate/frame-001315-21.91667s.jpg), [22.00000s](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Frames/Ix6TGSFEkSo/0022.00.jpg), [22.08333s](Evidence/fate/frame-001325-22.08333s.jpg), [22.16667s](Evidence/fate/frame-001330-22.16667s.jpg), [22.25000s](Evidence/fate/frame-001335-22.25000s.jpg).

Contact sheets: [Sheet 1](Evidence/fate/sheet-1.jpg) · [Sheet 2](Evidence/fate/sheet-2.jpg).

## Connected motion questions

- [Fate - transferring attention from the vertical column to the hands](Fate%20-%20transferring%20attention%20from%20the%20vertical%20column%20to%20the%20hands.md) — establishes the preceding hand cue before release.
- [Fate - distinguishing near overlap from confirmed projectile contact](Fate%20-%20distinguishing%20near%20overlap%20from%20confirmed%20projectile%20contact.md) — prevents a nearby target pose from being mistaken for confirmed collision.
