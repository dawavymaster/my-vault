---
title: "Subtitle lanes and audio independence"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Subtitle lanes and audio independence

Audio contributes character and impact, but it should not be the only way to understand a consequential event. Separate dialogue subtitles, combat outcome signals and directional threat information. A subtitle repeats speech; it does not automatically explain where an attack came from or whether damage was accepted.

SMASH's owner notes specify bottom-right subtitles for the player's own lines and plain white cinematic subtitles. A research proposal should preserve those decisions while examining collisions with ability controls, results and other notices. Nearby voices also need a clear priority model so simultaneous heroes do not become an unintelligible chorus.

Failure cases include a spawn line covering an ability label, a long subtitle disappearing before it can be read, or several voice lines causing important hit feedback to be missed. Showing every nearby line at once can be as confusing as playing every line at full volume.

Validate with sound off, speech reduced and a crowded combat recording. Ask what essential events remain understandable and which require another cue. Test long localized lines and a cinematic interrupted by respawn or round end. Record subtitle ownership and dismissal rules. Any new caption or audio grouping proposal should use the approved layout language and distinguish accessibility information from decorative character banter.

Research basis: [Roblox — Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility) — non-color cues and player accessibility preferences matter; [Roblox — Localization](https://create.roblox.com/docs/production/localization) — automatic and manual translation are supported workflows. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Safe areas and combat control reservations](Safe%20areas%20and%20combat%20control%20reservations.md), [Notification priority during combat](Notification%20priority%20during%20combat.md), [Contrast over metal and moving worlds](Contrast%20over%20metal%20and%20moving%20worlds.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Voice concurrency in crowded fights](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Voice%20concurrency%20in%20crowded%20fights.md) — Caption priority should reflect selected audible information and preserve visual alternatives.
<!-- /development:bridge -->
