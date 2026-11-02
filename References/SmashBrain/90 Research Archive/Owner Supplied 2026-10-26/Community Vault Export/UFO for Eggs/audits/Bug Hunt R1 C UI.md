> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 1
area: C (client UI)
date: 2026-10-23
seat: bug hunter (read-only, no code edited)
---
# Bug Hunt R1 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`.

**Files read in full:** UfoClient, UfoUI, UfoUIWindow, UfoSocial, UfoShop, UfoIndex, UfoPetsPanel, UfoWheel, UfoRebirth, UfoFreeRewards, UfoFuse.
**Skipped on purpose:** UfoHud.luau (another seat is reworking it). Server files were read only to confirm what a client send does.

**Verification label for every row below: UNVERIFIED (code read only).** No Studio run was done: the hunter is read-only and the lock was not taken. Trigger paths were traced by hand through the code.

## Result: 0 HIGH, 2 MED, 9 LOW

No HIGH findings. In this area the client never decides anything. Every money or progress action is an `Act` the server re-checks, so I found no client-side exploit and no way to lose progress.

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| C1 | MED | UfoPetsPanel.luau:656-668 (with UfoPlace.luau:430-445, 506-509) | In the lobby, tap PLACE EGG, then click or tap a spot in your pen that is within about 36 px (or the pet's projected radius) of one of your own pets. | The placement click is handled on press: `G.confirm()` sends PlaceEgg and calls `G.stop()`. The release then reaches the tap-to-sell `InputEnded` handler. It only checks mode == Lobby, no window open, a short tap and no drag. It does not check whether the ghost was just used. It calls `P.tapAnimal` and opens the "Sell <pet> for $N?" window right after the egg is placed. The same thing happens when a click is refused ("no room") and the ghost stays on. A kid can then press Yes and sell a pet by accident. | Medium-high. The code path is clear. How often it fires depends on how crowded the pen is. |
| C2 | MED | UfoIndex.luau:208-209 and UfoUI.luau:1321-1325 | On a short landscape phone (iPhone 14: 844x390, window scale 0.81), open Index when something is claimable so CLAIM ALL shows. | The button sits at `Position (0.5, 0, 1, 12)`, below the window's bottom edge. U.fit clamps the window height but not the space under it. By hand: window bottom is about y 366, the button top about y 376, on a 390 px screen, so about 14 px of a 49 px button is visible. The button is off screen or in the home-bar zone. Cards can still be tapped one by one. Already seen as "Index Claim All outside safe area" in `UI Check V97 2026-10-22.md` line 24, and the code has no fix. | Medium. The numbers are hand-computed. |
| C3 | LOW | UfoSocial.luau:426 | Daily card, "Claim": tap it, then tap again between 0.3 s and 1 s later, before State redraws the window. | The tap guard is 0.3 s. The server's ClaimDaily cooldown is 1 s, so the second Act is dropped. The client already played the second confetti burst and coin fly (`U.confetti`, `U.claimPay`). It shows a reward that was not paid. It also shows full claim effects even if the server refuses. | High (cosmetic) |
| C4 | LOW | UfoWheel.luau:240-246, 247-253, 223-231 | Lag above 3 s between pressing Spin and the server's Fx. `waitUntil` is only 3 s, so the player taps Spin again and the server accepts it (2+ spins held). | Two `WH.land` runs overlap on the same wheel. The second tween cancels the first. `Completed` fires with Cancelled and calls `finish()` early: early burst, `WH.spinning=false`, and the first run's RenderStepped connection is disconnected too soon. Prizes are right; the animation and "You got" toasts are wrong or doubled. | Medium |
| C5 | LOW | UfoClient.luau:41 (plug-ins at 35-40) | Join while a plug-in's `require(m)(U, H)` yields (an asset or WaitForChild wait). | `U.StateRE.OnClientEvent` is connected after the plug-in loop. If remotes fired before that are dropped rather than queued, the first State is lost and the HUD and every `U.onState` listener show defaults until the next push. Easy fix: connect before the loop. I could not confirm whether Roblox queues the early events. | Low |
| C6 | LOW | UfoUI.luau:1132-1138 | Play a long session. Every distinct toast text adds a key to `toastSeen` (for example "Need $1.2K more!"). | The table is never pruned, so it grows slowly for the whole session. It also holds old strings. The size is tiny, so this is a slow leak, not a hitch. | High, low impact |
| C7 | LOW | UfoIndex.luau:229-266, 337-354 | Claim several Index cards one after another (each claim changes the signature). | `gridFor` destroys the whole grid and rebuilds every card, with a model clone and a ViewportFrame per species, in 3 ms slices, once per claim. The grid pops in and flickers. One persistent grid per mutation also keeps species x mutations of cloned models alive for the whole session. | Medium (perf) |
| C8 | LOW | UfoPetsPanel.luau:437-468, 327-342; UfoFuse.luau:228-241 | Own about 50+ pets. Open the Pets panel and equip or unequip one pet. Or open the Fuse picker. | Every row or card builds its own ViewportFrame and clones the model, all in one frame. The Pets page key includes every pet id and the Active flags, so each equip toggle rebuilds the whole page. Likely a visible hitch on phones. | Medium (perf) |
| C9 | LOW | UfoUI.luau:1462-1473 with UfoShop.luau:237-242 and 75-79 | Open the Shop while ribbons pulse (an infinite UIScale tween). | `hook` re-runs `rebump(parent)` on a deferred step for every change of a non-button UIScale. Each pulsing ribbon walks its subtree every frame. Each window open tween also re-bumps the whole window every frame for 0.18 s. Probably a small cost; worth a profile pass. | Low |
| C10 | LOW (owner ruling) | UfoSocial.luau:269-295, 30-32 | Nothing in the UI opens it any more. A Studio harness or a server `Fx Open("Mails")` could. | The Mails window, its Claim code and the admin "mail everyone" form are still registered. The "Mails" removal in the owner list is for the player feature. This is dead code, and the admin form is now unreachable. Log it and leave it. | Medium |
| C11 | LOW (cross-area) | UfoHud.luau:1185 (not read, only seen by grep); UfoRun.luau:2053 | Not a UI trigger. | The Quests window is still registered in the HUD file. The Landing Zone window uses the Pencil icon. Both may break owner removals ("Quests", "the pencil"). Not my files and not verified, so route to the HUD seat and area A. | Low |

## Checked and clean (so the next round skips them)

- **Connections (hard check 1).** Every connect inside a draw is tied to an instance and dies with it, except the intentional session ones.
  - Settings sliders: the UIS connections are removed on `track.Destroying`.
  - Price labels and tween loops: removed on Destroying.
  - Fuse and FreeRewards viewport animations: disconnected when the viewport or model is gone.
  - Falling icons: the shop Heartbeat prunes cards that have no parent.
  - `U.onState` is only called at module top level, never inside a draw.
- **Fx handlers (hard check 2, client side).**
  - UfoClient: Thanks, Shout, Toast and Open check argument types.
  - UfoWheel: the Wheel Fx requires `type(i) == "number"`, and a bad index resets `spinning`.
  - UfoShop: Rolled requires a non-empty table.
  - UfoFuse: Fused requires a table.
- **Stuck states (hard check 6).**
  - Fuse: `picking` and `confirming` reset on close, and Send has a 1.2 s lock.
  - Sell: the sell queue always fires. A queued sell is not dropped when the window closes or the picks are cleared.
  - Wheel: spinning is cleared on a bad prize index.
  - Windows: the 0.5 s blur watchdog finishes any stuck close.
  - Tutorial: Tut(k) is re-sent every 2 s until State shows it. The server (UfoServer.luau:1052) accepts jumps forward, so a dropped Tut(11) heals itself.
- **Nil checks (hard check 7).**
  - `U.fit` assumes `u.Parent` and the `W` / `H` attributes exist. That holds, because no code destroys a window frame, and no window name is created twice.
  - `U.coinButton` indexes `props.ZIndex` and would fail on nil props, but it has no callers.
- **Owner removals.** None of my files shows the Money Boost row, the next-event timer, the podium or the UFO under-glow. The wheel lights are gone (the bulb list is empty, so the chase loop does nothing).
- **Numbers.**
  - Index rewards use `C.indexReward x CashMult`.
  - Pet value uses `C.sellValue(UfoMath.income)`.
  - Shop cash cards use `NumFmt.incomeMinutes`.
  - All of these are the shared helpers; I found no mismatch, but I did not diff against the server code.
- **Shop and Gift.**
  - Both `U.buy` wrappers refuse during a run.
  - Gift and Hatch send plain Acts with ids; the server owns the checks.
  - One server note outside my area: if the player cancels the Robux prompt after "Hatch R$", `P.hatchWant` stays set until the next SkipHatch buy. It only picks which egg is skipped, so it is harmless.
- **Duplicate Open Shop.** UfoClient `Fxs.Open` and UfoShop both react to an Fx "Open" "Shop". The result is two harmless redraws.

## Not covered

- Layout, scale, overlap and tap-target sizes across device sizes were not measured. That needs the UI checker in Studio. C2 is the one layout case I could work out from the formulas.
- UfoHud (skipped). Server-side halves of the Acts (area B/E).
