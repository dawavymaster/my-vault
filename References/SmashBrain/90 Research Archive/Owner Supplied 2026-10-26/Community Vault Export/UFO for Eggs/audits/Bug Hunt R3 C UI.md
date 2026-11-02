> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 3
area: C (client UI, HUD included)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R3 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs` (HEAD 4aa1534; the working tree also has an uncommitted `UfoIndex.luau` edit, see C3-7).
Read first: `Bug Hunt R1 Verified.md`, `Bug Hunt R2 Verified.md`, `02 COMMON RULES.md`, `32 BUG HUNTER.md`.
**Label for every row: UNVERIFIED (code trace plus hand arithmetic). The Studio lock was not taken and nothing was run.** Text widths are estimates (FredokaOne is about 0.5 em per character).

## Result: 0 HIGH, 3 MED, 8 LOW

No nil index, error path, stuck state or owner removal found in the three commits. The MEDs are corner cases: a viewport change leaves root-size-dependent layout stale, the Wheel is frozen at its build size, and gamepad focus lands on a Robux button.

## Re-check of ce9efd0, 424bd8e, 68d1ac8 (single-layout rule: one layout on every device, only scaled)

| commit | piece | verdict |
|---|---|---|
| ce9efd0 | R2-E1 bundle card (UfoShop.luau:620-625) | OK. "Hidden once any granted pass is owned" gives the same answer as the server rule (4aa1534: refused when the unowned rest <= the bundle price) for today's prices (298 / 248 / 348 vs 349). It would drift only if the prices change. |
| ce9efd0 | R2-E6 "Back every N weeks" | OK. |
| ce9efd0 | R2-E2 notify cap (UfoNotify.luau:9-33) | OK. Traced: `can == nil` gives fails 1..4 with waits of 2/4/8/16 s, the 5th failure returns, no `NotifyShown`. `can == false` or `true` prints once and fires `NotifyShown`. |
| ce9efd0 | R2-C2-4 redraw on change (UfoHud.luau:1292-1311) | OK. Traced: the signature resets whenever a State push arrives with neither window open, and `U.open` redraws by itself, so a stale signature cannot hide a real change. `giftCards[i].g` points at the old Gifts table, but the signature already proves Min / Claimed / Ready are equal. Other windows already redraw only on a key change (Index, Fuse, FreeRewards, Stands, Rebirth, Shop, Pets). |
| ce9efd0 | R2-C2-1 Index goal wrap | Superseded by the uncommitted working-tree edit (C3-7). |
| ce9efd0 | R2-C2-5 `moneyWordOn` per-screen conditional | Fully removed by 68d1ac8 + 424bd8e (grep: no `moneyWordOn` / `fitMoneyWord` left, no test or lint refers to them). The conditional was a single-layout violation. |
| 68d1ac8 | drops the "Money:" word everywhere | OK and superseded by 424bd8e (word is back). It leaves no dead code. |
| 424bd8e | income tag under the value, `tagBelow` (UfoHud.luau:615-651) | **Single layout: PASS.** No per-device branch (`grep isPhone / TouchEnabled / ViewportSize / vp.X <` in UfoHud finds none). The tag can no longer reach the main button. The widest value "Money: $999Dc" is about 390 design px against the Main button's left edge at about 451 design px at 480x320 (ASSUMED widths). Side effect: C3-6 (LOW). |

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| C3-1 | MED | UfoUI.luau:1304-1306 and 1336; UfoHud.luau:301-325 (`placeRight`, `rootH` at :309); UfoPetsPanel.luau:105-123; UfoClient.luau:195-229 (`fitStick`) | Phone: rotate the device mid-game (or any ViewportSize change: Studio device emulator, PC window drag). The camera's `ViewportSize` signal fires; `U.fit` and the `onFit` callbacks run at once. | UfoHud.luau:729 states that the root's AbsoluteSize updates after ViewportSize. `U.fit` reads `U.root.AbsoluteSize.X` (stale) for `safeX`, so after a small-to-large change `availX` is too small and every window is scaled down (`ws = min(ws, availX / (w + side))`). `placeRight` (right column vs Roblox jump button), the Pets panel offset and `fitStick` (thumbstick move zone) also read stale root geometry. Only `fitLeft` (UfoHud.luau:730) and `fitTop` (:1021) listen to a size change; nothing re-runs `U.fit`, `placeRight`, the Pets panel fit or `fitStick` when the root settles. The wrong layout stays until the next ViewportSize change. Orientation: the place sets no ScreenOrientation (not in code, not in the rbxlx), so portrait rotation is ASSUMED possible; a 180 degree landscape flip changes only the safe insets (no ViewportSize event, so `fitStick` and `placeRight` never re-run for the inset shift). Fix: `U.root:GetPropertyChangedSignal("AbsoluteSize"):Connect(function() task.defer(U.fit) end)` (`U.fit` does not resize the root, so no loop) and call `fitStick` and `placeRight` from the same hook. | Medium (the stale read is certain from the code's own comment; the size of the miss is not measured) |
| C3-2 | MED (conditional) | UfoWheel.luau:19-31 (`WH.R = fitR()` once), :49 (`U.window("Wheel", ..., WH.W, WH.AREA + ...)`); UfoUI.luau:1322-1328 | Open the game in a tall viewport (portrait phone 390x844, or a big PC window) so the Wheel builds with R = 210 (AREA 444, window about 590 design tall). Then the viewport becomes short (rotate to landscape 844x390, or shrink to 480x320). Open the Spin window. | `fitR()` is never called again, and there is no ViewportSize listener in UfoWheel. `U.fit` floors the window scale at `WIN_MIN_SCALE` 0.7 and shortens the frame to `hh = floor(availY * 0.96 / ws)`. At 480x320 that is about 350 of about 590 design px, so the wheel is cut in half and the Spin / +3 Spins row under it is outside the frame: the free daily spin cannot be pressed. (Phones that start in landscape are fine; the wheel was sized for them.) Fix: scale the wheel area with a UIScale (or rebuild R) in a ViewportSize handler. | Medium (needs a viewport change after build; the build-time read is certain) |
| C3-3 | MED (UNVERIFIED how Roblox routes A) | UfoUI.luau:1220-1229 (`U.firstButton`), :1249 (select after open); UfoUIWindow.luau:397-420 (Offline: Robux row 3 above Claim row 4); UfoHud.luau:1088-1094 (Playtime: "Skip All" Robux button in the header); UfoUI.luau:1236 | Gamepad: last input is a pad, a window opens by itself: the Offline "Hey!" window on join (OfflineX3 Id 3719357653 live, UfoConfig.luau:198) or the Playtime window (ClaimGifts Id 3719758806 live, :199). | `firstButton` picks the top-most then left-most selectable button, so the cursor starts on "Get $X ONLY R$N" (Offline) or "Skip All" (Playtime), not on the free Claim. Offline has no X and B is sunk there, so the first A press goes to the paid button; Roblox still shows its own confirm, but a free window should not focus the paid CTA first (kid-friendly rule). Fix: skip paid buttons in `firstButton` (attribute `Paid` on the Robux buttons) or prefer a button named Claim. | Medium-high on the code; the live A routing is not run |
| C3-4 | LOW | UfoUI.luau:1256-1266 (`U.redraw` wrapper); callers UfoPetsPanel.luau:560-604, UfoFuse.luau:307-336, UfoRun.luau:2110-2113, Settings toggles | Gamepad: in Sell Pets press A on a card (or pick a Fuse pet, a Landing zone, a Settings toggle). | The tap calls `U.redraw`, which destroys every button. The wrapper then sets `SelectedObject = U.firstButton(...)` (top-left), so after every selection the cursor jumps back to the first button and the next card needs many DPad presses. Select All still works. Fix: remember the selected button's Name / LayoutOrder before the redraw and reselect it after. | High (code), low impact |
| C3-5 | LOW | UfoUI.luau:1230-1239 (`anyOpen` reads `U.panels` only); UfoPetsPanel.luau:473-512 (panel is a holder); UfoShop.luau:1000-1035 (reveal) | Gamepad: open the Pets / Eggs panel, or get a reveal, then press B. | B passes through. The panel closes only from its red ">" tab, and the reveal only on the 8 s timer or a tap on its full-screen button (a pad cannot "tap"). Fix: include the panel and the reveal in the B binding. | High (code), low impact |
| C3-6 | LOW | UfoHud.luau:620-621, 704, 721 (`MONEY_H` +`TAG_H` 26) | 480x320 (HUD scale 0.42, root about 242 px tall per the U6 comment). | `fitLeft` says the 2x2 grid (colH 2 x (132+16) - 16 = 280 design = 117.6 px) fits "with no grid shrink". Before 424bd8e: band = 242 - 6 - (226+16) x 0.42 - 14 = 120.4 px, so it just fit. Now: `MONEY_H` = 252, band = 109.4 px, so `k` = 109.4 / 280 = 0.39. The left tiles are 51.6 px instead of 55 px (still >= 44), so the floor device is no longer pure "same layout, only scaled". Fix: either let the tag sit inside the 52 px row height (no `TAG_H`), or raise `U.HUD_MIN` to about 0.45, and re-measure. | Medium (arithmetic from the code's own numbers; the root height is not measured) |
| C3-7 | LOW | UfoIndex.luau:307-320 (uncommitted working tree; `git status` shows `M UfoIndex.luau`) | 480x320 or 844x390, Index with `IndexReady > 0` (CLAIM ALL shown), Diamond tab, goal not reached. | The new short line is "Collect 15 Diamond: +15% Cash!" (30 chars). Box = (1, -200) design = about 211 px at window scale 0.63 (about 235 px at 0.7); at the 14 px floor (about 7.3 px per char) it needs about 219 px, so it can still touch CLAIM ALL. "Collect 25 Normal: +25% Cash!" (29) is borderline. HEAD still holds the 2-line wrap that the integrator found clipped, so this edit must be committed. | Low-medium (estimated widths) |
| C3-8 | LOW | UfoPlot.luau:1228-1233; UfoUIWindow.luau:17-18, 318-324; UfoHud.luau:1961-1965 | Join with offline cash, the "Hey!" window opens. Tap any HUD tile (windows do not block the HUD), or tap Launch. | `U.open` replaces the no-X window (NOCLOSE only blocks B and the X), and run start closes it. `offShown` stays true, so it never reopens this session. The cash is not lost: the pen COLLECT sign (UfoPlot.luau:1262-1264) stays up while `OfflineCash > 0`, and the x3 Robux offer is only on the closed window. | High (code), low impact |
| C3-9 | LOW | UfoWheel.luau:251-257 (`Fx "Wheel"` handler); UfoClient.luau:182-184 | Tap Spin in the Lobby, then tap Launch inside the server round trip (about 0.1-0.3 s). | The Wheel handler sets `spinning` and calls `U.open("Wheel")` with no `U.mode == "Lobby"` check (the Fx "Open" route and every HUD / stand / prompt route do have one), so the Wheel window opens over the first moments of the run. Very small window. | Medium, rare |
| C3-10 | LOW | UfoUI.luau:434-441 (`U.whole`) | Thrust (HUD `Thrust: N`, UfoHud.luau:1207; Rebirth bar UfoRebirth.luau:81) at or above 1e18. | `U.whole` has no suffix past Qa: 1e18 prints "1000Qa", `math.huge` prints "infQa". `U.short` (UfoMath.luau:489-507) covers up to Dc and prints "MAX". Not reachable in normal play (ASSUMED). | Low (theoretical) |
| C3-11 | LOW | UfoRun.luau:560-580 (and the other per-phase builders using `R.scale()`) | Rotate the phone during Boarding / the timing meter. | Text sizes (`30 * k`, `40 * k`) use the HUD scale read when the phase was built, so they stay at the old orientation's size until the phase rebuilds. Positions are scale-based and follow. | Medium, cosmetic |

## Corner checklist (results)

| Corner | Result |
|---|---|
| Windows opened during a run | No reachable path except C3-9. Traced every opener: Fx "Open" (UfoClient.luau:182, mode gate), HUD tiles and top buttons (`H.guard`, UfoHud.luau:56-61), Shop (UfoShop.luau:88, 944), Landing (UfoRun.luau:2117), Trade (UfoTrade.luau:177), Offline (UfoPlot.luau:1229, Lobby), stand circles / Fuse / FreeRewards / UFO stand (Lobby or `busy()`), Helper prompt (disabled outside the Lobby, UfoHelperClient.luau:113). Run start and any mode change close everything (UfoRun.luau:476, UfoHud.luau:1963). A "Rolled" reveal (UfoShop.luau:1052-1057, full-screen button, 8 s) is not mode-gated; it needs a Robux or gem roll to finish after boarding (LOW, very rare, not filed). |
| Two windows at once | `U.open` shows one panel at a time (UfoUIWindow.luau:318-329); a closing window overlaps for 0.12 s at most. The Pets / Eggs panel hides itself on the next tick (UfoPetsPanel.luau:474). Reveal / Announce / Run gui are other layers by design. No bug. |
| Rotate phone mid-game | C3-1, C3-2, C3-11. `fitLeft` and `fitTop` are correct (root / topGui size hooks). |
| Gamepad navigation | C3-3, C3-4, C3-5. Windows are SelectionGroups with Stop behaviours, B closes (not Offline), `TapPad` is not selectable, `Activated` handles pad A. |
| Very long pet names | Nothing real. Names are TextScaled with the 14 px floor (SellPets card 2 lines, SellOne wrap, Pets row, Shop gift row "DisplayName (@Name)", Profile, Trade). The SellOne RichText only gets server species / tag text (UfoPetsPanel.luau:618). |
| Very long numbers | `U.short` is safe (K..Dc, then 1.2e+36, "MAX" for inf, "0" for NaN). HUD money row: tag now sits under the value (424bd8e) so it cannot reach the main button. Only `U.whole` has a gap (C3-10). Distance counter uses commas, fits (UfoRun.luau:46-50, 1162). |

## Not re-filed (still open from R1/R2)

R2 C2-2 (`toastSeen` never pruned, UfoUI.luau:1133-1138), R2 C2-3 (`livePrice` never reset on failure) and R2 C2-6 (plug-in yield before the State hookup) were not changed by the three commits.

## Fix table (suggested owners)

| group | files | rows |
|---|---|---|
| U6 seat | UfoUI.luau (`U.fit` hook, `firstButton`, `redraw` selection, B binding), UfoHud.luau (`placeRight` hook, `TAG_H` choice), UfoClient.luau (`fitStick` hook) | C3-1, C3-3, C3-4, C3-5, C3-6, C3-10 |
| Wheel | UfoWheel.luau | C3-2, C3-9 |
| Index | UfoIndex.luau (commit the working-tree edit, re-measure) | C3-7 |
| Run / Plot | UfoRun.luau, UfoPlot.luau | C3-8 (optional), C3-11 |
