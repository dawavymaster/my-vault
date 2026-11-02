---
title: 52 Non-mesh pulses - clear the body before the next accent
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames-and-primary-documents
implementation_tested: false
---

# 52 Non-mesh pulses - clear the body before the next accent

## Observed envelopes, unknown implementation

The [VexMex animation clip 6](https://cell4.art/VAE/media/videos/07-vexmex-animation-clip-6.mp4) shows a block figure in a stone environment with short blue-white visual accents. Twelve overview samples and sixteen closer samples cover the very short preview. Early closer images show a translucent blue volume around the body, followed by small fragments and a clearer silhouette. Later images show a bright star-like accent, another brief clearing, a ring-like form and a larger rounded billow. [Sample receipts](../Records/samples021.json) and [closer receipts](../Records/focus021.json) preserve the selected times.

These images reveal changes in shape, brightness and body coverage. They do not identify the source's ParticleEmitter, Beam, Trail, mesh or compositing implementation. The clip is retained as an effect-envelope study, not counted as a finished cinematic in the strict library. Apparent pauses or rapid changes must be checked in continuous playback before judging rhythm.

Janxt's [Deepwoken oath cutscene concept](https://www.youtube.com/watch?v=BteOPfd_pgo) supplies a complementary example. Selected images show gold-white shapes around a character and, in another region, purple objects and glow. The separate selections avoid the title and unrelated transitions. A creator's fan concept is not proof of the original game's mechanics, official oath presentation or SMASH implementation permission.

## Design the clear interval

An effect needs a planned absence as well as a planned peak. Write down when the body must become readable again. If the next action depends on a hand direction, recovery pose or target location, the preceding cloud should stop obscuring that information in time. The clear interval can be short, but it should be intentional and verified at playback speed.

Divide an original Forge effect into origin, directional accent, volume and residue. The origin tells the viewer where the event starts. The directional accent indicates travel or force. The volume supplies scale and atmosphere. The residue connects the event to its aftermath. Assign each layer a reason, start, peak, decay and cleanup condition. Do not allow every layer to peak simultaneously by default; that often produces an undifferentiated bright ball.

For the current non-mesh energy direction, investigate ParticleEmitter sprites or flipbooks for volume, Beams for directed connections and Trails for movement-linked accents. These are proposed choices, not recovered source settings. Keep physical props separate from energy construction; current rules allow geometry where appropriate for physical objects and approved exceptions. Avoid turning a non-mesh requirement into a ban on all environmental or character geometry.

## Coordinate motion and visibility

Use rigid R6 pose compression and expansion to support the pulse. The character should make a readable decision before the effect reaches maximum coverage. The next body pose should explain the outcome when the effect clears. Deliberate exaggeration can come from a stronger silhouette and a sharper timing contrast; more emitters are not the only way to increase force.

Inspect the effect against light and dark backgrounds, at near and far camera distances, and with another actor crossing behind it. A beautiful isolated preview can fail when several abilities overlap. Use a measurement pass in the actual intended runtime to evaluate frame time, visible particle load, cleanup and cancellation. No emitter budget or performance improvement is established by the downloaded footage.

## Claude assignment and failure gates

Deliver an effects-off action, the four-layer envelope table and a final pass showing the clear interval. Include a low-quality-settings capture and a simultaneous-effects stress case when implementation is authorized. Reject an effect whose owner disappears for the whole move, residue that survives cancellation unintentionally, or a second hit whose direction cannot be read through the first cloud. Preserve approved combat timing. Connect the work to [camera visibility](51%20Camera%20framing%20-%20in-frame%20does%20not%20mean%20visible.md) and [large-power staging](41%20Gravity%20and%20Magnet%20-%20show%20what%20a%20large%20power%20controls.md). This study supplies design questions and reference evidence, not a tested Forge preset.
