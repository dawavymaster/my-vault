---
title: "Screen-order checks need a shot-intent review"
tags: [research, cinematography, animation, ai, evidence]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Screen-order checks need a shot-intent review

A screen-order check answers a small question: which actor projects farther left in a selected camera? The safe contact camera keeps the initiating cyan figure left of the orange figure. The corrected opposite-side camera reverses that order. The numeric sign changes as expected. That is a useful continuity diagnostic, but it is not a rule that every cut must preserve the sign or that every reversal is bad filmmaking.

The action has an established travel relationship. The initiating actor approaches from one side, makes contact and withdraws. A viewer who reads this relationship in the opening wide can use it to interpret the closer view. If a cut abruptly reverses it, the editor must decide whether the reversal communicates a deliberate change in viewpoint or accidentally suggests a different travel direction. The appropriate response depends on the shot's purpose, intervening movement and available landmarks.

This original comparison has an additional complication: moving the camera changes which pillars overlap the actors. The opposite-side view partly hides the cyan figure. The experiment therefore demonstrates a combined staging change, not a controlled audience study of screen order in isolation. It would be misleading to attribute every perceived loss of clarity to the reversed axis. A future isolation pass should relocate or remove the obstructing pillar in both versions, or choose two views with equivalent visibility, while retaining a separate environmental-obstruction study.

Before creating alternate views, write one sentence for each shot's job. The opening wide establishes both actors and available space. The closer contact shot should expose the action's meaningful point without losing its direction. The recovery wide should restore the relationship and make the end state readable. These statements are proposed review criteria for this small sequence, not universal shot lengths. They let the reviewer explain why a mathematically valid camera is still inappropriate for a given beat.

Compare the outgoing and incoming frames as a pair. Mark actor centers, contact witness, dominant limb direction and the piece of background that establishes geography. Then inspect body bounds and partial occlusion. If the important hand jumps from a readable silhouette to a hidden position, preserving left-right order has not saved the cut. Conversely, an intentional reversal may remain clear if the transition supplies a visible turn, a neutral view or another strong spatial explanation. Such alternatives require actual frame review rather than an automatic continuity exemption.

The current primitive scene does not include an intentional axis-crossing camera move or a neutral reset shot, so it cannot demonstrate those solutions. The safe and corrected-control images are evidence for this setup only. No audience study or motion-comfort test was performed. Keep that limitation next to the comparison so that future assistants cannot promote the lab into a general empirical law.

For AI-assisted direction, request two candidate cameras with stated shot intent and a predicted continuity consequence. Render them under verified timeline bindings, show the comparison, and ask the reviewer to identify the action before reading the caption. A wrong or uncertain identification is a reason to revise staging. It is more useful than a vague request for 'more cinematic' framing, because it connects the camera decision to what the player must understand.

## Evidence and related work

- [Current experiment package](Artifacts/package.json) · [saved scene](Artifacts/contact_camera_blocking.blend) · [three-second original preview](Artifacts/blocking-preview.mp4) · [independent review](Artifacts/session04-camera-review.json)
- [Screen direction continuity through an attack exchange](../../Development%20Studies/Cinematography/Screen%20direction%20continuity%20through%20an%20attack%20exchange.md)
- [Comparing world arcs with camera-space arcs](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Comparing%20world%20arcs%20with%20camera-space%20arcs.md)
- [Visible centers can hide partially occluded bodies](Visible%20centers%20can%20hide%20partially%20occluded%20bodies.md)
- [Camera and motion lab index](INDEX.md)
