---

title: UI style guide

tags: [ui, style, index]

date: 2026-10-10

---

# UI style guide



**2026-10-12: target look is [Inked Steel](UI%20direction%20-%20Inked%20Steel.md)** (comic-ish but realistic-ish: gunmetal + bevelled gold, ink outlines, halftone, Bangers callouts). Read it before any UI work.



Every menu, button, popup and HUD element in Smash Universe follows this look. **Design UI in Figma first** (frames, components, colours, fonts), then build it in Roblox to match. Always open the reference images below before designing.



## Reference images (owner-supplied, 2026-10-10)

| Reference | What to copy from it |

|---|---|

| ![Daily rewards](refs/ref-daily-rewards.webp) | popup layout, day cards, streak badge, progress track, big bold header, red-hex close button |

| ![Bottom menu](refs/ref-bottom-menu-hexagons.webp) | hexagon icon buttons, one colour per tab, white outlined label under each, red "!" notification badge |

| ![Level and cash](refs/ref-level-and-cash-bars.png) | slanted parallelogram stat bars (level = gold, cash = green), "+" buy button, small "2X CASH" sub-tag |

| ![Shop crates](refs/ref-shop-crates.webp) | shop cards with coloured top border, square art tile with title over it, odds box, gold price button + green Robux button, "?" info button |

| ![Ability keys](refs/ref-ability-keys.png) | ability slots: dark rounded square, key letter in a small top tab, bold white move name, gold-outlined charge bar with % |



## Full-size references



### Daily rewards popup

![Daily rewards popup](refs/ref-daily-rewards.webp)



### Bottom menu hexagon buttons

![Bottom menu hexagon buttons](refs/ref-bottom-menu-hexagons.webp)



### Level and cash bars

![Level and cash bars](refs/ref-level-and-cash-bars.png)



### Shop crate cards

![Shop crate cards](refs/ref-shop-crates.webp)



### Ability key slots

![Ability key slots](refs/ref-ability-keys.png)



## Fonts and text

- **Headers and buttons:** condensed heavy sans, ALL CAPS, Roblox `Enum.Font.Oswald` / `FredokaOne`-style weight (Figma: *Oswald Bold* or *Bebas Neue*). The "DAILY REWARDS!", "SHOP", "PLAY" look.

- **White text with a thick black outline** (Roblox `UIStroke` 2-3 px black, or TextStrokeTransparency 0) on everything over art or colour.

- **Sizes (at 1080p):**



| Text | Size |

|---|---|

| Popup titles | 60-72 px |

| Card titles ("DAY 1") | 36-44 px |

| Button labels | 28-34 px |

| Values ("2 Spins", "$1500") | 26-32 px |

| Small tags ("2X CASH", odds lines) | 18-22 px |

| Footer warnings | 22-26 px |



  Scale with the screen (UIScale / scaled TextSize), never tiny.

- Accent text colours: gold `#F5C542` for highlights, green `#3CFF6B` for positive, rarity colours (rare light-blue, epic purple, legendary gold, Robux rainbow gradient).



## Shapes and style

- **Hexagons** for main nav buttons, each with a solid, saturated colour, a gloss highlight, a dark outer rim and a drop shadow. Colours: gold, magenta, orange, green (PLAY, biggest), red, blue, purple.

- **Slanted parallelograms** for bars, tags and stat panels (skewed about 10-15°).

- **Thick dark outlines** (2-4 px, near-black) around every panel, card and button; slight bevel and inner gloss.

- **Panels:** dark charcoal with subtle diagonal stripe texture, a tan/gold header strip, a hard drop shadow. Cards get a bright top border in their category colour (green = claimable or normal, gold = best reward, red/blue/tan = shop categories).

- **Buttons:** chunky, rounded-rectangle or slanted, glossy gradient (green = go/claim, gold = buy with in-game cash, green with Robux icon = premium). Press = darker + shrink 0.95.

- **Close button:** red hexagon/pentagon with a white X, top-right, overlapping the panel edge.

- **Notification badge:** red circle, white "!", top-right of the icon.

- **Glow and burst:** radial light rays behind reward icons; sparkles on the best reward.

- **Icons:** soft, cel-shaded, light cream/pink/purple palette, chunky silhouettes.



## Motion

- Popups scale in with overshoot (Back easing, about 0.25 s); buttons bounce on hover/press; reward icons idle-bob; progress bars fill with a tween.



## Process (always)

1. Look at the reference images.

2. Make or update the Figma frame (use real fonts, colours and sizes above).

3. Build in Roblox to match (UIStroke, UIGradient, UICorner, UIAspectRatioConstraint, scaled sizes).

4. Screenshot the result and compare with the reference before calling it done.



## Quests drawer (2026-10-11)



[Daily and weekly quests](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md) matches the existing Figma shop style: Oswald Bold, charcoal/gold, green claims, purple Mega Pack. Left-edge arrow slides the drawer; daily/weekly tabs and scrolling objectives. TextSize191 respects its ManagedQuestTypography flag; the drawer maintains its own 16px minimum.



Related: [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md), [Menus and UI](../SMASH%20Production/Menus%20and%20UI.md)



## Hero card + HUD references (2026-10-10)

![Owner card reference](refs/owner-73.webp)

![Old hero grid](refs/owner-74.png)

![Old detail panel](refs/owner-75.png)

![Settings](refs/owner-76.png)

![Play page](refs/owner-77.png)

Figma: SmashUniverse Hero Cards 191 (https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2). Rarity colours: Common 62,132,236 / Rare 64,184,82 / Epic 152,72,226 / Legendary 240,156,34 / Mythic 214,40,34.



## Server scoreboard (2026-10-11)

[The Lineup in Figma](https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2/SmashUniverse-Hero-Cards-191?node-id=42-56): hold TAB, current-character head portraits, vanquishes and assists. Charcoal/gold and Oswald Bold; [implementation](../SMASH%20Production/Menus%20and%20UI.md).



## Slanted meter correction (2026-10-11)

Health and ultimate fills must fit their gold parallelogram frame, with darker gradients toward the bottom. Damage shows as a red trailing segment that slides down proportionally. Existing Figma HUD 191 updated; [implementation](../SMASH%20Production/Menus%20and%20UI.md).

![Owner health fill correction](refs/owner-health-fill-20261011.png)



## UI research expansion — 2026-10-14



- [UI creation and Figma curriculum](../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md): components, tokens, layouts, shaped meters, damage feedback, accessibility and gameplay review, preserving Inked Steel.

- [Reference studies R076–R100](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/Reference%20index.md): 25 detailed UI studies with local images and coordinate grids. Portfolio concepts are distinguished from shipped interfaces.

## Arena fighter research archive — 2026-10-14

- [Deep Archive production studies](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/INDEX.md): combat HUD states, response, input variation, Figma handoff and screen readability. Continue to use approved Inked Steel/Theme089 values. These are research proposals, not a replacement style.

- [Text-only SMASH Universe wordmark concept](SMASH%20Universe%20wordmark%20concept.md) — gold/silver transparent PNG for owner review.

<!-- vault-reorg-20261025 -->
## Handoff and canvas

- [UI handoff - Inked Steel](handoff/HANDOFF.md): read first when picking up the UI redesign; links the live design canvas and the `handoff/canvas` artboard sources.
- Current UI rules (no AI-look outline borders, never enlarge HUD panels, soft shadows, Theme089 chrome): [Rules at a glance](../../99%20Vault%20Administration/Rules/Rules%20at%20a%20glance.md#ui).
<!-- /vault-reorg-20261025 -->
