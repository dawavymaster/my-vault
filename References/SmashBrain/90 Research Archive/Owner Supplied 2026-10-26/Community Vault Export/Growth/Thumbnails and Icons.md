> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Thumbnails and Icons (all games)

The icon decides whether people click. Thumbnails decide whether they press Play. Researched 2026-10-02 - trends change, re-check every few months.
See also [[Getting Players]], [[Analytics Guide]].

## Sizes and limits (official docs)
- **Icon**: square, **512x512** minimum. Shown as small as **150x150** - always check it at that size. (checked 2026-10, source: https://create.roblox.com/docs/production/publishing/experience-icons)
  - Upload: Creator Dashboard > game > Places > start place > Icon.
- **Thumbnails**: 16:9, **1920x1080**, under 3 MB, jpg/png. Up to **10** images/videos. (checked 2026-10, source: https://create.roblox.com/docs/production/publishing/thumbnails)
- **Videos**: 3 uploads a month (rejected ones count). Must be REAL recorded gameplay - not a screenshot slideshow. Text only to explain gameplay ("Collect coins to boost jumps"), no "Play now"/"50% off"-type claims, no voice-over, and music only from the Roblox catalog. Record with Studio freecam (Left Shift + P in a solo playtest). Our first video was rejected 2026-10-02 for breaking these rules. **Since Sept 30 2026 YouTube links are removed from game pages - upload videos directly.** Real gameplay only (camera angles, logo, highlight cuts and catalog music are OK; no voice-over, no fake graphics, no "50% off" text). Not shown on Xbox, PlayStation or VR.
- Everything goes through moderation first.

## Thumbnail personalization (use it!)
- Creations > Places > Thumbnails: mark **2-5 thumbnails as active**. Roblox then shows each player the one they're most likely to click (multi-arm bandit - finds winners in hours).
- Roblox reports **+8.5% play-through on average, some games +50%**. (checked 2026-10, source: https://create.roblox.com/docs/production/publishing/thumbnails)
- Keep important stuff away from the **bottom** of thumbnails (UI covers it).
- Ads Manager shows click rate per thumbnail - use it to compare.
- 2026: Open Cloud APIs exist for thumbnail personalization and experiments.

## What works right now (2026 trends)
- **One clear focal point**: one character, one big object, or one emotion. Not a busy collage.
- **Bright, saturated colours with strong contrast** between the subject and the background. Muted, realistic palettes disappear in the feed. Neon accents (pink, electric blue, glowing green) on the key thing, not everywhere.
- **Action poses and dramatic camera angles**: mid-punch, mid-jump, mid-transformation. Looking up at a character = powerful.
- **Faces with strong emotion**: shock, excitement, triumph. A face beats a logo.
- **Blurred or simple backgrounds** so the subject pops.
- **Text: 0-4 huge bold words** max ("NEW WORLD!", "UPDATE", "SECRET BOSS"). Centred text reads best on phones.
- **Consistent branding**: same font (FredokaOne for us), colours and logo style across the icon and all thumbnails, so players recognise the game.
- Minimal and clean can stand out *because* everything else is cluttered.

## Avoid
- Clutter, too much text, tiny details that vanish at 150 px.
- Blurry or low-resolution images.
- Generic stock-looking art.
- **Misleading images** (stuff that isn't in the game). Roblox bans "deceptive, sensational or misleading" metadata, and the algorithm punishes it anyway (players leave = low play-through).
- Looking like a copy of another creator's thumbnail.

## Recipe for our simulator games
- **Icon**: the game's main character (or the coolest fighter) close up, huge, shocked/powerful face, glowing aura, bright background, maybe "+1" in big FredokaOne. Test at 150 px.
- **Thumbnails (make 3-5, all active)**:
  1. Hero shot: strongest fighter powering up, huge Power number exploding.
  2. Pets: the rarest pets in a bright row, one huge.
  3. Boss fight: giant boss towering over the player, health bar.
  4. World: the newest world (snow world, portal), "NEW WORLD!".
  5. Hatch moment: a Secret/Mythic hatch with rays.
- Take shots in Studio (screen_capture with a set camera, UI hidden), then add text/glow in PIL with FredokaOne. Same pipeline as the trailer (`.tools/make_trailer.py`).
- Update the title/thumbnail with each big update ("[NEW WORLD]" style tags in the title are common - keep them honest).

## Sources
- [Roblox docs: Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)
- [Roblox docs: Experience icons](https://create.roblox.com/docs/production/publishing/experience-icons)
- [DevForum: Personalize your thumbnails](https://devforum.roblox.com/t/live-now-personalize-your-thumbnails-to-attract-more-users/3257233)
- [DevForum: Open Cloud APIs for analytics, experiments, thumbnail personalization](https://devforum.roblox.com/t/new-opencloud-apis-for-analytics-events-experiments-and-thumbnail-personalization/4828676)
- [Top Roblox thumbnail trends 2026](https://simplified.com/blog/ai-design/roblox-thumbnail-trends)
- [How to make a Roblox thumbnail that gets clicks (2026)](https://vizzbees.com/blog/how-to-make-a-roblox-thumbnail)
- [Roblox Community Standards (misleading content)](https://about.roblox.com/community-standards)

## Pre-publish checklist (Thumbnail Coach)
Run before every publish:
1. Icon is **512×512** and still readable at ~**128–150 px** (one subject, genre-obvious, high contrast).
2. Each Home thumb is ~**1920×1080**; critical art kept **off the bottom** (player-count overlay).
3. **2–5 dissimilar** active Home thumbs (personalization); don't restart tests inside ~7 days after a change.
4. High contrast; honest gameplay (no clickbait not in the game); minimal bold text; shrink-test on phone.
5. Icon ↔ title ↔ first 60 seconds of gameplay align.
6. Sims/obbys: candy-bright character/object. Horror/survival: mood + threat cue.
7. No native icon A/B — test via sequential swaps / thumbnail proxy / small ads.
8. Optional: attach prior version when swapping so regressions are obvious.

Common fail patterns (steal/raid & pet-sim): cluttered collage; tiny pets that vanish at 150 px; bottom-heavy art; cloning a hit's exact look; "NEW" text with nothing new shipping.

## Owner's ideal thumbnail (2026-10-03) - the before/after split
Reference: Reference Images "BAKZ - ideal thumbnail before-after". Recipe we used for Build a Nest (`Marketing/BuildANest/thumb0_before_after.jpg`):
- Two captures of the SAME plot in a Studio play test: before (1 twig ring + Sparrow, you standing beside it) and after (huge 5x5 nest of the rarest rings + rare birds). Stage with NestTest (rebirths, give, givebird), hide all GUIs + billboards, noon, a client DepthOfFieldEffect for the soft background.
- Compose in PIL: each half cropped around its subject, a slanted split (top x 1010 -> bottom x 860), white line with a dark edge, one huge number per side in FredokaOne with a thick ink stroke: yellow "$0" left, RAINBOW "$1,542,848" right (owner 2026-10-03: hue sweep left-to-right as a letter mask + a soft white shine on the top half). No other text.
- Honest: both scenes are real game states.
- No player avatar in the shot (owner 2026-10-03: "remove my avatar") - move the character far away before capturing. Script: `Marketing/BuildANest/make_before_after.py`.
- Make this the FIRST active thumbnail; keep the other 3 as alternates for personalization.

## Build a Nest thumbnail set (2026-10-03, from the owner's reference set 2)
Owner's goal: CTR. Owner refs in Reference Images ("Owner's ideal thumbnails, set 2"). We kept them honest by adding real 1-in-1,000,000 Galactic items to the game first (v73) - the vault rule against misleading thumbnails still stands.
- Staging trick: a client-only "hero" model (bird built from `C.BirdParts` scaled 3-3.6x) on open grass, 3/4 view so the side eye + beak show (front-on blocky birds look faceless), DepthOfField for the background, NestClient disabled during capture so signs/arrows don't pop back, a die + blocky hand built from parts in front of the camera.
- Avoid Neon on things the camera is close to (blows out under the owner's Bloom 2) and strong PointLights (wash everything pink).
- Compose: `make_thumbs.py` (load+crop, speed lines, rainbow text with shine, split with slanted white line).
