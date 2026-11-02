---
title: "Gate a cinematic handoff by evidence and control ownership"
tags: [research, cinematography, animation, ai, production]
date: 2026-10-16
evidence: original-experiment-and-production-guidance
implementation_tested: offline-only
---

# Gate a cinematic handoff by evidence and control ownership

A cinematic handoff needs more than a beautiful last frame. It needs an explicit account of who owns the camera, who owns the actor's motion, what state the opponent is in, and how those responsibilities return to normal play. The original reach exercise deliberately avoids runtime ownership. It produces offline Blender artifacts and performance notes, so there is no hidden claim that a cinematic controller, replicated animation or cancellation path was built.

For future implementation, define the entry contract before choosing a dramatic shot. State the approved trigger, the participating characters, the starting positions the scene can accept, and the conditions that should prevent it from starting. Decide whether the scene is presentation only or includes an authorized gameplay state. A visual grab must not silently become a new movement restriction. In this project, stun, knockdown and other control denial must obey the G-only rule; camera drama is not an exception.

The exit contract should cover success, cancellation and interruption. On a normal exit, the player's camera and input should return in a documented order, while any remaining visual effects become harmless residual presentation. On interruption, the system should release what it owns even when a character disappears or a target becomes invalid. These are production requirements proposed for a later implementation. No such controller was executed or tested in this research pass.

The final pose matters because it shapes the transition. The reach versions return to a shared neutral state for comparison, but that control is not automatically the best gameplay endpoint. A cinematic may need to end facing the opponent or preserving an approved airborne state. Evaluate the visible body relationship and the actual permitted state separately. A smooth-looking camera cut cannot compensate for an actor being teleported into an invalid contact or an opponent retaining an unintended lock.

Build the verification plan around observable failures. Test input restoration, camera ownership release, cleanup of residual effects, repeated activation, actor removal and low-frame-rate behavior in the isolated implementation. Record which conditions were actually executed, with the scene and code version. A list of planned checks must remain labeled as planned. The offline geometry checks in this atlas do not substitute for those runtime cases, and no device performance target has been established by the renders.

This distinction also protects the existing approved presentation. Theme089/Inked Steel and locomotion should not be replaced merely because a reference film uses a different visual language. Extract a useful timing or staging principle, then adapt it within the current design. Likewise, character candidates and dramatic powers in reference footage do not authorize roster changes or new control rules. The research library supplies evidence and proposals, not automatic implementation permission for every idea it contains.

A practical handoff packet contains the event brief, selected reference frames, source URLs and review scope, original blocking scene, known failures, intended runtime contract and a short list of untested requirements. It should allow another assistant to continue without retelling the entire conversation or confusing a saved video with a watched one. That is the purpose of the linked notes and manifests: a reusable, honest production memory whose limits remain visible alongside its strongest examples.

## Evidence

[Original experiment](Artifacts/experiment.json) · [Controlled hesitation revision](Artifacts/revision.json) · [Reproduction files](Artifacts/README.md)

## Related production notes

[Preserve the body after a cinematic decision](Preserve%20the%20body%20after%20a%20cinematic%20decision.md) · [Prompt an AI animator with causes and competing reads](Prompt%20an%20AI%20animator%20with%20causes%20and%20competing%20reads.md) · [Lab index](INDEX.md)
