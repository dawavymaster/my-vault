---
title: "05 Transport names do not define combat authority"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 05 Transport names do not define combat authority

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

The Godot multiplayer guide distinguishes low-level transport access from higher-level peer and scene networking. Its introductory TCP/UDP comparison is a teaching simplification, not a complete latency model. Roblox manages its own networking interfaces and hosting model; SMASH should not inherit Godot peer setup, port-forwarding instructions, or RPC assumptions by copying names.

## Original SMASH exercise

Choose one ability request and draw the authority chain. Identify the untrusted player intent, server eligibility decision, accepted action identity, predicted local presentation, confirmed consequence, and terminal cleanup. For each message, state whether its meaning is replaceable or whether losing it would leave the state incomplete. Reliability and ordering are transport properties; neither makes the sender's claim trustworthy.

Construct a fake transport fixture that delays, duplicates, and reorders presentation updates while keeping the authoritative policy explicit. The client may display a reversible anticipation while awaiting confirmation, but it must not award damage or resources merely because its animation reached a marker. A denied move needs a directed visual exit rather than a full attack followed by an abrupt teleport back.

Give the fixture a character-generation change and a round boundary. An old release or cleanup should not affect the new character. Add a valid new action immediately afterward so a broad “ignore everything from this player” workaround cannot pass. Distinguish stale identity rejection from an actual networking outage in the diagnostic report.

## What to borrow and what to verify

Borrow the habit of defining abstraction boundaries and message meaning. Verify actual Roblox remote contracts, payload bounds, scheduling, and server/client behavior in current documentation and code. Do not assume transport selection alone solves cheating, prediction, lag compensation, or scene readiness. Those are separate policies with separate evidence.

The visual design also needs authority-aware staging. A long cutscene should know when participation is admitted, which actor generation owns it, and what happens if a participant disappears. It should not use a gorgeous preview as proof that multiplayer control is safe. Preserve the current scoped M1, parry, and X/C/V permissions rather than importing older blanket rules or inventing new control denial.

## Acceptance and Claude prompt

A pass reconstructs the intended terminal state after the declared delay and loss cases, keeps permanent consequences authoritative, and shows a valid fresh action after recovery. It reports the network conditions actually tested and the remaining engine integration work. There is no claim that a fake transport reproduces every Roblox production condition.

“For one ability, specify the meaning, authority, lifetime, and recovery policy of every message. Build delayed, duplicated, stale-generation, and denied-admission cases before modifying live code. Separate prediction from confirmed consequence and review the animation exit for each outcome. Use Godot material to reason about boundaries, not to copy native networking APIs.”

Source: [Godot 4.7 reference](../Reference/tutorials/networking/high_level_multiplayer.md). Review scope: First 6500 source characters: high/low-level networking, protocol tradeoffs, peer abstractions.

Related: [Bridge index](INDEX.md) · [01 Scene contracts without path coupling](01%20Scene%20contracts%20without%20path%20coupling.md) · [07 Parallel authoring needs an explicit commit boundary](07%20Parallel%20authoring%20needs%20an%20explicit%20commit%20boundary.md) · [Library index](../INDEX.md).
