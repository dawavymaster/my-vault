---
title: Figma textures and moderation
tags: [workflow, figma, moderation]
date: 2026-10-10
---
# Figma textures and moderation

## Figma
- Flat art (labels, logos, signs, newspapers, ad screens) is designed with the Figma MCP (`use_figma`, load the figma-use skill first) and exported as PNG into the job's `tex/` folder. If Figma is unavailable, draw it with PIL and say so.
- Ad screens are built from separate layers (background, product, logo, headline, tagline) so code can animate them.
- Real DC brands are allowed (Daily Planet, LexCorp, S.T.A.R. Labs). Real-world brands are not used.

## Moderation check (before export and before import)
On 2026-10-09 an ad reading "STARLABS.MET" was flagged as an off-site link and the owner's account got a ToS warning. Never put any of these in a texture, decal or FBX image:
- web addresses or anything domain-like (".com", ".net", ".tv", "NAME.MET")
- hashtags, at-handles, social-media names
- phone numbers or "call" numbers
- mail-in money offers
- dating or romance text, personals
- diet or weight-loss ads
- self-harm words (e.g. DC's "Suicide Slum")

After the warning, many earlier uploads went back to "pending review" and drew black; they were re-uploaded clean.

Related: [Importing into Studio](../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md), [Decisions](../../99%20Vault%20Administration/History/Decisions.md), [Rules for Claude](../../99%20Vault%20Administration/Rules/INDEX.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)
