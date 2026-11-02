> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 2
area: C (client UI, now including UfoHud.luau after the U6 single-layout rework)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R2 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs` (HEAD 05ab431; the working tree differs only in UfoRun.luau, which is area A).
Read first: `Bug Hunt R1 Verified.md`, `02 COMMON RULES.md`, `32 BUG HUNTER.md`, `03 BUG HUNT.md`. Diffs read: 7b67d0a (U6), a46aa06 (G4 client fixes), fbbd9c9 (G6), f238072, 05ab431.

**Label for every row: UNVERIFIED (code read only, with hand-worked pixel maths).** The Studio lock was not taken. Roblox text widths below are estimates (FredokaOne is about 0.5 em per character).

**Files read in full:** UfoHud (1953 lines), UfoUI, UfoUIWindow, UfoClient, UfoIndex (footer + tabs), UfoStands, UfoTrain, UfoVip, UfoHelperUI, UfoHelperClient, UfoNotify, UfoInventory, UfoRebirth, UfoVisClient, UfoWheel (build part). Skimmed or diffed: UfoShop, UfoPetsPanel, UfoPlace, UfoSocial, UfoLabelFade, UfoUISound.

## Result: 0 HIGH, 1 MED, 5 LOW

No nil index, no error path, no stuck state and no owner removal found in the new code. The one MED is a text overflow that the G6 footer change introduced.

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| C2-1 | MED | UfoIndex.luau:326-327 (with UfoUI.luau:1447-1460 and UfoIndex.luau:193-194) | Own any found-but-unclaimed Index pet so `IndexReady > 0` and CLAIM ALL shows. Open Index on a phone (480x320, or iPhone 14 landscape 844x390). The goal line is "Collect 10 Normal Animals For +5% Cash Boost!" (about 46 characters), or "+5% Cash Boost active! (Normal Index done)" (42). | G6 moved CLAIM ALL into the footer and narrowed `goalL` to `(1, -200)` design px. At the window scale 0.63 (480x320) that box is about 211 px wide, at 0.7 (844x390) about 235 px. `goalL` is TextScaled and `bump` forces `MinTextSize = U.MINPX = 14` real px, so the text cannot shrink below 14 px. At 14 px it needs about 320-350 px. It centres and spills about 50-60 px each side: the right end sits under the CLAIM ALL button (z 6 over text z 5), the left end under the Index tab tiles (tabs z 3 beat the body in Sibling ZIndex mode). The goal line is cut mid-word exactly while a claim is waiting, which is the common case for an active player. Before G6 the label had the whole 536 design px and just fit. | Medium (the geometry is certain, the exact text width is estimated) |
| C2-2 | LOW | UfoUI.luau:1133-1138 | Play a long session. Every distinct toast text adds a key (for example "Need $1.2K more!", item names, player names). | `toastSeen` is never pruned. It grows slowly for the whole session and keeps old strings alive. R1 row C6, still open. Tiny, but it never stops growing. | High (impact low) |
| C2-3 | LOW | UfoUI.luau:683-689 (`U.price`) | A `GetProductInfoAsync` call fails or is throttled (many calls fire at once, see next line) the first time a price is read. | `livePrice[k] = false` is set before the call and is never reset on failure, so `U.price` returns the config `Price` for the rest of the session. The shown number is then the config one, not Roblox's live one (the buy prompt still shows the real price). Since 7b67d0a the HUD offer chip calls `U.valueTag` once per second, and `valueTag` calls `U.price` for every ready product (about 80 rows). The first draw therefore fires about 80 `GetProductInfoAsync` calls in one frame when the first Starter / Pro chip goes live (it used to happen only when the Shop's Booster tab opened). Whether Roblox throttles that burst is ASSUMED. | Low-medium |
| C2-4 | LOW | UfoHud.luau:1279-1280 (and UfoHud.luau:1109-1121) | Keep the Playtime window (or Daily) open, then press and hold a card's Claim button while any State push arrives. The push is change-driven, so any pet, egg, cash-boost or deadline change qualifies. | `U.onState` calls `U.redraw("Gifts")` / `U.redraw("Daily")` on every State, which destroys and rebuilds every card. The held button is destroyed before `InputEnded`, so `tapConnect` never fires and the tap is lost. The kid taps again. Rare (needs a push inside the 0.1-0.2 s press), but nothing limits the rebuild to real changes. | Medium |
| C2-5 | LOW | UfoHud.luau:630-649 and 859-909 (money rows vs Main button) | 480x320 only (HUD scale 0.42, root about 242 px tall). Have a Money value such as "Money: $12.3K" plus an income tag "+$1.2K/s". | The Cash row is about 36-214 px wide. The Launch button (240 design = 101 px) sits at x 190-291, y 178-213, and the Cash row is at y 186-208. The tag overlaps the left edge of the button by about 20 px. On 667x375 and wider the Main button is further right and nothing overlaps. Cosmetic, floor device only. | Low-medium (text widths estimated) |
| C2-6 | LOW | UfoClient.luau:41 and 186 (R1 row C5, still open) | A plug-in's `require(m)(U, H)` yields during join. | `U.StateRE.OnClientEvent` and the `Fxs` handler connect after the plug-in loop. Remote events fired before that are dropped, so the first State can be missed until the next change-driven push. I could not confirm whether Roblox queues them. No plug-in at HEAD yields at top level that I could find, so this is theoretical today. | Low |

## Owner removals (nothing crept back)

| Removal | Result |
|---|---|
| Quests | Window, top-bar button, badge and `U.WINHEAD` / `U.WINW` rows gone from client files. `U.REMOVED_WINDOWS` refuses the name, and `local/removed_windows_lint.luau` is wired into check.ps1. Only server handlers (`ClaimQuest`, `F.OPENED`) and the HUD header comment still name it. |
| Mails | Window, `T.counts().Mails` and the admin form are gone from UfoSocial. Server `ClaimMail` and the `F.OPENED` entry remain (server only, no client route). |
| Pencil | `ICON_ALIAS.Pencil = "UFO"`. `UfoRun.luau:2054` still passes `U.img("Pencil")` for the Landing window and gets the UFO icon. No landing pencil next to Thrust (UfoHud:1887 note only). |
| Money Boost row | Not present. The stat rows are Flight, Thrust, Cash and Friend Boost (UfoHud:615). |
| Next-event timer | `showNext = false` is hard-coded (UfoHud:1705), so `nextL` never shows and `E.place` is not called from it. |
| Podium | `UfoRunPodium` is still wired in UfoRunServer:688 but finds no `World.Leaderboards.Podium` (removed in the builder) and does nothing. |
| UFO under-glow, overhead egg text | UfoHud has neither. Run-side items (EggTag only during the count-up, CarryTag disabled) belong to area A. |
| Wheel lights | `WH.bulbs = {}` (UfoWheel:82), so the chase loop is a no-op. |

## Checked and clean (the next round can skip these)

- **U6 layout maths (single UIScale), worked by hand at 480x320 (s = 0.42, HUD root about 242 px).**
  - Left 2x2 grid: 4 tiles, colH 280 design = 118 px, the band is 120 px, so no shrink.
  - Right column: 478 design = 200 px, centred, inside the root.
  - Money block: 4 rows (226 design = 95 px), above the bottom edge.
  - Event chip: left of the right column, bottom aligned with it.
  - Pets panel (`narrow` branch, floor 0.5): x 136-393, y 13-220, clear of the left grid (ends at x 132).
  - Offer chip: hidden by design when there is no room above the column (`offerSlot` returns `noRoom`).
  - Windows: `U.fit` keeps window bottom plus the Playtime "Next reward" footer (44 design px under the frame) inside the viewport at 480x320 (317.7 of 320 px), 844x390 and 667x375.
  - Wheel: R floors at 120, the shortened frame still keeps the button row on screen.
- **HUD nil checks.** Every `FindFirstChild` in UfoHud is nil-checked or guarded. `H.badge`, `H.count` and `H.badges.*` return early on a missing name. The Skip All button and `giftPanel.footer` are guarded. `U.window` returning nil is only possible for Quests / Mails, and no caller uses them.
- **HUD connections.** Every session-long `Heartbeat` / `Fx` / attribute connection is created once at module load. Per-draw connections (card taps, tooltips) die with their instances. The offer, event, hub-stand and limited-card loops are single loops with exit conditions or session life.
- **G4 client fixes still correct.**
  - C1: `UfoPetsPanel` records `downPlacing = ghostOn()` on press, and `U.placeUsedAt` covers either handler order because the 0.5 s window is longer than the 0.4 s tap limit.
  - D3 (SizeX in `P.inc` and the fuse list), D4 (`U.S.ActiveNext` with a fallback), D5 (`ThrustGainMult` in the card and the redraw key): present.
  - `U.valueTag` has no leftover local `valueTag` caller.
- **Tutorial flow.** Steps, `stepAt` reset on a run without an egg, the 2 s `Tut` re-send and the hidden-target rule (`target = nil` while Launch is hidden so the guide points at the parked UFO) all have an exit. `STEPS[2]` and `STEPS[4]` are indexed only after the table exists.
- **Thumbstick zone.** The `right - left < 80` slide-left rule gives a zone x 74-154 at 480x320. It overlaps the Money rows' text area only, not any button (InvitePlus is at x 13-32).
- **Index tabs, grids, CLAIM ALL tap path.** The `Keep` grids, `gridFor` rebuild and `NoScrollBar` attribute behave. `claimAll` and `goalL` / `track` sizes only change in `U.refresh.Index`.
- **Window X tap pad.** The pad grows up from the header's bottom edge as intended (bottom edge sits exactly at HEAD_H).

## R1 LOW rows still open (unchanged code, not re-argued)

C3 (Daily double-tap effects), C4 (wheel re-spin overlap), C7 and C8 (Index / Pets rebuild cost), C9 (UIScale re-bump walks), C10 (admin mail form, now deleted with the Mails window, so closed). C5 and C6 are repeated above as C2-6 and C2-2.

## Not covered

- Real device rendering. The roblox-ui-checker was not run, so C2-1 and C2-5 need one Studio pass at 480x320 and 844x390 to turn the hand maths into measurements.
- UfoShop, UfoPetsPanel, UfoFuse, UfoFreeRewards and UfoSocial bodies were not re-read line by line this round (R1 read them and only G4 / G6 changed them).
