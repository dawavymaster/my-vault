---
title: "Roblox image thumbnails and icons"
tags: [research, trailer, thumbnail, icon, roblox, discovery, claude-campaign, track-j]
date: 2026-10-25
---

# Roblox image thumbnails and icons

**Purpose:** collect the official specs and the A/B system for Roblox thumbnails and icons, and turn them into a SMASH thumbnail plan that matches the owner's illustrated-thumbnail preference.

## Official facts (Roblox Creator Docs, read 2026-10-25)

**Thumbnails:**
- **16:9, ideally 1920×1080**, in .jpg/.gif/.png/.tga/.bmp. Non-16:9 uploads are *stretched* to 16:9.
- **Avoid essential text or elements at the bottom.** Metadata such as player count may cover it.
- Thumbnails should give relevant, unique imagery of what players will do. Avoid ambiguous graphics. Express the theme and colour (bright for comedic, dark for horror).
- **Home-page thumbnail personalization:** activate **2 to 5** thumbnails (each under 3 MB and at most 1920×1080). Roblox shows each to random users, measures the **qualified play-through rate** (qualified plays divided by impressions), then gives more impressions to the winner *per user group* while still exploring. In testing, games using it averaged **+8.5%** qualified play-through rate, and some reached +50%. Roblox recommends **keeping several active** rather than deleting losers, testing new thumbnails with each major update, and then leaving them alone until the next update. A performance table shows impressions, qualified plays, average playtime, play-through rate and the winning segment.

**Icons:**
- Square, **at least 512×512**. They're shown as small as **150×150**, so preview at small size.
- Express theme, tone or genre. Use colour and contrast to set mood. Avoid ambiguous graphics and the default icon.
- One icon per locale, moderated.

## SMASH thumbnail plan
The owner's 2026-10-11 preference: polished illustrated Roblox-style thumbnails with block bodies, expressive faces, dynamic perspective and saturated effects (vault Thumbnail and icon references). Requested heroes include SpongeBob, Superman, Spider-Man, Wolverine, Homelander and A-Train.

Run **4 personalization variants**, each testing one idea:
1. **Versus clash:** two famous heroes colliding mid-frame (Superman vs Homelander), with a diagonal composition.
2. **Ultimate moment:** one hero mid-G-ultimate with an element-coloured effect, low angle.
3. **Roster crowd:** 6 to 8 heroes in a pyramid, showing the size of the roster.
4. **Anime vs hero:** Goku vs Superman.

Composition rules: the subject in the upper two-thirds (the bottom may be covered), faces large enough to read at small Home tile sizes, one focal point, and text minimal or none (it must pass moderation).

**Icon:** one hero face with a fist or effect, readable at 150 px. Test it by downscaling to 150 px and checking that the hero is still recognisable.

## Failure checklist
- [ ] Important element in the bottom strip.
- [ ] Non-16:9 upload (stretched).
- [ ] Only one active thumbnail (personalization can't run).
- [ ] Winners deleted too early (Roblox warns against this).
- [ ] Unreleased heroes in a public thumbnail.
- [ ] Icon unreadable at 150 px.

## Sources (what was read)
- Roblox Creator Docs "Thumbnails" (images, personalization, best practices): https://create.roblox.com/docs/production/publishing/thumbnails (official).
- Roblox Creator Docs "Icons": https://create.roblox.com/docs/production/publishing/experience-icons (official).
- DevForum thread "How to get playthrough rate up" (a community lead: thumbnails should tell players what the game is about): https://devforum.roblox.com/t/how-to-get-playthrough-rate-up/4772142 (read via a search summary only).
- A third-party claim of "+40% CTR from good thumbnails" appeared in search results without an official source and is **not used**.

## Evidence limits
Personalization results are Roblox's aggregate claims. SMASH's own numbers are unknown until tested.

## Next exercise
Produce the four variants (Figma or Studio staging, see note 41), activate all four, and log the performance table weekly in the vault.

Related: [Thumbnail and icon staging recipes](41%20Thumbnail%20and%20icon%20staging%20recipes%20in%20Studio.md) · [Roblox video thumbnail rules](35%20Roblox%20video%20thumbnail%20rules.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [INDEX](INDEX.md)
