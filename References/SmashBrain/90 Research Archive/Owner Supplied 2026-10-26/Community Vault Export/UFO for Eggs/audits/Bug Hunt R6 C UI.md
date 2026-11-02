> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 6
area: C (client UI, HUD included)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R6 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`. Read first: `02 COMMON RULES`, `32 BUG HUNTER`, R1-R5 Verified.
**Label for every row: UNVERIFIED** (code trace plus arithmetic, no Studio run, no Lune run; the Studio lock was not taken).

## Result: 0 HIGH, 2 MED, 6 LOW

This round was the line-by-line pass R5 listed as "not covered". Read in full, every line:

| file | lines |
|---|---|
| UfoRun.luau | 2429 (all of it, not only the UI parts) |
| UfoEscape.luau | 633 |
| UfoPetWalk.luau | 652 |
| UfoPetsPanel.luau | 679 |
| UfoIndex.luau | 366 |
| UfoShop.luau | 1062 |
| UfoTrade.luau | 193 |
| UfoHelperUI.luau | 85 |
| UfoTrain.luau | 203 |
| UfoEventFx.luau | 511 |

Also read for cross-checks: `UfoUIWindow.luau` (window frame / body / list build, redraw), `UfoUI.luau` (`U.fit`, `U.robuxButton`, `U.button`), `UfoAnimate.luau` (`params`, `rigOf`), `UfoHud.luau:868-926` (main button), `UfoPlot.luau` (init order).

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R6-C1 | MED | UfoHelperUI.luau:32, 41, 54 (with UfoUIWindow.luau:24, 47, UfoUI.luau:1335-1338) | Walk to your Helper saucer, press its prompt: window "Helper" opens (the Faster Helper pass is live: `C.Passes.FasterHelper.Id` 2043260323, `Pass = passId() ~= 0`, UfoHelper.luau:205; the button shows while the pass is not owned). | The window is 430 design px tall, the header takes 64, so the body is 366 design px. The content is laid out in the body at fixed positions, not in the scrolling list: Upgrade 180-272, **Faster Helper R$ 292-384**. The pass button ends 18 design px **below the window rim**, so it hangs over the outline on every device (24 px at 1080p, 13 px on iPhone 14). On short screens `U.fit` shortens the frame (`hh = min(h, availY*0.96/ws)`, ws floor 0.7): at 480x320 and 568x320 the frame is about 353 tall, the body 289, and the whole pass button (292-384) sits outside it, mostly **off the bottom of the screen** (about 25 of 65 px visible at 480x320). It is the only paid button in this window, so a phone kid can barely tap it. Nothing scrolls, nothing clips. UfoHelperUI.luau:7 admits "Look = ASSUMED until Studio screenshots". Fix idea: window height 470 (64 + 384 + 22), or tighten the rows (Upgrade at y 150, pass at y 250, button height 80) so the content ends under 340. Check with roblox-ui-checker at 480x320 and 844x390. | HIGH on the arithmetic (every number read from code), MED on the exact px at 480x320 |
| R6-C2 | MED | UfoIndex.luau:233-270 (`sigOf`, `gridFor`), 336-338 (`refresh`), 348-364 (`onState`), with UfoUIWindow.luau:359-363 | Open Index on a tab with many species (3 columns, scrolls), scroll down to row 4 or lower, tap a green "CLAIM $X" card (or CLAIM ALL). The server pays and pushes State. | `sigOf` includes every found / claimed bit, so the claim changes the signature. `gridFor` then destroys the whole grid and builds a new empty one (`AutomaticSize.Y`, height 0), refilled by `buildCards` at 3 ms per frame. The window's redraw saves `CanvasPosition` before `clearList` and restores it right after `U.refresh.Index`, but at that moment the new grid has 0-3 cards, so the canvas is one row tall and the restore is clamped to the top. Every claim snaps the scroll back to the top, and the cards pop in again over about 10-30 frames. Claiming five lower cards in a row means scrolling back down five times. It is the main flow of this window. Fix idea: keep the old grid until the new one is full (build the replacement hidden, swap, destroy the old), or update only the changed cards in place (found / claimed / reward text), or re-apply the saved `CanvasPosition` when `g.next > #g.spList`. | MED-HIGH (mechanism certain, the 0-3 cards at the moment of restore is estimated from the 3 ms slice) |
| R6-C3 | LOW | UfoShop.luau:711-731 (`drawBundles`), 943-957 (`onState` key) | Keep Shop open past (a) the Starter Pack expiry (`StarterUntil`), (b) UTC midnight on the Daily Deal, or (c) the Monday weekly-skin flip. | The shop redraws only when its State key changes. `StarterUntil` does not change at expiry, and the key has no day index, so no redraw comes from the clock itself (a weekly flip only shows if some other State push happens after it). The Starter card stays with "Ends in 0:00" and a live buy button. The Daily Deal keeps yesterday's reward (`C.DealOf(day)` was read at draw time) while the timer wraps to 24 h, and the server grants today's deal (`UfoShopServer`), so the shown reward can differ from what is bought. The server still gates the buy, so no money is lost. Fix idea: in the `liveText` timers, when the countdown hits 0 call `U.redraw("Shop")` once, and add `math.floor(U.now() / 86400)` to the key. | MED (the missing redraw is certain; how often the Shop is open at that moment is low) |
| R6-C4 | LOW | UfoShop.luau:986-993 (`U.refresh.Gift`) | Open Gift a player, pick a pass. A player leaves, or a new one joins, while the list is open. | The list is built once per open and never redrawn on `PlayerAdded` / `PlayerRemoving` (UfoTrade does redraw on both, :191-192). A leaver still has a "Gift!" button (the server refuses, toast only); a joiner is missing until the window is reopened. | HIGH (code), LOW impact |
| R6-C5 | LOW | UfoRun.luau:63-79 (`R.loop`, `R.stopLoops`), 449-469 (`R.cleanup`) | Finish runs that end in Succeeded or Aborted (not Failed), run after run. | `R.loop` appends a handle to `R.liveLoops` every time (meter charge, cruise, engine, boost, guardian wings: about 5 per run). Only `R.stopLoops` empties it, and only `onFailed` calls that. `R.cleanup` never clears it, so the table grows by about 5 closure + handle tables per successful run for the whole session. Small, but it is a leak that grows. Fix: `R.liveLoops = {}` in `R.cleanup`, next to the `R.ufo, R.egg ...` reset. | HIGH (code), tiny |
| R6-C6 | LOW | UfoEscape.luau:132-136 (GO button), 264-284 (`showHelp` pill) | Touch phone at 568x320 (iPhone SE 1) or 480x320, first 10 escapes (the long pill) or any escape where forward is not held for 0.8 s. | The help pill is 720*k wide at (0.5, 0.82) with k floored at 0.6 (432 px). The GO button is 110 px at the bottom-right (x from `vp.X - 14 - 110`). At 568 wide: pill 68-500, GO button 444-554 over the same rows (y about 245-279 vs 188-298), so the pill's right end ("... to steer") is under the GO button (ZIndex 30 beats 25). At 844x390 and wider there is no overlap. The first escape also shows the centre HOLD cue, so the kid still gets the main word. | MED (arithmetic only; no device check) |
| R6-C7 | LOW | UfoEventFx.luau:379-381, 399-426 | Event A ends, and event B starts within `TWEEN_OUT` (2.5 s) of it, through an empty `EventId` (a direct A -> B switch is handled). | The end-of-A restore tween runs `back` for A's keys, then sets `FX.prevPreset = nil`. When B starts, `apply` cancels the tweens and, because `prevPreset` is nil, never tweens A's leftover properties (the ones B does not set) back to the snapshot. They stay at whatever half-restored value they had while B is live. The final restore at the end of B is still exact (`finishRestore` writes the whole snapshot), so no permanent change. Fix: keep `FX.prevPreset` until `finishRestore`, or in the `restoring` branch of `apply` tween every key of the old preset back first. | MED (rare: needs a short gap) |
| R6-C8 | LOW | UfoPetsPanel.luau:46-50, 338-343 | Tap Equip on one pet row, then Equip on a second row within 0.25 s (or Unequip then Equip). | `P.act` has ONE shared 0.25 s gate. The second tap is dropped with no sound, toast or row change (the sell path got its own queue for exactly this, :51-74). The kid has to notice and tap again. | HIGH (code), cosmetic |

## Checked and clean (the file you would expect trouble in, and why it holds)

| item | result |
|---|---|
| UfoEscape.luau:598 `math.clamp(y, top + 40k + hh, vp.Y * 0.84 - hh)` (errors if min > max; a phase error sets `R.phase = nil` and freezes the escape) | Safe. `k = max(HudScale, 0.6)`, `HudScale = min(X/1745, Y/982)` (UfoUI.luau:1330), so k is tied to the height. The clamp needs `302k + 3 <= 0.84 Y`, which holds for every Y >= about 220 px (checked at 480x320, 844x390, 1920x500, 1080p, 4K). |
| UfoEscape input / cleanup | Every `:Connect`, CAS bind, MouseBehavior change, GO button and held-state goes through `jan` and is undone in `R.cleanup`. Focus loss, chat box and pad unplug drop held keys. `UIS.IsKeyDown` on pad keycodes is inside a pcall. |
| UfoPetWalk.luau:570-650 | `addWalker` runs unprotected inside the Heartbeat, but `AN.params` / `AN.rigOf` cannot throw (read in UfoAnimate.luau:146, 300), and `stepWalker` is pcalled per walker. `Pure.eval` / `Pure.plan` always have at least 2 keys, so no `math.clamp(min > max)`. `walkers`, `ltm`, bevel frames, far-hide are released in `releaseWalker`. |
| UfoPetsPanel | `P.claim` is set (UfoPlot.luau:1102) before the panel runs (:1281). Sell lock / queue, SellOne refresh (nil animal closes the window), sort comparators (NaN-safe `P.inc`) all hold. The `SizeX` and `ActiveNext` fixes from R1 are in place. |
| UfoIndex | Cards, claim guard, footer width (R2 / R3 fixes), CLAIM ALL inside the footer, tab dots, `Keep` grids: no nil index. Only R6-C2 above. |
| UfoShop | `U.buy` / `U.buyPass` run guard, bundle rule (hide once any granted pass is owned) matches the server, reveal token, falling-icon records pruned when a card dies, shine / ray / ribbon tweens cancelled on `Destroying`. |
| UfoTrade | Not reachable: `C.Features.Trade = false`, so the loader skips it (UfoClient.luau:36). Read anyway: no error path found; if the feature is ever switched on it needs one test run (`U.ICON.Trade`, `C.IsTradable`). |
| UfoTrain | Owner-only prompt hooks are tied to the instance lifetime (`Destroying` clears `W.hooked`); a server write of `Enabled` is re-forced to "mine" locally, which only affects the owner's own prompts (the server re-checks on trigger). Tier window redraw key covers tier, equipped, affordable, skin, skin count. |
| UfoEventFx | Matches the DECISIONS owner exception (events may change Lighting / Sky during the event and must restore exactly): snapshot once, tween, exact set, `Pure.diff` verify, instances we created are destroyed. A -> B direct switch is correct; sync polls every 2 s for an event that ends by time. Only R6-C7 above. |
| UfoRun (all) | One render step bound per run and unbound by the janitor; every phase is pcalled and falls back to `R.cleanup`; `R.gen` guards every `task.delay`; `hiddenChars`, `GH`, `movers`, `flyHidden` are cleared on character / player / part removal. R1 A1 (`cabinOn`) fix is in `R.cleanup`. |
| Owner removals | None of the ten files draws or opens Quests, Mails, the pencil (the `"Pencil"` icon is aliased to the UFO, UfoUI.luau:777), a podium, a Money Boost row, a next-event timer, a UFO under-glow (`R.noGlow` strips it, `R.engine` stays nil), wheel lights, or overhead text for the carried egg (`CarryTag` is hidden, UfoRun.luau:2353-2368). Note for the lead (not filed, an owner call): the extraction beat still shows the `EggTag` billboard (egg name + "N.NNx" count-up) over the rising egg from the reveal until the guardian shot (UfoRun.luau:1494-1503, 1606). It is the TAE-style size count-up the owner ordered, not the removed carried-egg text, so I treat it as allowed. |
| Hard check 1 (Connect cleanup) | Session-long on purpose: UfoShop Heartbeat + state, UfoPetsPanel input, UfoTrain / UfoPetWalk plot hooks, UfoEventFx attr signals, UfoRun char / ghost watchers. Everything per run is in `R.jan`. |
| Hard check 4 (tables keyed by Player / Model) | `GH[uid]` dropped on `PlayerRemoving`; `hiddenChars[char]` on `Destroying`; `walkers[model]` on model removal; `pens[plot]` is bounded by the plot count. |
| Hard check 7 (`FindFirstChild` nil use) | No unguarded chained `FindFirstChild(...)` in the ten files. `shopPanel.frame.UIScale` (UfoShop.luau:66) exists (UfoUIWindow.luau:40). |

## Ranked for the lead

1. R6-C1 (MED): Helper window, pass button below the rim and off-screen at 480x320. One-line height fix plus a ui-checker run.
2. R6-C2 (MED): Index scroll resets to the top on every claim.
3. LOWs R6-C3 to R6-C8: none loses progress or money.
