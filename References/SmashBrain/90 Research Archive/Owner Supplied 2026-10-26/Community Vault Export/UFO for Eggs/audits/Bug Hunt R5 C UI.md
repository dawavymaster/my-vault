> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 5
area: C (client UI, HUD included)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R5 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`, HEAD `ed2ada5` (the working tree only has AGENT_BRIEF.md, STATUS.md and UfoRun.luau modified, none of them UI).
Read first: R1-R4 Verified, `Bug Hunt R4 C UI.md`, `02 COMMON RULES.md`, `32 BUG HUNTER.md`, `03 BUG HUNT.md`. Full diff of `ed2ada5` read.
**Label for every row: UNVERIFIED (code trace, no Studio run, no Lune run).** The Studio lock was not taken.

## Result: 0 HIGH, 0 MED, 2 LOW (new), plus 1 carried LOW still open

No nil index, error path, stuck state, owner-removal return, growing leak or exploit found in the changed code or in the files re-read this round. `ed2ada5` fixes what it set out to fix. Its three pieces each leave only a small residual.

## Re-check of ed2ada5

| piece | verdict | trace |
|---|---|---|
| Egg-storage pre-check: `U.eggFull` / `U.eggRefused` (UfoUI.luau:1641-1656), used at UfoSocial.luau:397 (Daily) and UfoHud.luau:1119 (Gifts) | OK, matches the server | Client count = `#U.S.Pending`, which the server builds one-per-entry from `d.PendingEggs` (UfoPlotServer.luau:2598-2604). Server test = `F.eggStorageFull` (:1012-1015), the same `>= PENDING_EGG_CAP` (default 10 on both sides). So the client can never refuse a claim the server would take, including when paid `iap-` eggs push the list over the cap (both sides stay "full"). Reward shapes match `F.eggWontFit` (UfoRewardsServer.luau:146) for `Egg` tables. The client also refuses the day-7 `Skin + Fallback.Egg` case only when the skin is owned (`U.S.Skins[...] == true`; the server publishes `v.Skins = d.Skins`, :2586, a `{[id] = true}` set). The server takes the same path through `F.give` (:2033-2035, 2064-2066) and returns `""`, which un-claims. A first-time skin claim is not refused, correct, it pays no egg. Number-only rewards return false at once (`type(reward) ~= "table"`). The nested `if ... then return end;` inside the Gift handler's `if/elseif` parses and passes check.ps1. "Skip All" (Robux `ClaimGifts`) is unchanged and correctly NOT pre-checked: it grants through `tx == "IAP"`, so its eggs use the `iap-` id and skip the cap (UfoPlotServer.luau:2009-2011, 1032). No lost paid egg. |
| Redeem keeps its text (UfoSocial.luau:151, :214) | OK for the refused-code case, one cosmetic residual (R5-C2) | The server refuses an egg code at a full storage before marking it used (UfoSocialServer.luau:145-148), so the kid can place an egg and tap Redeem again without retyping. The hub redraw guard "never while a code is typed" (UfoSocial.luau:268-272) is intact, so the text is not lost mid-typing. |
| "Hey!" return: 1 s poll (UfoPlot.luau:1268-1275) + local `OfflineCash = 0` (:1123) + dim ignores no-X windows (UfoUIWindow.luau:371) | OK, one rare residual (R5-C1) | Poll: `U.S` is guarded with `type(U.S) == "table"`, `cash` is a number, the loop has a wait, one permanent thread by design. It only fires with `U.mode == "Lobby"` and `U.openName == nil`, so it can never open over a run, the stand windows, Shop, Pets, or a reveal opened from a window (the HUD mode handler closes every window when the mode leaves Lobby, UfoHud.luau:1961-1965, and the poll then waits). The 1 s client Act proxy drop (UfoClient) stops a double `Opened` Act. The cash value is read BEFORE it is zeroed (:1121-1123), so the coin burst and the "+$X" pop still show the real amount. A second tap on the pen COLLECT sign calls `U.collectFx(origin, 0)`, which returns before any visual (UfoUI.luau:1610 `cash > 0`). Dim: `U.NOCLOSE` is exposed (UfoUIWindow.luau:26), the early `return` also skips `dimTaps`, so the Gift icon cannot replace "Hey!". B / Back already sank (UfoUI.luau:1248). The server side is safe: `P.collectOffline` zeroes before paying (UfoPlotServer.luau:1640-1642) and the Act cooldown is 1 s. |

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R5-C1 | LOW | UfoPlot.luau:1121-1135 and 1228-1233, with UfoUI.luau:161-165 (`U.setState` replaces `U.S` whole) | Join with offline cash, and tap Claim in "Hey!" while a State push that the server sent BEFORE it processed the claim is still in flight (join is when this happens most: passes known, helper, pen refit and plot pushes land in a burst). | `collectOffline` zeroes `U.S.OfflineCash` locally, then `U.open(nil)`. The in-flight State carries the old `OfflineCash`, so `U.S = s` brings the cash back and `drawOffline` (UfoPlot.luau:1347, on every State) reopens "Hey!" with `cash > 0`. It closes again when the claim's own State arrives (`cash <= 0`, :1232). Result: "Hey!" flashes back for about one round trip, with a second Pop and a second `Opened` Act. A second Claim tap in that gap replays the coin burst with the stale cash (the server pays once, cooldown 1 s). No money is lost or doubled. R4-C1's main path (dim tap, 1 s poll) is fixed. This is only the in-flight race, which the local zero cannot cover. Fix idea if wanted: a `claimedUntil = os.clock() + 1.5` latch checked in `drawOffline` and the poll (UfoPlot only). | Low (needs a push in flight; rare after join settles) |
| R5-C2 | LOW | UfoSocial.luau:151 and :214 | Type a valid code, tap Redeem. It works ("CODE REDEEMED!"). The code stays in the box (ED2ada5 removed the clear for every outcome). The kid taps Redeem again. | The server answers "You already used that code!" and logs `CodeFailed` / `Used` (UfoSocialServer.luau:143-144), so each repeat tap adds a fake failure event to analytics and a confusing toast right after a success. The text only goes away when the hub is rebuilt (reopen). The refused-egg case that motivated the change keeps working. Fix idea: clear `box.Text` when the "CODE REDEEMED!" Thanks arrives, or keep the text only until the next Act result. | Medium (the stale text is certain; the analytics noise is small) |

## Carried forward (still open, not new, not re-argued)

| id | sev | where | note |
|---|---|---|---|
| R4-C2 | LOW (perf) | UfoPlace.luau:374 -> `Place.env` -> `Place.boxes` (:170-183), `Place.rects` | Still unchanged at HEAD: `plot:GetDescendants()` rebuilt every RenderStepped while the placement ghost is up. Estimated cost only, not profiled. |
| R4-C3 | LOW | UfoUI.luau:1133-1141 | A real repeat toast (same text inside 4 s) is swallowed. Also R2 C2-2 (`toastSeen` never pruned). |
| R3 C3-6 | LOW | HUD grid at 480x320 | Scale about 0.39 of design, so taps there fall under the 44 px rule. Needs the ui-checker to measure. |
| R3 C3-4, C3-5, C3-10, C3-11, R2 C2-3, C2-6 | LOW | see R4 C UI "Still open" | Not touched by ed2ada5. |

## Corner checklist (R5)

| Corner | Result |
|---|---|
| Windows over a run | No reachable path. The "Hey!" poll and `drawOffline` are gated on Lobby; the mode handler closes windows on leaving Lobby. |
| Gamepad on "Hey!" | `U.firstButton` picks Claim (no X); the Robux x3 row has the `Paid` attribute through `U.robuxButton`. B / Back sinks. The dim no longer closes it either. |
| Paid claims at a full egg storage | "Skip All" is paid and uses `iap-` eggs, correctly outside the cap. Free claims (Daily, Gifts, Codes, Wheel) are refused before marking on the server. |
| Connections / loops (new code) | The only new loop is the 1 s poll: session-long, has a wait, guarded reads. No new `:Connect`. |
| Hard check 7 (`FindFirstChild` nil use) | grep of every chained `FindFirstChild(...).` / `:Method` across all 31 client UI files: 0 hits. Every `WaitForChild` without a timeout is on a service, a remote or a module of the same game (UfoClient:12-14, UfoUI:12/190/924, UfoRun:23/24/31): they exist before the client starts. |
| Hard check 5 (numbers) | "Hey!" shows `OfflineCash` and the x3 offer as `cash * 3`, the server pays `n * 3` of the same pile (UfoPlotServer.luau:2079-2084). Banner uses `C.offlineCash(inc, C.OFFLINE.CAP)` under `pcall`. |
| Owner removals | None of the files re-read draws or opens Quests, Mails, the pencil, a podium, a Money Boost row, a next-event timer, the UFO under-glow, overhead egg text or wheel lights. Trade, Profile and Inventory are `Features = false`, so UfoTrade (read this round) never loads. |
| Leaks | UfoLabelFade removes dead billboards from its list each pass; UfoFreeRewards disconnects its Heartbeat on `vp.Destroying`; UfoShop's reveal uses a token so a second reveal cancels the first; UfoStands tweens are cancelled on destroy / tag removal. |

## Not covered

- Real device rendering and text widths: the roblox-ui-checker was not run.
- UfoRun (2,429 lines), UfoEscape, UfoPetWalk, UfoHatch, UfoPetsPanel, UfoIndex and the rest of UfoHud were not re-read line by line this round (R3/R4 did; only the lines `ed2ada5` touched were re-traced here).
- The server halves of every Act (areas B, D, E).
