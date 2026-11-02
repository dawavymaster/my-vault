---
title: "Health trails and truthful damage reading"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Health trails and truthful damage reading

The red trailing health segment communicates recent loss, while the main fill communicates current health. These two meanings must remain distinguishable under repeated damage, healing and respawn. An attractive delayed bar can become misleading if the player mistakes the trailing segment for health still available.

SMASH's owner-approved health treatment uses slanted gold outlines, darker lower shading and a sliding red loss trail. Preserve that visual contract while specifying its states. Define how a new hit interrupts the existing trail and how healing affects the delayed segment. Do not let a decorative easing curve dictate the authoritative health value.

Failure cases include rapid hits restarting the trail forever, healing creating a red segment that looks like new damage, or the old hero's maximum health persisting after a switch. A tiny remaining fill can disappear into a bevel even though the numeric value is nonzero.

Validate a sequence containing single damage, rapid damage, healing, lethal damage and respawn. Compare the numeric value, main fill and trail at every stage. Review at actual combat size over both bright and dark backgrounds. Ask a player to estimate their current safety after each event. A successful proposal improves interpretation while preserving the approved geometry and does not change health mechanics merely to simplify animation.

Research basis: [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision; [Roblox — Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers) — UI supports automatic sizing and size constraints. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Notification priority during combat](Notification%20priority%20during%20combat.md), [Contrast over metal and moving worlds](Contrast%20over%20metal%20and%20moving%20worlds.md), [Hero cards that separate lore and gameplay](Hero%20cards%20that%20separate%20lore%20and%20gameplay.md)
