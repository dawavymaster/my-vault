---
title: "User text filtering and authored-content review"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# User text filtering and authored-content review

## SMASH production guidance

User-provided text and authored game content need different review paths. Submitted text that other players can see must go through the appropriate platform filtering workflow before display. Authored signs, hero lines and promotional textures still require the owner's specific moderation review, including the stricter forbidden-content list recorded in the vault.

Keep the author's identity with a user text submission so filtering has the correct context. Bound input length and request rate before invoking a yielding filter operation. Decide what the UI shows if filtering fails: a safe unavailable state or no display, not the raw unfiltered text. Do not filter each keystroke merely to support a final submitted label.

A failure occurs when the server filters one string but a later callback displays a newer raw input, or when a cached result intended for one audience is reused for another. Tie the result to its submission identity and intended audience. Persistent user text needs a reviewed display-time policy rather than assuming an old result remains universally appropriate forever.

Validate asynchronous completion order, filter failure, user departure and different display audiences using synthetic text. For authored art, inspect the actual rendered image before import because uploads can occur even during failed imports. This research created no signs, textures or voice lines and changes none of the owner's moderation constraints.

Basis: Text filtering distinguishes broadcast and user-specific output. [Text filtering](https://create.roblox.com/docs/ui/text-filtering). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md), [Cancellation tokens across yielding operations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Cancellation%20tokens%20across%20yielding%20operations.md), [Retention boundaries for diagnostics and receipts](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Retention%20boundaries%20for%20diagnostics%20and%20receipts.md), [INDEX](../../../99%20Vault%20Administration/Rules/INDEX.md)
