---
title: "Energy transfer joints and contact sockets"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Energy transfer joints and contact sockets

**Source basis:** Riot links visual clarity to understanding actions. Contact sockets below are an original spatial construction technique, not a recovered reference implementation. [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

When a beam, construct or aura meets a character, the joint often exposes the illusion. A perfect line ending in empty space looks disconnected; a giant flash covering the join looks evasive. Design a contact socket that explains how energy attaches, enters or leaves. The socket should respond to the relationship between two forms rather than merely sit at a convenient world coordinate. Different joins can imply grip, conduction, pressure or a portal-like transition without changing the actual move outcome.

For an emitter hand, consider a compact gathering shape that remains aligned with the palm while the outgoing path begins beyond the skin. For a construct grip, allow the handle and hand to share a stable point while a small collar supplies the magical transition. For a surface contact, use a flattened response whose normal agrees with the surface. Record each socket's owner, orientation source and permitted separation. A socket attached to a moving character needs an explicit answer for what happens when the character disappears.

The distinctive failure is a gap that opens during a wrist turn because the effect was aligned to the forearm rather than the hand. Another is a contact cap that remains facing the camera and appears to slide over the target instead of meeting it. Do not solve these problems by enlarging the cap until it hides the actor. Correct the reference frame or use an intentional flexible transition. A decorative socket must not become a new hit detector or a second damage event.

Proposed review uses extreme wrist orientations, bent elbows, separated actors and a moving surface. Show the joint without surrounding sparks, then with the full effect. Track whether the apparent energy path crosses the intended contact point throughout the authored phase. Include cancellation and respawn in the later engine plan, with a requirement that obsolete sockets disappear without attaching to a replacement actor. This adds a construction-level study of joins, beyond the existing general guidance on beam endpoints, by treating the meeting of materials as a distinct visual event.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Traveling pressure fronts across geometry](Traveling%20pressure%20fronts%20across%20geometry.md) · [Elastic recoil in magical constructs](Elastic%20recoil%20in%20magical%20constructs.md) · [Beam compilers with endpoint and gradient validation](Beam%20compilers%20with%20endpoint%20and%20gradient%20validation.md) · [Existing study: Beam tangents and moving endpoint stability](../../Development%20Studies/VFX%20production/Beam%20tangents%20and%20moving%20endpoint%20stability.md)
