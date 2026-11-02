---
title: Rules for Claude
tags: [rules, index]
date: 2026-10-25
---
# Rules for Claude

Hard rules. They always win over anything else.

**[Rules at a glance](Rules%20at%20a%20glance.md)**: every current binding owner rule on one page (combat, VFX, animation, UI, models and skins, moderation, workflow, Studio), with sources, dates and what each supersedes. Entry point for new sessions: [00 START HERE](../../00%20START%20HERE.md).

## Saving and safety
- Never save or publish the place. Remind the owner to press Ctrl+S, then Publish.
- Back up any script before editing it (`ServerStorage.UltimateBackups/<Name>_preNNN`).
- Only change what was asked. Don't remove existing features.
- The owner is not a programmer: do the technical work, and give short click-by-click steps only when they must act.

## Roblox moderation (the account got a warning once)
- Never put in any texture or image: web addresses or anything domain-like, hashtags, @handles, social-media names, phone numbers, "call/text/visit", mail-in money offers, dating or romance, diet or weight-loss, self-harm words (e.g. "Suicide Slum"), gambling.
- Check every generated sign, ad, newspaper or poster image before importing. Imports upload textures even when the import fails.
- Real brands and IP (DC, Marvel, Daily Planet...) are allowed.

## Required tools (2026-10-10)
- Maps: always Blender for models and Figma for flat art. Animations: Eclipse Animator is the owner-selected primary authoring tool (2026-10-17), based on references; Blender remains available for justified interchange. Effects: VFX Forge, following current spatial non-mesh rules. UI: always design in Figma first and match the [UI style guide](../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Details: [Required tools per job](../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md).

## Studio gotchas
- Studio's 3D importer rescales and rotates FBX files: always apply Blender's true sizes (truth.json) after import.
- If the import window stays blank white, Studio needs a save and restart.
- Don't fight the owner for the mouse; if they are playing or clicking, wait.

Related: [Owner preferences](Owner%20preferences.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)

<!-- r6-reference-first-20261017 -->
## Reference use is mandatory for visual creation

Follow [Reference-first creation and visual acceptance](../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md). Read relevant vault knowledge and inspect actual matching media before authoring. Keep evidence of what was viewed and adapted. Newer non-mesh VFX guidance supersedes older geometry-only wording; visual completion requires visual review.
<!-- /r6-reference-first-20261017 -->
