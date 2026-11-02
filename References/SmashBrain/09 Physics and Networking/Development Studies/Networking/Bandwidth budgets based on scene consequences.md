---
title: "Bandwidth budgets based on scene consequences"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bandwidth budgets based on scene consequences

## SMASH production guidance

A bandwidth budget should start from the scene the game must support: simultaneous fighters, active projectiles, nearby voice cues, spectator views and a cinematic burst. Inventory the streams by update frequency, payload shape and recipient count. The multiplication by recipients is easy to overlook when an apparently small event is broadcast globally.

Prioritize correctness traffic, then spend the remaining budget on presentation. Reduce redundant state, coalesce replaceable updates and scope audiences before making messages difficult to decode. A held aim stream may be updated less frequently without changing the approved input semantics, but the decision needs measured visual and targeting error. Never solve congestion by dropping the only authoritative reward or cleanup record.

A failure is optimizing average traffic while round start sends a large snapshot, costume changes and many effects together. Another is treating a documented platform throttle as a desired operating rate. Leave headroom and handle overload deliberately; platform limits can change and are not a guarantee of good player experience.

Validate steady combat and burst cases separately. Capture message counts and approximate sizes by category, then compare with observed latency and frame behavior. Record the scene and client count so later measurements are comparable. The result should be an internal target with a rationale and revision date, not an invented universal Roblox networking limit.

Basis: Unreliable channels trade delivery guarantees for transient data. [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Payload design before compression](Payload%20design%20before%20compression.md), [Interest management by gameplay relevance](Interest%20management%20by%20gameplay%20relevance.md), [Network observability with action correlation](Network%20observability%20with%20action%20correlation.md), [Performance budgets from repeatable scenes](../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md)
