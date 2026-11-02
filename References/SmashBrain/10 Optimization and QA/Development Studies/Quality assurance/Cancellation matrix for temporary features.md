---
title: "Cancellation matrix for temporary features"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cancellation matrix for temporary features

Related: [Discipline index](INDEX.md) · [Network adversity without changing rules](Network%20adversity%20without%20changing%20rules.md) · [Respawn and character replacement testing](Respawn%20and%20character%20replacement%20testing.md) · [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

Every temporary feature needs more endings than its normal completion. List the owners and events that can invalidate it: caster death, target death, respawn, match end, menu exit, asset failure, replacement by a newer action and explicit cancellation. For each ending, define the expected state of camera, input, sounds, effects, attachments and deferred callbacks.

The Roblox debugger can inspect the call sequence and current state while an interruption is reproduced. [Debugging](https://create.roblox.com/docs/studio/debugging) Use that evidence to locate cleanup responsibilities rather than adding broad emergency resets everywhere. A reset that restores one feature's defaults can overwrite another feature that legitimately owns the same resource.

Choose a few precise interruption times: before startup finishes, during the active effect, during recovery and immediately after nominal completion. Repeat with two overlapping owners where allowed. Verify that stale callbacks cannot reclaim resources after the new owner starts. For SMASH, inspect actual mobility and camera behavior as well as internal flags; an invisible constraint can violate the G-only rule even if a variable named Stunned remains false. The matrix is complete only when each exit has a defined owner and observable outcome. Passing normal completion does not close these interruption cases, and documentation alone is not evidence that they passed.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
