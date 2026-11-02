---
title: UI direction - Inked Steel
tags: [ui, style, direction]
date: 2026-10-12
---
# UI direction: Inked Steel

2026-10-12: owner wants the UI **comic-ish but realistic-ish**. This note records what the UI is now, what it needs to become, and the rules for getting there. It is a **skin on top of the existing Theme089 Figma chrome** (see [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), 2026-10-12): keep the shapes, swap the surfaces.

Design canvas with the audit and target mockups: [Smash Universe UI — Inked Steel](https://claude.ai/code/artifact/56a45b98-6199-42ca-8a41-25441822f2a8)

## One line
Real materials and lighting underneath (Injustice-style machined metal, bevelled gold, depth), comic ink on top (hand-inked outlines, halftone shading, angled panel cuts). Comic lettering only for the big moments.

## What we have now (screenshots 2026-10-12)

| Screen | Works | Broken / weak |
|---|---|---|
| ![Lobby](refs/current-2026-10-12/lobby.png) Lobby + hex nav | Hex nav reads instantly, one colour per tab | Round countdown floats over the hex buttons; left drawer tab fights the Roblox player list |
| ![Heroes](refs/current-2026-10-12/heroes.png) Heroes | Rarity-coloured cards, Oswald caps | Flat gradients, no ink or texture; detail panel ~60% empty; abilities are plain text; card says 100 HP but sandbox HUD shows 200/200 |
| ![Collection](refs/current-2026-10-12/collection.png) Collection | Coloured top border per suit | Grey tiles mute the suit colours; second row clipped by the nav; subtitle repeats the hero name on every tile |
| ![Shop](refs/current-2026-10-12/shop.png) Shop | Pack odds visible, purple pack stands out | Gold EQUIP looks like a buy button; daily skins show no rarity or price; Get Credits is below the fold |
| ![Credits](refs/current-2026-10-12/shop-credits.png) Get Credits | Clear tiers, best value marked | Hidden until you scroll |
| ![Profile](refs/current-2026-10-12/profile.png) Profile | Big readable numbers | Three boxes then empty space; debug copy "PROFILE CONNECTED / READY"; duplicate PLAY |
| ![Settings](refs/current-2026-10-12/settings.png) Settings | Simple, immediate | Toggles are plain text buttons; controls list is tiny |
| ![Daily quests](refs/current-2026-10-12/quests-daily.png) Quests | Progress bars + green CLAIM are clear | Roblox player list renders over the cards; chrome differs from main panels |
| ![Weekly quests](refs/current-2026-10-12/quests-weekly.png) Weekly | Mega Pack goal is clear | Same overlap issue |
| ![Combat HUD](refs/current-2026-10-12/combat-hud.png) Combat HUD | Slanted health/ult meters, colour-coded ability cards | Debug labels leak (T- TEST READY, OWNER SANDBOX); overhead name tags overlap; right-side key list repeats the hints under health |
| ![Loading](refs/current-2026-10-12/loading.png) Loading | Fast, has SKIP | Plain black, no art, no tips, bar has no % or stage text |

**Overall:** solid bones (one font, one nav, rarity colours, charcoal + gold) but no *surface*. Everything is flat gradients and straight boxes, so it reads as a generic simulator template rather than a comic-book fighter.

## Keep
- Oswald Bold, ALL CAPS, black stroke
- Hexagon nav and its six tab colours
- Rarity colours: Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white
- Charcoal + gold palette
- Slanted health/ultimate meters with red damage trail
- Ability card style (black body, coloured top and bottom edge), colour = type

## Change
1. **Ink layer:** every panel, card and button gets a 3 px near-black outline (#050608) and a SOFT drop shadow toward the bottom-right (offset 4,5 px, blur 5 px, black 80%). Owner 2026-10-12: "not a hard shadow, a soft one", then "slightly more apparent and towards the bottom right". This overrides the canvas's hard offset shadow.
2. **Real materials:** panels become machined gunmetal (top-lit gradient #3A404C → #1A1D24 with a 1 px highlight), trims become bevelled gold (#FFE7A0 → #F5C542 → #8E6A12).
3. **Halftone:** dot texture only in shadow areas (bottom of cards, under renders, lower half of bars). Never behind text.
4. **Cut corners** instead of the tan header strip: one 26 px corner cut per panel, title on a metal plate with a gold top edge.
5. **Hex nav → metal medallions:** ink rim, tab-colour bevel ring, dark recessed face, icon in tab colour. Selected tab lifts 6 px and its label turns gold.
6. **Comic accents, sparingly:** Bangers font for KO!, ULTIMATE READY!, reward pops, featured hero names. Red starburst for KOs. Cream caption boxes (#F2EBDD) for tips, round intros, quest titles. Max one starburst on screen.
7. **Layout:** one safe-area grid. Nothing renders under the bottom nav or the Roblox top-left/player list; countdown gets its own plate above the nav.
8. **Clean-up:** remove debug text, unify HP numbers, drop the duplicate right-side key list.

## Palette
| Token | Hex | Use |
|---|---|---|
| Ink | #0B0C10 | ground, outlines (#050608 for strokes) |
| Gunmetal | #1B1E25 | panels |
| Steel | #2C313B | raised surfaces, key tabs |
| Steel hi | #8A93A3 | highlights, neutral move cards |
| Paper | #F2EBDD | comic caption boxes |
| Gold | #F5C542 | trims, highlights, currency |
| Gold deep | #B8860B | bevel shadow |
| Action red | #E0362B | KO bursts, close button, damage |

## Type
| Role | Font | Roblox |
|---|---|---|
| Titles, buttons, numbers | Oswald Bold | `Enum.Font.Oswald` |
| Callouts only (KO, ultimate, rewards) | Bangers | `Enum.Font.Bangers` |
| Body / descriptions | Barlow Condensed (Figma) | `Enum.Font.RobotoCondensed` |

## Roblox build recipe
- **Panel:** 9-slice `ImageLabel` exported from Figma (metal gradient + cut corner + ink edge baked in) so the corner cut survives scaling. Shadow = soft (see Ink layer rule); native bars fake it with 4 stacked translucent ink layers (CombatStyle shadow223).
- **Ink outline on shapes:** `UIStroke` 3 px, Color #050608, `ApplyStrokeMode.Border`.
- **Text:** `UIStroke` 2-3 px #050608 on every label over art.
- **Gold / metal bevel:** `UIGradient` 3-4 stops, rotation 90.
- **Halftone:** tiled `ImageLabel` (Figma dot tile, ~8 px), `ImageTransparency` 0.5, masked to the lower half with a `UIGradient` Transparency sequence.
- **Starburst KO:** Figma export with ink edge, scale-in with Back easing 0.18 s, hold 0.6 s, fade.
- Add every new image id to `UI_IDS` in LoadingScreen182 (see [Loading screen](../SMASH%20Production/Loading%20screen.md)).

## Process
Same as the [UI style guide](INDEX.md): Figma frame first (use this palette and recipe), then build in Studio, then screenshot and compare with the design canvas.

## Open questions
- Ability type colours in the mockups (X/C/V/G for Spider-Man) are placeholders; use each hero's real type.
- Loading screen key art and featured hero need real Roblox hero renders (no AI art, per owner preferences).

Related: [UI style guide](INDEX.md), [Menus and UI](../SMASH%20Production/Menus%20and%20UI.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Loading screen](../SMASH%20Production/Loading%20screen.md)


## Research session 3 — 2026-10-15

[Combat UI quality prompt](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Prompts/Combat%20UI%20quality%20within%20approved%20art%20direction.md) adds state, safe-area and combat-context review instructions while retaining the approved chrome. Research only.


## Research session 6 — 2026-10-15

Three sampled portfolio concepts add reference-specific guidance for [temporary manipulation feedback](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Inventory%20motion%20and%20temporary%20affordances.md), [spatial inventory readability](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Spatial%20inventory%20and%20readable%20world%20interfaces.md), and [selection-associated model callouts](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Loadout%20callouts%20and%20progressive%20disclosure.md). These are concept studies, not proof of shipped-game success. Theme 089/Inked Steel and fixed combat controls are preserved; no Figma or live UI edits were made.


## Research session 7 — 2026-10-15

[Battleground HUD and combat footprints](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Battleground%20combat%20footprints%20and%20persistent%20HUD.md) and [domain transition ownership](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Jujutsu%20domain%20spectacle%20and%20transition%20ownership.md) add sampled evidence from finished Roblox combat footage. Large creator captions and Superman artwork overlays are not treated as game UI or roster evidence. Approved Inked Steel UI remains unchanged.
