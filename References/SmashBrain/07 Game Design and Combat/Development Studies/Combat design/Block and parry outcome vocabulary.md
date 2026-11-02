---
title: "Block and parry outcome vocabulary"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Block and parry outcome vocabulary

A defensive action needs a distinct explanation for starting too early, starting too late, facing the wrong way and successfully reducing or rejecting damage. Without that vocabulary, players cannot tell whether their timing improved. A flash alone rarely explains why an apparently identical input produced another result.

Build a SMASH defense matrix from current code before proposing changes. List eligible attack categories, facing requirements, timing conditions, resource consequences and the signal shown to each participant. The matrix must respect G-only stun and knockdown; a regular attack's parry response must not smuggle in prohibited control denial.

Failure cases include a successful block looking exactly like a full hit, a parry signal playing before server acceptance, or a late defensive input being buffered into a later unrelated attack. A player may then learn a false timing rule and become less effective through practice.

Validate with a repeatable attacker sequence and deliberate timing offsets in an authorized test. Compare defender explanations before displaying internal results. Include ranged basics, abilities and attacks from behind where those categories exist. Keep visual feedback, damage mitigation and movement restrictions in separate columns. If the proposed response changes an actual rule, document that scope explicitly instead of disguising it as a sound or animation improvement.

Research basis: [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests; [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md), [Input buffering and unintended commitments](Input%20buffering%20and%20unintended%20commitments.md), [Control denial audit for regular attacks](Control%20denial%20audit%20for%20regular%20attacks.md)
