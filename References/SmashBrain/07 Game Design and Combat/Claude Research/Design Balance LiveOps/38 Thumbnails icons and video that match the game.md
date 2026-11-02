---
title: "Thumbnails, icons and video that match the game"
tags: [research, roblox, discovery, thumbnails, marketing]
date: 2026-10-25
status: research-complete-implementation-false
---
# Thumbnails, icons and video that match the game

**Purpose.** Make SMASH's store-front art earn clicks honestly, using Roblox's own specs and testing tools.

## Mechanism
Roblox Creator docs:
- **Icon**: square, at least 512x512, previewed at small sizes (it shrinks to about 150x150 in places). Should express theme, tone and genre; colour and contrast signal mood.
- **Thumbnails**: up to 10 images or videos on the details page; images 16:9, ideally 1920x1080, under 3 MB for personalisation uploads. Avoid essential text or elements at the **bottom**, where player-count metadata can cover it.
- **Thumbnail personalisation**: activate 2 to 5 Home thumbnails; Roblox shows each to random users, then gives more impressions per user group to the winner while still exploring. In testing, it raised qualified play-through rate by about 8.5% on average. Keep several active rather than picking one winner; test new sets with each major update and then leave them alone until the next update.
- **Videos**: authentic gameplay; up to 3 uploads per month; camera work, light post-processing, highlight cuts, in-game UI text and catalog music are allowed. Not allowed: gameplay that does not exist, artificially enhanced graphics, real-world footage, voice-overs or lyrics, ad claims such as "50% off" or "Free UGC". Rejected videos still use the quota. Consoles and VR do not show video thumbnails.
- A custom thumbnail is required for Home recommendation impressions (Discovery).

## Application to Smash Universe
- **Icon**: a single bold hero silhouette or two heroes clashing, readable at 150 px, in the Theme089/Inked Steel palette rather than generic glow. Use real in-game renders (owner rule: never AI-generated art for shop art; apply the same standard here).
- **Thumbnail set (3-5 for personalisation)**: one cinematic G ultimate moment, one six-fighter FFA brawl, one lobby with statues ("scream heroes"), one new-hero spotlight per update. All must be real captures.
- **Video**: a 20-30 s cut of real rounds: M1 string, an X/C/V, a parry, a G cinematic. No voice-over, no claims text.
- **Text**: game name and at most a short gameplay phrase; nothing at the bottom edge; avoid any text that could hit moderation: the project has already received a moderation warning over texture text, so no links, hashtags, phone numbers or similar words in any image.
- **IP care**: crossover heroes are recognisable characters owned by others ([50](50%20IP%20and%20real-person%20likeness%20risk%20in%20a%20crossover%20roster.md)). Featuring logos or official art in thumbnails raises takedown risk; prefer in-game blocky renders.

## Failure checklist
- [ ] One thumbnail only, so personalisation cannot run.
- [ ] Text or hero faces at the bottom edge.
- [ ] Thumbnails show effects or maps not in the public build (Watchtower, Gotham are held back).
- [ ] Video with narration or a "FREE" claim.
- [ ] Official studio logos or film stills used.

## Sources
- Roblox, Thumbnails (specs, personalisation, video rules, best practices): https://create.roblox.com/docs/production/publishing/thumbnails. Read in full.
- Roblox, Icons: https://create.roblox.com/docs/production/publishing/experience-icons. Read in full.
- Roblox, Discovery (custom thumbnail requirement; unique metadata): https://create.roblox.com/docs/discovery. Read in full.
- Local: [Public release](../../SMASH%20Systems/Public%20release.md), [UI style guide](../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
SMASH's current icon and thumbnails were not viewed in this session.

## Next exercise
Inventory the current icon and thumbnails from the game page (screenshots), and check each against the failure list before proposing a new set.

Related: [Track L index](INDEX.md) · [37 First-play bounce](37%20Play-through%20rate%20and%20first-play%20bounce.md) · [39 Metadata](39%20Genre%20metadata%20and%20discovery%20penalties.md) · [70 Influencers](70%20Influencer%20and%20streamer%20readiness.md)
