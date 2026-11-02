> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Game Dev Playbook (all games)

What we've learned making Roblox games, written so it can be reused for the next game too. Game-specific details live in each game's notes (for now: [[+1 Anime Awakening]]).

## Your taste (applies to every game unless you say otherwise)
- **Look:** Studs material on builds, the FredokaOne font in UI, faint studs on UI (never bold), no z-fighting (flickering faces).
- **Not over the top:** "make it look better" means cleaner and closer to the reference picture, not bigger or busier.
- **Size:** keep about the original size unless asked ("a bit bigger" means about 10-15%).
- **Players are young kids:** simple words, honest numbers, nothing confusing (for example "2x", not "0-1x").
- **Nothing may lag, and everything must be tested** before it's called done.
- **Reference pictures:** when you send one, match it closely. "For reference" means copy the look, not the object.

## UI and menus
- **HUD icons come from the Simulator Icon Pack** (Workspace."Simulator Icon Pack", each Part has a Decal with the image id) - check it first before drawing a new icon.
- **Match the game's own style without being told.** Every new menu, HUD button or build copies what's already there; never invent a new look (the owner had to ask once - don't make them ask again). Copy the closest existing piece first.
- **Menu recipe (house style):** square everything (no rounded corners); a gradient header tile with an icon-pack icon poking out at the left and the title in FredokaOne; the icon-pack red X on the right; a body of dark see-through glass (RGB 38,40,48 at 30% transparency, 4 px dark mitred outline) with the faint stud tile; buttons are gradient tiles with faint studs and a 3 px dark outline. Examples: Fighters/Inventory, Daily Rewards, Lucky Spin.
- **HUD buttons go in empty space, in pairs where possible**: Lucky Spin mirrors Playtime Reward on the other side of the boss timer (same size and height, follows the timer's edge when the boss name is longer). Animated icons (a slowly turning wheel) beat static ones.
- **Look:** square HUD tiles, FredokaOne with a thick dark outline, pop-in on open (Back easing), and a press "pop" on every button.
- **Phones:**
  - Roblox's joystick steals taps, so turn it off while a full-screen menu is open.
  - Buttons inside scrolling lists need a tap helper; a moving finger cancels the tap.
- **Popups never stack:** join popups (Daily Rewards, Offline) come first, and others wait until those close.
- **Red "!" badges:** only when there is something to do inside that menu, and they clear once the menu is opened.
- **Top-of-screen layout:** boss bars, goal bars and level-up messages all compete for the top centre. Give each a slot so they don't overlap.
- **Numbers:** count up instead of jumping.
- **Prize wheels / reward cards: icons, not words.** Use the icon-pack icons (potions, trophy, power arm) as UI images on top of a plain wheel picture so they turn with it; keep the real % and multipliers (2x, 10x) as the only text. The pack's "Power" icons are swords - use the game's flexing arm for Power.
- **Rewards:** big moments get a big centred announcement in its own high-layer screen.

## Map building
- **Show the growth where the player stands:** if the fantasy is getting taller or bigger, move the player into the thing (stand in your nest at its new height) instead of fighting the camera. If a game still has a shared goal, show it in the world too: a bar above it plus a fill you can see, not just the HUD. Build a Nest's Mega Nest was cut 2026-10-03. Do not build it.
- **Rebuildable:** build pieces with one script function, positioned from a ground point, and keep the builder file in `.tools/` so it can be rebuilt or resized.
- **Facing:** portals and important props face where players come from (usually spawn).
- **Glitch check:** run `.tools/MapAudit.luau` after map changes. It finds trees and rocks stuck in walls. Hills built into each other on purpose are fine.
- **Copied areas:** a copied lobby or world copies its problems too. Check every copy.

## Before building a game (or a big update)
Ask the three questions in Getting Players: one-sentence fantasy? something at spawn that makes players say "I want that"? why play this over the genre's biggest game? Then design for **retention first** (the Roblox algorithm ranks on D1, D2-7 and D8-28 retention, then on retention + spend together).

## Game design (what worked)
- **Stage areas:** normal enemies → elite enemies (bigger, darker, red aura) → boss plus 3 elites. The boss shows a top health bar with its drops and real chances.
- **Steady difficulty:** watch the funnels for big jumps. Each stage or rebirth step should be a steady multiple; a 6x or 28x jump makes about half the players quit.
- **Show the next step:** a "Next Goal" bar for new players, and open the Rebirth menu once the first time it's ready.
- **Cheap hooks:** copy the reference game's cheap first offers. Bigger bundles are always a little cheaper per item.
- **Layered loops:** a simulator needs 3-4 loops that refresh at different speeds (collect, upgrade, rebirth, social/trade) so every login has something ready.
- **Something cool at spawn:** the rarest fighter/pet on a podium where players spawn.
- **Co-play:** friend boost, server bosses, playing together - the algorithm counts it.

## Analytics routine
Full guide with benchmarks: Analytics Guide.
- **Pages to check:** Funnels (Onboarding, Stages, Rebirths, Purchases, Store), Error report, Crashes, Performance, Audience reach, Monetization and Ads Manager.
- **Things to remember:**
  - Retention and engagement pages lag about 2 days.
  - Highly engaged players must reach 250 before the game reaches all ages.
  - Check the questionnaire and compliance lines on Audience reach.
- **Where to log:** each game's analytics log.

## Marketing
Getting players and ads: Getting Players. Icons and thumbnails (sizes, 2026 trends, recipe): Thumbnails and Icons.
- **Trailer:** `.tools/make_trailer.py` turns Studio screenshots into a 30-second trailer:
  - zoom and pan on each shot
  - pop-in captions in FredokaOne, with flash cuts
  - an original synth beat, so there are no copyright problems
  - a 16:9 version for the Roblox page and YouTube, and a 9:16 version for TikTok, Shorts and Reels
- **How to use it:** set the shot list at the top of the file, then run `python make_trailer.py wide` and `python make_trailer.py tall`.
- **Good shots:** lobby overview, training, fighters, eggs, the stage route, a boss fight with the boss bar showing, new worlds, daily rewards.

## How Claude works with Studio
See [[Claude Technical Notes]] and [[Lessons Learned]]. Claude's skills: `roblox-world-builder` (any game) and the game's own skill (`anime-awakening-dev`).

## Retention + revenue features that fit any simulator (built 2026-10-02 in +1 Anime Awakening)
- **Lucky spin wheel**: a free daily spin + spins for session playtime + spin packs. Real chances printed on the slices (honest for kids). The server picks the prize and the wheel lands on it.
- **VIP pass**: a % boost to the main currencies + a chat tag. Simple and evergreen.
- **Premium bonus**: a small % boost for Roblox Premium members + a "Get Premium" button. (Premium Payouts ended July 2025 - replaced by Creator Rewards, which pay for engaged spenders and new/returning players; Premium closed to new sign-ups Apr 2026 in favour of Roblox Plus. See Monetization Systems.)
- **Notifications**: the official Roblox "Open Cloud" package (Creator Store, by Roblox). Ask for opt-in after a good moment (the first prize). One per player per day, 13+ only.
- **Like goal sign**: tried and removed - the owner doesn't want it (looks awkward, promises an update).
