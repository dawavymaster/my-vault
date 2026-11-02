> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: checklist
updated: 2026-10-17
tags: [ufo-for-eggs, ui, devices, checklist]
---
# UI Device Checklist 2026-10-17 (integrator / UI checker runs this in Studio)
Code: UI devices commit (UfoUI / UfoUISound / UfoHud / UfoIndex / UfoShop). Everything below is UNVERIFIED until ticked with a screenshot in `Screenshots\`.
Setup: Install.luau in EDIT, Play, Device emulator. Open windows with `UfoWindows:SetAttribute("TestOpen", "<Name>")` (Daily, Gifts, Settings, Index, Shop, Rebirth, Wheel, UfoTier, SellPets, Offline, TutDone).
Measure real px with the `roblox-ui-checker` skill (AbsoluteSize / TextBounds), not by eye.

## Rules every device must pass
| # | Check | Pass when |
|---|---|---|
| R1 | No text under 14 px real | every visible TextLabel/Button: TextBounds.Y (or TextSize x UIScale chain) >= 14; TextScaled labels have UITextSizeConstraint.MinTextSize set (code: `U.minText`) |
| R2 | Taps >= 60 px on phones (46 px tablet/PC) | every GuiButton AbsoluteSize, or its child `TapPad`, >= 60 x 60 on phones; window X included |
| R3 | Nothing under the Roblox top bar | no HUD/window button with AbsolutePosition.Y < GuiService:GetGuiInset().Y (top-bar row buttons in UfoTopbar are allowed) |
| R4 | Nothing in the notch / rounded corners | windows fit inside U.root (CoreUISafeInsets) width; HUD in U.gui (CoreUISafeInsets) |
| R5 | Nothing under the thumbstick / jump button | no button overlaps TouchGui DynamicThumbstickFrame start area or JumpButton |
| R6 | Strokes | `grep UIStroke` live: window Outline 3 px #111111, cards/buttons 2 px #111111; no white / coloured strokes on menu pieces (text outlines excluded) |
| R7 | Window body | #3B563F at BackgroundTransparency 0.35, red X, Title Case title, 10 px padding + gaps |
| R8 | HUD in runs | left grid, right column, top row stay visible during launch / extract / escape; only the main button hides |
| R9 | Zone bar | 64 px tall at 1080p (run coder change, see report) |

## Per device
| Device (emulator) | Viewport | Expected scales (code maths) | Extra checks | Result |
|---|---|---|---|---|
| iPhone SE | 667x375 landscape | HUD 0.5-0.53, windows 0.7 (Daily/Playtime ~0.68 by height) | Daily day text >= 14 px; Settings rows; window X 60 px tap | |
| Small phone | 480x320 landscape | HUD 0.5, windows 0.7 (narrowed: Shop/Daily/Index design width cut, min 55 %) | Index tabs + window both on screen (SideL); pets panel readable | |
| Small portrait | 320x480 portrait | HUD 0.5, windows 0.7 with narrowed width (~400 design px) | pets panel >= 0.5 scale (pets coder change); no text 9-13 px left | |
| iPhone 14 | 844x390 | HUD ~0.56, windows 0.75 | notch side: window edges inside safe area | |
| iPhone 16 Pro Max | 932x430 | HUD ~0.61, windows 0.75 | same as iPhone 14 | |
| iPad | 1024x768 / 768x1024 | HUD ~0.68-0.89, windows 0.71 (not a phone: 46 px taps) | windows centred, no overlap with right column | |
| 1080p PC | 1920x1080 | HUD 1.1, windows 1.0 | header 64 px, title 40, X 44, outline 3 px; mouse hover pops only (no hover-only info) | |
| 4K PC | 3840x2160 | HUD 1.1, windows 1.2 | nothing tiny; windows not wider than the screen | |
| Gamepad (PC + controller, or emulated) | 1920x1080 | - | open a window: first button selected, white-on-black ring (not blue); D-pad stays inside the window; B closes it; HUD reachable with the Select button; TapPads never get selected | |
| Touch (any phone) | - | - | every info shown on tap or always (no hover-only tooltips) | |

## Known open items (other owners)
- Pets panel too small at 320x480 (UfoPetsPanel onFit, pets coder).
- Zone bar 34 -> 64 px, meter PERFECT tip gold frame -> #111111 (UfoRun, run coder).
- C.Short 12.3M / NaN (UfoConfig, config agent).

## Client coder rows (2026-10-17: events, luck, landing picker, mystery egg, TapPad clamp)
| Device | Size | Check | Result |
|---|---|---|---|
| iPhone SE / 480x320 | 667x375 / 480x320 | event chip sits at the bottom of the right column (not under the jump button); top event bar "Gold Rush In: 9:24" below the offline banner, text >= 14 px; Landing window: zone row scrolls sideways, cards 150x84 design (>= 60 px real taps) | UNVERIFIED |
| iPhone 14 / 16 Pro Max | 844x390 / 932x430 | luck counter "Luck x1.0" under the zone bar's left end, not covering the marker; Lucky Zone clover on its bar segment corner; pencil right of the Thrust number (>= 60 px tap via TapPad) | UNVERIFIED |
| iPad | 1024x768 | event chip in the right column (touch); Landing window centred, clover on the lucky card | UNVERIFIED |
| 1080p PC | 1920x1080 | event chip bottom-right corner 88 px; banner yellow slanted bar top-centre; Landing window header 64 / X 44; luck rings + scan cracks visible in flight | UNVERIFIED |
| Gamepad | 1920x1080 | pencil selectable; Landing window opens with the first zone card selected (white ring), D-pad stays in the row, B closes | UNVERIFIED |
| Touch (stacked pet rows) | any phone | TapPads in a UIListLayout never cross half the gap to a sibling (the ~11 px overlap at 0.5 scale is gone) | UNVERIFIED |
| Low FX phone | any | map event recolour sweeps without a hitch (<= C.EVENTS.PARTS_PER_FRAME parts / frame, default 300); luck rings 8 segments | UNVERIFIED |

## HUD + menus rebuild (HUD seat, 2026-10-17) - reference image -> element -> size
Sizes measured as fractions of the 1920x1080 TAE screenshots; ours = design px x scale (HUD 1.1 at 1080p, windows U.WIN_K 1.35 at 1080p). All rows UNVERIFIED in Studio (this seat had no Studio); the numbers are COMPUTED from the U.fit / U.winScaleFor maths.
| Ref | TAE element (1080p) | Ours (element, design -> 1080p px) |
|---|---|---|
| OVH_02/03 | left 2x2 tiles ~125 px, gaps ~18, x 16, top y 390 (36 %) | `U.root.Left` tiles 114 -> 125 px, gap 16 -> 18, brown studded plate + 3 px rim, Shop rainbow rim, labels 32 -> 35 px |
| OVH_02/03 | stats rows ~56 px, text ~50 px, Speed blue / Power orange / Money green / Friend Boost | `U.root.Money` rows 52 -> 57 px, text 46 -> 51 px gradient fill + 4 px outline: Speed / Thrust / Money / Money Boost (+ green Invite "+") |
| OVH_01/02 | right column egg (red) / paw (orange) ~92 px, wheel ~110 + "Spin (1)" + "!" | `U.root.Right` 88 -> 97 px red / orange studded plates, wheel 100 -> 110 px, "Spin (N)" 30 -> 33 px |
| OVH_01/03/25 | top-right offer ~180 x 170, rainbow 2-line title, Robux price | `U.root.Offers` 210 x 200 -> 231 x 220, rays + bobbing render, rainbow title 32 -> 35 px, lime R$ price; hidden while the product id is 0 |
| OVH_07/21 | gift tile countdown "0:46" -> green "CLAIM!" + shine | Claim tile: white countdown, green CLAIM! (0.25 s colour ease) + UIGradient glimmer every 2 s + pop |
| OVH_02 notes | Shop icon twitch | every 4-6 s: scale 1 -> 1.12 -> 1 + wobble -6/+4/0 deg, ~0.5 s eased (H.twitch) |
| OVH_21/22 | event tile "Gold 1:08" ~90 px bottom-right | `EventChip` 88 -> 97 px, dark studded plate (touch: end of the right column) |
| OVH_03 | Rebirth window 843 x 570, title bar ~80 | Rebirth 620 x 480 -> 837 x 648, header 64 -> 86, title 38 -> 51 px, X 48 -> 65 px, boxes 74 -> 100 px, buttons 240 x 64 -> 324 x 86 |
| OVH_10 | Hey! window 615 x 600 | Offline 460 x 480 -> 621 x 648 (body via U.welcomeBack - needs the plot seat's one-line call) |
| OVH_12 | Upgrades 768 x 420 | SpeedUpgrades (stands seat, 620 design) -> 837 px; yellow Robux step via U.robuxStep |
| OVH_21 | Playtime 950 x 500, cards ~270 x 360 | Gifts 700 x 404 -> 945 x 545, cards 200 x 268 -> 270 x 362 |
| OVH_22 | Weights 760 x 680 | ThrustUpgrades 820 design -> 1107 px ("a little longer", owner) |
| OVH_24/25 | Fuse / Free Reward purple | their own 760 design -> 1026 px, purple studded header via U.WINHEAD |
| all | body olive-brown see-through, 3 px black rim | U.OLIVE #3B3A24 at 0.22, U.CARD #2C2916, 3 px #111111 |

Per device (computed): iPhone SE 667x375 HUD 0.53 (tile 61 px, label 17 px, stat 25 px), Rebirth 465 x 300 @0.75 (title 28 px, scrolls); 480x320 HUD 0.50 (tile 57, label 16), Playtime @0.59 (card text >= 14 via U.minText); iPhone 14 HUD 0.56 (tile 64), windows @0.75; 16 Pro Max HUD 0.61 (tile 70); iPad 1180x820 HUD 0.68 (tile 77), windows @1.03 (Rebirth 635 px); 1080p HUD 1.10, windows @1.35; 4K HUD 2.20 (tile 251 px), windows @2.70 (was capped 1.2 = tiny). Phones: tap pads >= 60 px, the offer moves left of the right column when they would touch, the stats box stays 420 design wide for the thumbstick fit. Gamepad: tiles + offer are TextButtons (selectable), B closes windows (unchanged). All UNVERIFIED until a Studio device sweep (roblox-ui-checker).
