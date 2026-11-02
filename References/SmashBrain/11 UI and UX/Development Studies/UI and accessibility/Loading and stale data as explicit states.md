---
title: "Loading and stale data as explicit states"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Loading and stale data as explicit states

An interface must distinguish loading, missing, unavailable and empty. A blank hero grid could mean no heroes exist, the profile has not loaded or a request failed. Those meanings require different next actions. Showing a normal zero balance before data arrives can make a returning player believe their progress was erased.

For SMASH, specify data readiness separately for hero ownership, shop availability, prices, rewards and round admission. Use approved panel chrome to display the state, with concise language and a reasonable retry route where supported. Do not present placeholder values as confirmed account information.

Failure cases include enabling a purchase using a stale price, equipping an unverified hero, or showing a countdown from a previous shop rotation. A spinner that never resolves is also a state with no useful exit. The interface should not invite repeated purchases to repair an uncertain transaction.

Validate a state matrix with delayed data, partial success, failed refresh and data arriving after the player has left the panel. Compare what is displayed with what actions remain enabled. A future implementation test should also cover reconnection and round transitions. The design output is a set of honest messages and action rules, not a promise that a timeout always means the underlying operation failed.

Research basis: [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md), [Input glyphs that follow actual context](Input%20glyphs%20that%20follow%20actual%20context.md), [Handoff records for exact visual values](Handoff%20records%20for%20exact%20visual%20values.md)
