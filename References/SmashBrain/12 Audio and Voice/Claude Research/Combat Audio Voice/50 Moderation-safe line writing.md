---
title: Moderation-safe line writing
tags: [research, audio, voice, moderation, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Moderation-safe line writing

**Purpose:** write voice lines, audio asset names and descriptions that pass Roblox moderation and don't risk account warnings.

## Mechanism
Roblox requires imported audio to follow its Community Rules and Terms of Use, and the import guide says uploaded audio enters a moderation queue; text-to-speech text must follow the Community Standards too. Moderation reviews the **audio content** (spoken words) and the **metadata** (name, description). SMASH has direct history here:
- 2026-10-12: Wolverine's line "more kids I have to put down" was removed because moderation could read it as harm to children; the replacement is "More rookies I have to put down."
- The project memory notes a ToS warning caused by text in a texture (links, hashtags, phone numbers, dating, diet or self-harm words).

Violent fantasy combat is normal on Roblox, but certain combinations trigger review: children or minors with violence, real-world weapons with real people, self-harm, sexual content, slurs, real hate groups, links and contact info, and drug references.

## Application to Smash Universe
Line rules:
- Never pair harm words (kill, put down, destroy, hurt) with words for young people (kid, kids, child, baby, little one, boy/girl as targets).
- Avoid "die", "suicide", "end yourself" style wording entirely; prefer "Stay down", "You're finished", "Lights out".
- No real-world people, politics, religions, slurs or drugs.
- Swearing: none; even mild words risk filtering for younger audiences.
- Kill lines target the opponent as a fighter, not as a person to be harmed beyond the fight.

Asset metadata rules:
- File names and descriptions are neutral: `VO_Kratos_Spawn_A`, "Kratos spawn line". Never paste the line text if it contains combat words; never include links, handles or hashtags.

## Failure checklist
- [ ] Harm word + minor word in one line.
- [ ] Line text pasted into the asset description.
- [ ] Self-harm or suicide phrasing.
- [ ] Real people or brands insulted.
- [ ] Contact info or links anywhere in metadata.

## Sources
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read (rights, Community Rules, moderation queue).
- [Roblox audio objects guide](https://create.roblox.com/docs/audio/objects): read (TTS text must follow Community Standards).
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-12 Wolverine), [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md); project memory on texture moderation.

## Evidence limits
Roblox does not publish its moderation model; trigger combinations are inferred from the project's own incidents and general platform rules.

## Scan result (2026-10-25)
A word-list scan of the 207 lines in `12 Audio and Voice/SMASH Production/Hero voice lines.md` found **no** minor-word lines and no self-harm phrasing. Two lines use explicit harm wording and are already live (so they passed moderation): Bane "I'm going to break your back!" (a famous comic beat) and Harley's kill line mentioning "your death". Keep them unless moderation flags them; avoid adding more lines of that kind.

## Next exercise
Run the same scan on the [Voice lines remaining 25 draft](../../SMASH%20Production/Voice%20lines%20remaining%2025%20draft.md) before any recording.

Related: [Index](INDEX.md) · [44 Voice line direction](44%20Voice%20line%20direction%20for%20heroes.md) · [59 Upload limits](59%20Audio%20upload%20formats%20limits%20and%20quotas.md) · [Rules index](../../../99%20Vault%20Administration/Rules/INDEX.md)
