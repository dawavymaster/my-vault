> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 7
updated: 2026-10-16
tags: [ufo-for-eggs, reference, ui, hud, menus, throw-an-egg]
---
# Throw an Egg - every UI piece (HUD, windows, prompts) + comparison with ours
Owner order 2026-10-16: every menu, system, HUD element and GUI must match **Throw an Egg** (same menus, same places, same look, works the same). Later the same day: **Throw an Egg is the MAIN reference for everything** (map, plots, systems, menus, HUD, look, progression) - see "Other differences" at the end.
Research only (no Studio, no code). Older notes: [[references/Throw-an-Egg-Look|Throw-an-Egg-Look]] (HUD section), Throw an Egg 1to1 Reference (windows, numbers), Throw an Egg Research (95 products), [[references/Full-Game-Progression|Full-Game-Progression]], [[references/Throw-an-Egg-Map|Throw-an-Egg-Map]].

**Sources (new 2026-10-16, 480p in scratchpad, current "UPD 2" build with Halloween countdown):**
| Key | Video | Use |
|---|---|---|
| [MBT] | `xbkKsGcUkVw` MBT "Throw An Egg! Basic Overview [0 Robux]" (15:13, fresh account; frames are a 2.39:1 crop 854x358) | tutorial, Settings, Daily, Index, Playtime, Rebirth, Weights, Wheel, Trails, Upgrades, meter, flight, Pets, Growing Eggs |
| [DL] | `IigA_zy27Rw` Darklord "Throw An Egg! Codes" (5:37, 16:9) | Shop window (all sections), King Shark NPC dialog, **no codes UI shown** |
| [SL] | `t8NNj9qsa1w` Superlex "Starting Over as NOOB with OP HACKER WEIGHT" (9:43, 16:9) | full HUD 16:9, purchase prompt + toast, "You are too slow!", egg odds popup, 10/10 pets |
| also downloaded | `MAs6IhvbgMU` copibori, `rwtnqE3NfzM` Anoop (21 min), `I8dStYLPqzE` xenix (77 min) | not mined yet (backup for Fuse / Sell / leaderboards) |
Frames saved: `Reference Images\UFO for Eggs\video\TAEUI_01..32_*.jpg` (list at the end). Positions are % of a 16:9 screen measured on TAEUI_01 (SL 0:39) unless marked [crop].
**Legend:** VERIFIED = seen in a frame (video + m:ss). ESTIMATE = measured off a 480p frame (+-1.5 % position, colours +-10 %) or inferred. UNKNOWN = never seen.

---
## 1. Overall UI style rules (VERIFIED unless marked)
1. **Font:** one heavy rounded font everywhere (Fredoka One look), **not italic**. White or coloured text with a **black outline** (~2 px at 480p = ~4 px at 1080p). Numbers use the same font as words.
2. **Windows are SMALL and centred:** 25-36 % of screen width (Shop is the big one: 49 % W x 58 % H). The world behind is **blurred** (camera blur), **no black dim**, and the HUD stays visible and crisp around the window (TAEUI_05, 09, 23).
3. **Window anatomy (all windows the same):** a bright full-width **title bar** (~8 % of screen height) with a **studded / brick texture**, icon left (poking out on Shop) + title in white with black outline, left-aligned; **small red square X** with dark border at the right end of the bar; **body = olive-green / dark khaki** (#4E6A14 .. #3A4A1E ESTIMATE, slightly see-through, faint stud texture); thick dark outline (~3 px at 480p) round the window; **almost square corners** (radius ~2-4 px ESTIMATE).
4. **Title-bar colour = the window's identity:** Shop yellow->orange (#F5E909 -> #EC9C0B), Daily / Playtime / Index / Settings cyan (#15FEFA top, ESTIMATE), Upgrades blue (#0EC8F8), Weights yellow (#FCE80B), Trails green (#10FF09), Rebirth purple. ESTIMATE hex from pixels.
5. **Buttons:** flat bright fills with a darker outline, small radius, text white with black stroke. **Green #55FF08 = Claim / buy with cash ($ price)**; **grey #A4A4A2 = Locked / Claimed**; **rainbow gradient = Robux** price or premium (Skip, R$ on weights, Throw button, MEGA DEAL); **gold/yellow = best-value Robux (x10)**; orange = Grow All; red = Unequip / X; purple = "Gift(soon)".
6. **Cards:** dark tiles inside the olive body, item art big in the middle, name top (white), effect line in yellow/orange ("+4 Power/s", "+8% Walk Speed"), price buttons at the bottom. Long lists = **horizontal scroll** with a yellow scroll handle under the cards (Weights, Trails, Daily, Playtime) - not a vertical grid. Shop + Index are the only vertical lists.
7. **Rarity colours in text:** Common white/grey, Uncommon green, Rare cyan-blue, Epic magenta, Legendary orange, Mythic red, Divine/Prismatic gradient (TAEUI_04, 30).
8. **Messages:** 3 kinds - (a) **bottom-centre tutorial line** (white, black outline, no box); (b) **top-centre feed lines** under the offline banner (green = success "+1 Speed Upgraded!", "Limited Qilin purchased!", red = fail "You are too slow!") stacked, small (TAEUI_14, 28, 29); (c) **big outlined pop words** above the avatar ("PERFECT!", "Excellent", "TUTORIAL COMPLETE!!!", "NEW RECORD!").
9. **Badges:** red rounded square with white "!" on the top-right corner of a tile (Index, Rebirth, Spin) (TAEUI_01).
10. **Open/close animation, sounds:** UNKNOWN (1 fps frames; videos have music/voice). Assume a quick pop-in (ESTIMATE).

## 2. HUD (lobby, after the tutorial) - TAEUI_01
```
 [R][=][chat][mic] [lock][gear][31][UPD 2]                                   [offer: X2 SPEED / PRO PACK / LIMITED egg R$]
                     "You make $4.4M Offline A Day!"   (top-centre, only near your pen)
                     green / red feed lines under it                          
 [Shop ][Index!]                                                                    [Egg ]
 [Rebirth!][CLAIM!/0:30]                                                            [Paw ]
 Slow Mode                                                                          [Wheel!]
 [(o)======]                                                                        Spin (1) / 23h 57m
 Speed: 24
 Power: 37 [+]                    "tutorial line"
 Money: $89.1k                       [X UNEQUIP][1 weight][2 item]
 [+] Friend Boost +0%
```
| Element | Position (x / y % of screen) | Look + what it does | Source |
|---|---|---|---|
| Roblox top bar extras | y 2-6 %, right of Roblox buttons: padlock (purpose UNKNOWN), **gear = Settings**, **calendar "31" = Daily**, **"UPD 2" dark pill with megaphone** (update info, opened window UNKNOWN) | round dark Roblox-style buttons | VERIFIED SL 0:39, DL 1:56 |
| Offline banner | centre, y 9-12 % | "You make $X Offline A Day!" white, black outline, no box; shown while near your pen | VERIFIED |
| Feed lines | centre, y 14-18 % | green success / red fail, small, fade | VERIFIED SL 0:05, 0:59 |
| Rotating offer | x 87-97 %, y 10-25 % | item art + title ("X2 SPEED (3 MINUTES)", "PRO PACK 5X VALUE!!!", "UNDERWATER EGG LIMITED") + green R$ price; tap = purchase prompt | VERIFIED |
| Left 2x2 grid | Shop x 1-7.5 %, Index x 8.5-15 %; row 1 y 37-50 %, row 2 y 51-63 %; tile ~6.7 % W | square **picture icons** (pink gift box Shop, blue book Index, red/white ball Rebirth, green gift CLAIM!) with the label written over the bottom of the icon; no button plate; CLAIM! turns into a countdown "0:30" until the next playtime gift | VERIFIED |
| Slow Mode | label y 68-70 %, pill toggle x 1.5-14 %, y 71-77 % | red ball knob left = off (green track), slows the throw meter | VERIFIED (effect ESTIMATE) |
| Stats block | x 1-19 %: Speed y 79-83 %, Power 84-88 %, Money 89-94 %, Friend Boost 95-98 % | icon + "Speed: 24" one line each; Speed cyan #43DAF3 (blue shoe), Power orange-gold #D99615 (arm) + small green "+" button (opens Weights? UNKNOWN), Money lime #A9FF1C (cash stack), Friend Boost white with green "+" (invite) | VERIFIED |
| Right column | x 93-98 %: Egg y 34-43 %, Paw y 44-52 %, Wheel y 54-63 % + "Spin (1)" / timer y 63-66 % | picture icons, no plate; Egg = Growing Eggs panel, Paw = Pets panel, Wheel = Spin wheel; red "!" on Wheel when a spin is free | VERIFIED |
| Hotbar | centre x 46-54 %, y 93-99 % | red X "UNEQUIP" slot + numbered dark slots (weights, eggs); click slot / number key = hold it | VERIFIED |
| Tutorial line | centre, y 86-90 % | white text, black outline, no box (e.g. "Go to the throw zone!", "Earn cash: $6 / $15", "Hold your weight to get stronger! 10 / 30 Power") | VERIFIED MBT 0:26-1:50 |
| Event timers | bottom-right corner | "Gold 6:29", "2x Hatch 8:45" icons | VERIFIED (older note) |
| During the tutorial | left grid, Slow Mode, wheel and offer are **hidden**; only stats, Egg, Paw, hotbar, tutorial line | VERIFIED MBT 0:26-1:50 (TAEUI_02) |
| During throw / flight / run back | **the whole lobby HUD stays** (left grid, stats, right column); the zone bar + "Luck xN" are added on top | VERIFIED MBT 4:36-4:50 |

## 3. Run HUD (throw -> flight -> landing -> run back)
| Piece | Position | Look / behaviour | Source |
|---|---|---|---|
| Throw button | centre x 42-58 %, y ~72-80 % (ESTIMATE from crop) | appears when standing in the sand "Safe Zone/Throw Zone"; **rainbow gradient**, stud texture, white "Throw" black outline, dark border | VERIFIED MBT 4:29 (TAEUI_15) |
| Throw meter | right, x 78-82 %, y ~22-77 % [crop] | vertical bar, **5 equal segments**, black dividers, grey empty; the fill rises and falls; whole fill colour shifts red->orange->yellow->green with height; "Tap to Throw!" under it; tip "Press anywhere to set your throw power!" | VERIFIED MBT 4:30 (TAEUI_16) |
| Rating | over the avatar | "PERFECT!" (pink/purple outline), "Excellent" | VERIFIED MBT 4:32 (TAEUI_17) |
| Zone bar | top, x 19-81 %, y 7-14 % | black rounded frame, 13 coloured labelled segments (PLAINS ... PREHISTORIC), avatar headshot marks the egg | VERIFIED (TAEUI_18) |
| Luck | under the bar's left end | "Luck x1.4" white outline, rises in flight | VERIFIED |
| Steer hint (NEW in UPD 2) | bottom-centre y ~83 % | dark translucent pill "A / D to steer the egg left and right!" | VERIFIED MBT 4:36 |
| Distance | bottom-centre y ~90-93 % | "NEW BEST!" small orange over the metres ("189m") | VERIFIED |
| Landing | centre | "<Rarity> Egg" in rarity colour + "1.18x" yellow over the egg; "NEW RECORD!" orange big at y ~80 %; "was 65m / 311m" under it | VERIFIED MBT 4:39 (TAEUI_19) |
| Tsunami tag | top-right under the bar | emoji face + speed word ("Normal", "Fast", "Very Fast", "Extra Fast") | VERIFIED MBT 4:46 (TAEUI_20) |
| Run back | no extra HUD: the egg + name/size billboard over your head, tip "Escape the Tsunami!" (tutorial) | VERIFIED |
| Caught | **red feed line "You are too slow!"** top-centre (small, not a big banner), you appear at your pen, egg gone | VERIFIED SL 2:57 (TAEUI_29) |
| Safe | no banner: back on the sand = safe, egg goes to the hotbar; tip "Equip your egg and click your plot to place it!" | VERIFIED MBT 1:00 |

## 4. Every window / panel
| Window | How to open | Layout + content | Buttons -> effect | Source / frame |
|---|---|---|---|---|
| **Shop** | HUD Shop tile | big centred (49 % x 58 %), yellow->orange stud title bar, pink gift icon poking out, "SHOP", purple **Gift(soon)**, red X; ONE vertical scroll of colourful banner cards with section headers ("Exclusives", "Gamepasses", "Booster Packs", "Money"): Server Luck 1x > 2x (15 min) R$99; Underwater Egg LIMITED with odds + $/s of each pet, x1 R$149 / x3 R$399 / x10 R$1099 (gold); Qilin "711 Remaining!" R$549; Shark R$349; King Shark; Hacker Weight R$329; VIP Rank R$199; 2x Cash / 2x Strength / Better Egg Luck R$149/149/449; BIG BUNDLE -16% OFF R$799; Starter Pack R$19, Pro Pack R$99; Tiny..MEGA cash packs (R$9..499) | green R$ button = Roblox purchase prompt; afterwards green feed "Limited Qilin purchased! Only 664 left!" | VERIFIED DL 1:56-2:11 (TAEUI_23-27), SL 0:05 (28) |
| **Index** | HUD Index tile | small cyan title "Index: Normal" + X; **tab column OUTSIDE the window on the left** (Normal / Gold / Diamond / Ruby / Toxic / Rainbow / Inverted ...), each tab its colour; 3-column grid of cards: name (or "???"), silhouette, "Normal / Common" lines, green "$500" claim chip on found ones; footer "Collect 25 Normal Animals For +25% Money Boost!" + progress bar "1/25 Collected"; **green "CLAIM ALL: $500" button below the window** | chip / Claim All = cash | VERIFIED MBT 1:59 (TAEUI_07) |
| **Rebirth** | HUD Rebirth tile | purple title "Rebirth" (+ a "4x SPEED!" event strip); **Before -> After** green boxes: cash x1 -> x1.5, power x1 -> x1.25; "Rebirth resets your money and strength!"; orange progress bar "Power 84 / 1k"; green **Rebirth** + rainbow **Skip R$129** | rebirth when bar full | VERIFIED MBT 2:08 (TAEUI_09) |
| **Daily** | top-bar calendar "31" (auto-opens on join) | cyan title "31 Daily" + X; horizontal scroll of day cards: "Ready!" / "Locked" header, art (Mystery Egg, Diamond Tiger, Flying Egg, +$...), green Claim / grey Locked; footer "A daily reward is ready to claim!" | Claim | VERIFIED MBT 1:42 (TAEUI_05) |
| **Playtime** | HUD CLAIM! tile (shows countdown) | cyan title "Playtime" + green **Skip All** (R$) + X; horizontal cards: Claimed / timer ("19s", "3m 19s"), reward art ($500, purple pet $8/s, $2K ...), grey Claimed / Locked, green Claim when ready; footer "Next reward: 19s" | Claim, Skip All = Robux | VERIFIED MBT 2:04 (TAEUI_08) |
| **Spin wheel** | HUD wheel | **no window**: a floating 6-8 slice wheel (cash $1k/$5k/$10k/$15k, +2 Spins, pets with %), red X top-right, pointer on top; 3 buttons under: blue "R$19 +3 Spins", green timer "23h 59m 59s" (free spin), rainbow "MEGA DEAL R$89 +9 Spins"; result feed "You got $5k cash!" | spin / buy | VERIFIED MBT 3:26 (TAEUI_12) |
| **Weights** | world: **Weights stall** ring | yellow stud title + X; horizontal cards (Small/Big per theme): name, weight art, "+4 Power/s" orange, rainbow R$ + green $ price, EQUIPPED state; yellow scroll handle | buy -> weight goes to the hotbar; hold it = +Power/s | VERIFIED MBT 2:50 (TAEUI_11) |
| **Trails** | world: Trails stall ring | green stud title + X; horizontal cards "Mint Trail", trail art, "+8% Walk Speed", green "$12k" | buy / equip | VERIFIED MBT 4:04 (TAEUI_13) |
| **Upgrades** (Speed) | world: Speed Upgrade stall ring | blue stud title "Upgrades" + X; one row: blue shoe, "+1 Speed", level "2 > 3", green "$78" + rainbow "R$19"; each buy = green feed "+1 Speed Upgraded!" (spam-click) | buy | VERIFIED MBT 4:12 (TAEUI_14) |
| **Pets** (Active) | HUD Paw | **side panel**, right-middle (x 67-92 %), no title bar: header "3/5 Active" + green "+2 EQUIP [$1k]"; rows: pet icon, name, "$68/s", red Unequip; green "Equip Best" under the panel; red ">" tab on its left edge flips to Growing Eggs | equip / unequip / buy slots | VERIFIED MBT 5:02 (TAEUI_21) |
| **Growing Eggs** | HUD Egg (same panel) | same panel look as Pets: **khaki stud header strip, grey-blue stud body**, x 59-92 %, y 22-78 %; header "Growing Eggs" + orange **Grow All** (R$); rows: egg icon, green timer bar "1m 12s", green play (skip) button; pen full = red feed "Your pen is full of eggs! Upgrade your pen." | skip | VERIFIED MBT 5:04 (TAEUI_22), SL 6:51 (32) |
| **Settings** | top-bar gear | cyan title + gear icon + X, narrow (24 % W); sections "General": Music + Sound Effects sliders (green knob); "Other": Show VFX, Show Others Animals, Show Your Animals - green **On** buttons; then **auto-sell**: "Thrown eggs of the rarities switched on are sold the moment you get them. Mutated eggs and 100x+ bigger eggs are always kept." Common / Uncommon / Rare / Epic / Legendary Eggs (rarity-coloured names) with red **Off** buttons | toggles | VERIFIED MBT 0:27-0:31 (TAEUI_03, 04) |
| Tutorial complete | automatic | "TUTORIAL COMPLETE!!!" big pop + reward (Mystery Egg) "HERE'S YOUR REWARD!" CLAIM | claim | VERIFIED MBT 1:52 (TAEUI_06) |
| Egg odds popup | hover / stand by a mystery egg on the plot | dark translucent box: Common 40 % / Uncommon 30 / Rare 20 / Epic 8 / Legendary 1.99 / Mythic ??? in rarity colours | - | VERIFIED SL 3:21 (TAEUI_30) |
| NPC dialog (King Shark event) | walk to the King Shark pedestal | bottom-centre navy speech box with portrait + name tag ("KING SHARK", gold) + text "Feed me a Dog of Common rarity!"; right column of 5 numbered coloured option bars (What are you? / Show me Eggs Info / Take this Animal! / Wanna be friends? / Nevermind) | options | VERIFIED DL 0:22 (TAEUI_31) |
| Sell | world Sell stall | numbered dialog: 1 Sell equipped / 2 Sell your inventory / 3 Sell all eggs / 4 Never mind | - | VERIFIED older (UJI_0489) |
| Fuse Machine | world station "Fuse Machine 0/3" | select 3 same pets -> fuse | - | VERIFIED older (RTP_0154), window layout UNKNOWN |
| Purchase prompt | any R$ button | Roblox's own prompt; "Purchase completed" native dialog; then green feed line | - | VERIFIED SL 0:05 (TAEUI_28) |
| Join Event | world Halloween board "[E] Join Event" | Roblox native Experience Event card (Notify Me) | - | VERIFIED MBT 2:27 (TAEUI_10) |
| Leaderboards | world stone boards (Top Rebirths, Robux Spent, Time Played, Most Money) | grey slabs with ranked names | - | VERIFIED older, MBT 10:15 |
| Mailbox | world, at each pen gate "[E] Mailbox - Give Feedback!" | feedback | - | VERIFIED |
| Codes | - | **none seen** even in a "codes" video (DL) | - | UNKNOWN (likely no codes UI) |
| Quests | - | **none** in any frame | - | VERIFIED absent (7 videos) |
| UPD 2 window | top-bar pill | never opened on camera | - | UNKNOWN |

---
## 5. Comparison - their element | ours now | change to match | file
Ours read 2026-10-16 from code + `Screenshots\V2_hud_pc`, `V5_index`, `V5_growing_eggs`, `V5_escape_zone5_guardian`. Ranked by how much a player notices.
| # | Theirs | Ours now | Change to match (concrete) | File |
|---|---|---|---|---|
| 1 | Windows small (25-36 % W), blurred world, no dim, HUD stays visible | big windows (840x620 etc.), 50 % black dim over everything | per-window sizes ~ 0.3 x screen W (Shop 0.49); replace `dim` with a `BlurEffect` (Size ~12) parented to `workspace.CurrentCamera` (not Lighting - owner rule), toggled with the window; drop the black dim | UfoUI.luau (`U.window`, `dim`, `U.syncDim`) |
| 2 | Title bar colour per window, stud texture, olive-green body, square corners, small red X | one magenta/blue gradient bar 80 px, dark grey body #2E303A | add a stud ImageLabel (U.STUDS) tiled over the bar; body colour ~#4E6A14 at 0.15 transparency + faint studs; X 40 px; headCol per window: Shop yellow->orange, Index/Daily/Playtime/Settings cyan, Upgrades blue, Weights(UFO) yellow, Trails green, Rebirth purple | UfoUI.luau `U.window`; callers in UfoShop/UfoIndex/UfoHud/UfoTrain/UfoPlot |
| 3 | Left 2x2 picture tiles: Shop, Index / Rebirth, CLAIM! (playtime countdown) | one wide "Index" pill (+ Store/Items/Settings pills when features on) | 2x2 grid of square picture icons (label over the icon, no plate), order Shop, Index, Rebirth, CLAIM!; CLAIM shows the next gift countdown; Settings leaves the column (goes to top bar) | UfoHud.luau `H.leftTile` + left holder; UfoIndex, UfoShop |
| 4 | Stats: 4 lines "Speed: 24 / Power: 0 / Money: $0 / Friend Boost +0%", coloured, non-italic | 2 lines, heavy italic Gotham: "100 (Range 1.2K m)" + "$0" | 4 rows: "Thrust: N" (cyan), "Speed: N" (flight speed, or keep 3 rows), "Money: $N" lime #A9FF1C, "Friend Boost +0%"; FredokaOne not italic, label + colon; move Range into the run HUD | UfoHud.luau statRow / drawStats |
| 5 | Daily = top-bar "31" calendar, 31 days, horizontal day cards, auto-opens | 7-day grid + slot-roll, Rewards feature OFF | 31-day horizontal strip (Ready! / Locked / Claim), no slot-roll; turn on with Features.Rewards | UfoHud.luau Daily; UfoRewardsServer; UfoConfig C.Daily |
| 6 | Playtime window from CLAIM! tile, horizontal cards, Skip All R$, "Next reward: 19s" | "Free Gifts" grid from a top-bar purple gift | rename "Playtime", open from the CLAIM! tile, horizontal cards, footer "Next reward", Skip All (Robux, Phase 8) | UfoHud.luau Gifts |
| 7 | Pets = right side panel next to Paw ("3/5 Active", "+2 EQUIP [$1k]", Unequip, Equip Best) with ">" to Growing Eggs | full "PETS" window; Growing Eggs = small panel on the LEFT | one right-side panel (x 67-92 %) with two pages: Active pets / Growing Eggs ("Grow All", timer bars); Egg tile opens page 2, Paw page 1; remove the left Growing panel | UfoPlot.luau (Pets window, Growing panel), UfoHud right column |
| 8 | Spin wheel tile (right) + floating wheel, free spin / 24 h | none | add Wheel: right tile under Paw with "Spin (1)" / timer, floating wheel + 3 buttons; server rolls | new client + server plug-in (e.g. UfoWheel.luau / UfoRewardsServer) |
| 9 | Rebirth tile + Before/After window, progress bar "Power 84 / 1k" | none | add Rebirth: needs Thrust N, resets cash + Thrust upgrades, x cash / x thrust multipliers, Skip R$ | new UfoRebirth / UfoTrainServer, UfoConfig C.REBIRTH |
| 10 | Throw meter: 5 equal segments, fill rises/falls, whole fill red->green, "Tap to Throw!" | labelled colour bands + moving indicator line, 7 % wide at x 90 % | 5 segments, oscillating fill whose colour lerps red->green by height, no band labels, "Tap to Launch!" under it; keep the server band logic | UfoRun.luau onTiming (~l.322-410) |
| 11 | Shop: big yellow-orange window, one vertical list of banner cards, Gift(soon) | "Store" 1180x810 BvB tabs, Feature OFF | one vertical scroll: Exclusives (server luck, limited egg x1/x3/x10 with odds), limited pets, passes, boosters, bundle, packs, cash packs; Gift button | UfoShop.luau |
| 12 | Settings: gear in top bar; Music/SFX sliders, Show VFX / Others' animals / Your animals, **auto-sell eggs by rarity** | gear pill in the left column; Music, Sounds, Quick Boarding, Screen Shake, Low Effects | gear back to the top bar (between padlock and calendar spot); add "Show Others' Animals", auto-sell rarity toggles (server F.SETTINGS whitelist); green On / red Off buttons | UfoHud.luau Settings + H.topButton; UfoServer F.SETTINGS |
| 13 | Tutorial: bottom-centre white line, white floor chevrons, left grid hidden until "TUTORIAL COMPLETE!!!" + reward | objective top-centre on a dark band + red floor arrows (SAE) | move the objective to bottom-centre y 86-90 %, no band; hide the left grid + wheel + offer until Tut done; floor arrows white chevrons | UfoClient.luau objective (~l.111-230), UfoWorldBuilder chevrons |
| 14 | Caught = small red feed line "You are too slow!" top-centre, then at pen | big centred announce "You are too slow!" + "EGG LOST" + a toast hint | use the feed line (top-centre y 14-18 %, red), drop "EGG LOST" banner; keep it quiet like theirs | UfoRun.luau onFailed (~l.805-835), UfoUI toast |
| 15 | Feed lines top-centre (green success / red fail) | toasts bottom-centre (y 1 - 230 px) or inside the open window | toasts go top-centre under the offline banner, stacked, green / red by kind | UfoUI.luau `U.toast` |
| 16 | Main action = world (stand in Safe Zone -> rainbow "Throw" button bottom-centre) | contextual main button bottom-centre (LAUNCH UFO green / PLACE EGG yellow / STOP TRAINING red) | keep one main button but only in the sand launch zone: rainbow gradient + stud texture "LAUNCH"; placing eggs = click your plot (hotbar egg) like theirs | UfoHud.luau mainBtn; UfoRun.luau; UfoPlot.luau PlaceEgg |
| 17 | Right column picture icons (egg / paw / wheel), "!" badges | red/orange/purple plated tiles with count pills ("2", "0/4") | drop the plates (icon art only, 6 % W), red "!" badge style; keep the count only as "3/5" inside the Pets panel | UfoHud.luau `H.rightTile` |
| 18 | Index: tab column outside left, 3-col grid, "Collect 25 For +25% Money Boost", CLAIM ALL under the window | INDEX window, zone tabs on top, 4-col grid, Claim per card, Claim All top-right | tabs as a vertical column outside the left edge (zones), 3 columns, collection bar + boost goal, Claim All button under the window | UfoIndex.luau |
| 19 | Upgrades / Weights / Trails = small windows from world stall rings, horizontal cards, $ + R$ buttons | upgrade boards in the world (tap board) + "UFOS" tier window from a right tile | each station = floor ring + small window (Upgrades blue: "+1 Flight Speed 2 > 3 $78"; UFOs yellow cards "+N Thrust/s"); remove the UFO right tile | UfoTrain.luau, UfoPlot.luau boards, UfoWorldBuilder |
| 20 | Offline banner white "You make $X Offline A Day!" | green "You earn $33.6K offline! (up to 2h 0m)" | white text, black outline, their wording | UfoPlot.luau Offline |
| 21 | Rotating offer top-right | none (Shop off) | offer slot x 87-97 %, y 10-25 % cycling Starter / Pro / X2 Speed (Phase 8) | UfoShop.luau |
| 22 | Hotbar with Unequip + numbered slots (egg, weight) | Roblox backpack unused; eggs counted on tiles | (optional) small hotbar: Unequip + carried eggs; only if we keep "click plot to place" | UfoPlot.luau |
| 23 | Escape HUD = zone bar + small tsunami speed tag; no big banner | zone bar + red "ESCAPE!!" banner + "SAFE IN 3,182 m" + guardian SAFE/CLOSE/DANGER panel | keep zone bar; replace banner with a small chaser tag under the bar's right end (guardian name + "Fast"); keep "Safe in N m" small bottom-centre like their distance line | UfoEscape.luau, UfoRun.luau |
| 24 | Quests panel | none in TAE | keep Quests OFF (Features.Quests false) | UfoConfig C.Features |

---
## 6. Other differences (owner: Throw an Egg = main reference for everything)
| Area | Throw an Egg | Ours now | Copy for the next round |
|---|---|---|---|
| Plots / pens | 5 pens in ONE row at the back of the hub, each a **fixed fenced rectangle** (~40 x 34 EST), gate faces the lane; at the gate: navy "Upgrade Pen Level 1 > Level 2 $1k" board, yellow "EQUIP BEST ANIMALS!" pad, orange mailbox; pen upgrades = more active slots, the fence does not grow | SAE growing pen (1 cell -> 9 cells of 24), "Unlock $X" boards on locked cells | fixed rectangle pen per player, gate board + Equip Best pad + mailbox; Upgrade Pen raises active slots ("+2 EQUIP" in the Pets panel); drop the cell-unlock boards |
| Hub between pens and lane | open lime field, then a row of market stalls (striped awnings, animal shopkeepers, glowing floor ring with the name): Speed Upgrade, Sell, FREE REWARDS chest, Fuse Machine, Weights, Trails; limited pet pedestal (Qilin 711/1000), King Shark event NPC, NEW UPDATE countdown board, leaderboards, then the sand Safe Zone across the lane mouth | launch area + sand band; boards at each pen | add the stall row with floor rings that open the windows above (Upgrades, Sell, UFOs(=Weights), Trails, Free Rewards, Fuse) |
| Training | buy a **weight** (Weights stall), hold it in the hotbar = +Power per second anywhere; tutorial "Hold your weight to get stronger! 10/30 Power" | stand on a thruster pad (SAE treadmill) | equip a "thruster" item from the UFO stall and train while holding it (Power/s), or keep the pad but show "+N" pops the same way |
| Walk / flight speed | Upgrades stall "+1 Speed" ladder (~x1.25 cost per level) + Trails (+5 % .. +30 % walk speed) | flight speed via upgrades boards | Upgrades window + Trails window copy |
| Rebirth | HUD tile; need Power 1k, 2k, 4k ... (x2); cash x1 -> x1.5 -> x2 ..., power x1.25 steps; resets money, strength, weights; Skip R$ | none | add (see table #9) |
| Wheel | 1 free spin / 24 h, +3 / +9 spin products, cash scales with progress, pets | none | add (#8) |
| Daily | 31 days (egg, pet, flying egg, cash) | 7 days (OFF) | 31 days (#5) |
| Playtime | ~10 timed gifts up to ~2 h, Skip All | gifts (OFF) | (#6) |
| Index | per mutation tab, cash chip per species, "Collect 25 -> +25 % money" | per zone tab, claim cash + Thrust | add the collection-goal boost; tabs = mutation (Normal/Gold/Diamond...) once we have mutations, zones meanwhile |
| Fuse | Fuse Machine 0/3 (3 same pets -> better) | none | backlog (IDEAS_BACKLOG) until owner OK |
| Sell | Sell stall dialog (equipped / inventory / all eggs) + Settings auto-sell by rarity | SELL PETS window + Sell one | stall + numbered dialog + auto-sell toggles |
| Events | server-wide Gold / Toxic / Ruby / Rainbow mutation events with timers, "4x SPEED!" strips, King Shark limited NPC, server luck products, Halloween update board | none | later phase: one mutation event loop + timer icon bottom-right |
| Eggs | landing rolls a rarity egg by distance luck (Luck ~ 2^(m/340)) + size multiplier; eggs grow on the plot with timers (Common seconds .. hours) | zone-fixed eggs at landing sites | keep our zone eggs, show the Luck counter + size multiplier |
| Progression flow | throw -> egg -> hatch -> cash -> weights (Power) -> farther throws -> speed upgrades to run back -> rebirth (x multipliers) -> repeat; tutorial teaches throw, place, hatch, buy weight, then TUTORIAL COMPLETE + Mystery Egg | train Thrust -> launch -> extract -> escape -> place -> hatch -> upgrade | same shape; our gaps are Rebirth, Wheel, 31-day Daily, Playtime, Trails, stall windows |

## Frames (TAEUI_*.jpg in `Reference Images\UFO for Eggs\video\`)
01 hud_full_16x9 (SL 0:39) - 02 hud_tutorial_left_hidden (MBT 0:26) - 03 settings_audio_vfx (MBT 0:28) - 04 settings_autosell_eggs (MBT 0:30) - 05 daily_31day (MBT 1:42) - 06 tutorial_complete (MBT 1:52) - 07 index_normal_tabs (MBT 1:59) - 08 playtime_gifts (MBT 2:04) - 09 rebirth_before_after (MBT 2:08) - 10 join_event_prompt (MBT 2:27) - 11 weights_shop (MBT 2:50) - 12 spin_wheel (MBT 3:26) - 13 trails_shop (MBT 4:04) - 14 upgrades_speed (MBT 4:12) - 15 throw_button (MBT 4:29) - 16 throw_meter (MBT 4:30) - 17 perfect_rating (MBT 4:32) - 18 flight_zonebar_steer_hint (MBT 4:36) - 19 landing_new_record (MBT 4:39) - 20 tsunami_fast_tag (MBT 4:46) - 21 pets_active_panel (MBT 5:02) - 22 growing_eggs_panel (MBT 5:04) - 23 shop_window_hud (DL 1:56) - 24 shop_exclusives_zoom (DL 1:58) - 25 shop_bundle (DL 2:07) - 26 shop_booster_packs (DL 2:09) - 27 shop_cash_packs (DL 2:11) - 28 purchase_prompt_top_toast (SL 0:15) - 29 caught_too_slow (SL 2:57) - 30 egg_odds_popup (SL 3:21) - 31 npc_dialog_king_shark (DL 0:22) - 32 pen_full_growing_eggs (SL 6:51).
Times VERIFIED to +-1 s (1 fps extraction; MBT sheet times were 2-10 s off, these are from per-second frames).
