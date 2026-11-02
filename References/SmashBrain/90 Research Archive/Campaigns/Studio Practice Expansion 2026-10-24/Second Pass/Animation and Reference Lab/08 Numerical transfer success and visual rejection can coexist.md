---
title: "08 Numerical transfer success and visual rejection can coexist"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 08 Numerical transfer success and visual rejection can coexist

Related: [Lab index](INDEX.md) | [02 Rigid six-part export and reimport evidence](02%20Rigid%20six-part%20export%20and%20reimport%20evidence.md) | [03 Bone axes are part of the reference contract](03%20Bone%20axes%20are%20part%20of%20the%20reference%20contract.md) | [16 Smaller Claude context with stronger evidence](16%20Smaller%20Claude%20context%20with%20stronger%20evidence.md)

## The current evidence

The rigid-six v2 fixture passed twelve numerical checks. Its fifteen rendered silhouette samples cover five poses from three saved cameras. Those images still show substantial limb overlap and weak posing in multiple views. The action is deliberately simple and lacks authored anticipation, impact design, and a convincing recovery. It is retained as a technical fixture, not promoted to a good-animation example.

This separation matters for AI evaluation. If the same agent writes the action, chooses a convenient metric, and declares success because that metric passes, it can miss the user's actual complaint. A stable foot and a valid export are necessary for certain moves, but neither proves that the move feels strong, characterful, readable, or entertaining.

## Independent acceptance lanes

Use a technical lane for hierarchy, channel preservation, timing, contact, unexpected discontinuities, file identity, and runtime execution. Use a visual lane for silhouette, line of action, spacing, anticipation, target relationship, impact readability, recovery, and character intent. Use a gameplay lane for reach, vulnerability, interruption, fairness, input response, and multi-actor readability. A pass in one lane cannot override an unresolved failure in another.

The distinction also protects good stylization. An intentionally sharp graphic pose may exceed a generic angular-speed threshold while reading beautifully. A slow smooth action can remain dull and weightless. Metrics should locate questions, not vote away artistic intent. A reviewer should be able to mark a sharp event as intentional while still requiring proof that it survives the actual game camera.

## Avoiding self-confirmation

State the acceptance criteria before rendering the candidate. Preserve at least one comparison with the same camera and timing. When a revision changes camera distance, speed, lighting, or effects, record that change because it can conceal a failed pose. Never count a new angle as proof that the old angle was fixed.

For reference accuracy, separate camera mismatch from model mismatch. For motion accuracy, separate time mapping from pose mismatch. For game feel, separate frame rate from authored timing. Each comparison needs controlled conditions appropriate to the question. The toolkit supports parts of that process, but it does not replace a viewer.

## Required language in a delivery

Claude should say what was tested, what passed, what was visually inspected, and what remains untested. A useful statement is that the local round-trip preserved sampled geometry while the pose design was rejected as a production example. An unhelpful statement is that the animation is now perfect because all tests passed.

This note is a direct result of inspecting the current lab. It is not a general warning inserted to avoid making work. The practical next step is a separate authored candidate with stronger poses and an actual runtime capture, while keeping the technical fixture stable for future regressions.
