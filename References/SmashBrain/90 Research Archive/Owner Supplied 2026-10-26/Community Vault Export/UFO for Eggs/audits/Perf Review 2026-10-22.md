> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Perf Review 2026-10-22 (read-only, phone focus)

Method: grep of Heartbeat / RenderStepped / Connect / Fire* / per-Player tables, plus reading the hot loops. Nothing was run in Studio, so instance counts are estimates from the code's own budgets. Verify with `perf:` / `perfsrv:` in UfoVisClient / UfoVisServer. Impact: H = visible on phones now, M = measurable, L = hygiene.

Already good (leave alone): UfoAlive (ONE Heartbeat at 20 Hz on phones, BulkMoveTo, distance cull, parts cap 500), UfoPetWalk (ONE Heartbeat, LOD bands), UfoRun movers (30 Hz BulkMoveTo, culled), UfoShop falling icons (30 Hz, hidden off-screen), the per-run janitor in UfoRun / UfoEscape, and Player-keyed server tables (cleared on leave or weak-keyed).

## Instance, particle and remote estimates
- World (UfoWorldBuilder): the code's own budget is **<= 13,000 parts** (lines 776-792) over 9 zones, STRIP_END 12,750 studs. Wall tops and props are 2-12 parts each. Paving (H.paving, line 1682) is a grid of Parts per zone border.
- `workspace.StreamingEnabled = H.STREAMING = false` (WorldBuilder 2946), so a phone holds all ~13k parts plus 5 plots resident at once. Biggest memory risk. Blocked on ReplicationFocus.
- Plots: 5 plots x 12 pets = ~60 animals x ~20-60 parts = about 1.2k-3.6k parts. Walking is LOD'd, but the parts exist.
- Particles: only 1-2 fixed world emitters (fountain 5/s; firefly motes follow the camera). Auras capped at 10 on phones (Pure.budget), plot sparkles capped at 6 (PL.SPARKLE_MAX), run streaks up to 40/s. No Beam instance spam: one tutorial Beam in UfoClient (the "Beam" hits in WorldBuilder are Parts named Beam).
- Remote rates: Escape state FireServer at PACKET_HZ = 15 (UfoEscape 411); Snap one client at G.HZ; Ghosts FireAllClients at 10 Hz only with more than 1 player; Cash Fx 1 Hz per player; State pushes coalesced via the dirty flag. All sane.

## Ranked findings, grouped by file ownership

### World / map (UfoWorldBuilder, UfoAlive owner)
| impact | file:line | issue | fix | effort |
|---|---|---|---|---|
| H | UfoWorldBuilder.luau:2946 (H.STREAMING=false) | ~13k parts resident on every phone all session; client memory and draw set scale with the 12,750-stud strip | Do the planned fix: player.ReplicationFocus follows the run in UfoRunServer, then STREAMING=true (Target 512 / Min 128). Until then, Atomic streaming for far zones 7-9 is not possible while off, so cut far-zone wall-top density. | L |
| M | UfoWorldBuilder.luau:1682-1692 (H.paving) | One Part per paving cell at every zone border x 9 zones | One slab plus baked checker texture, or larger H.PAVE_CELL on phones | M |
| L | UfoWorldBuilder.luau:2947-2949 | Whole-world GetDescendants pass to set MaterialVariant (build time only) | Set it inside H.P / H.deco, no second pass | S |
| L | UfoWorldBuilder.luau:1863 | Fountain emitter always on, not distance-gated | Add to UfoAlive emitter gating | S |

### Client frame loops (UfoHud, UfoUI, UfoClient, UfoRun, UfoPlace, UfoCarryArms owner)
| impact | file:line | issue | fix | effort |
|---|---|---|---|---|
| H | UfoHud.luau:708 | RenderStepped all session; while the money number eases it builds a string (concat, U.short, floor) and sets .Text every frame | Heartbeat at 15-20 Hz and set Text only when the rounded integer changes | S - FIXED 2026-10-22 |
| M | UfoHud.luau:384, 506, 1403 | 3 more permanent RenderStepped animators (rebirth pulse, offer bob, bar rim shine): os.clock + sin + property writes every frame | Merge into ONE shared UI-anim Heartbeat at 30 Hz that early-outs when nothing is visible, or looping tweens | M - FIXED 2026-10-22 |
| M | UfoClient.luau:677-713 | Tutorial guide RenderStepped: ~6 Vector3 and ~4 CFrame allocations per frame plus CurrentCamera lookup and spotlight() | Connect only while a goal exists, 30 Hz, cache camera | S - FIXED 2026-10-22 |
| M | UfoClient.luau:676, 640-669 | goalTick every 0.2 s: FindFirstChild, groundAt Raycast, tween creation | Run on state/tutorial change, cache the raycast while stationary | M - FIXED 2026-10-22 |
| M | UfoRun.luau:1862-1895 | Permanent Heartbeat for the Launch button: FindFirstChildOfClass x2 + os.clock per frame; GetDescendants when the label is nil | Cache UIScale/UIGradient at hook time; use a looping tween for the shine | S |
| M | UfoRun.luau:284, 771 | Cabin copy does a whole-Model PivotTo per frame (RenderStepped) | Weld the copy to the UFO, or move to PreSimulation after the UFO moves | M |
| L | UfoCarryArms.luau:64 | Heartbeat over all players calling GetAttribute each frame; state[ch] leaks if a character is destroyed while carrying | GetAttributeChangedSignal per character; clear on ch.Destroying | S |
| L | UfoUI.luau:1450 | workspace:GetDescendants() (13k) at join for ProximityPrompt style, then permanent DescendantAdded | CollectionService tag or chunked pass | S |
| L | UfoHelperClient.luau:107 | Helper bob PivotTo every frame | 30 Hz is enough | S |
| L | UfoUISound.luau:437 | BindToRenderStep("UfoShake") stays bound | Bind only while shaking | S |

### Server loops and network (UfoServer, UfoPlotServer, UfoRunServer, UfoGuardianServer owner)
| impact | file:line | issue | fix | effort |
|---|---|---|---|---|
| M | UfoServer.luau:925 | F.pushNow rebuilds the full F.view(p) State plus pushDeadlines per push | Per-player min interval (0.25 s) or deltas; find burst callers with perfsrv: | M |
| M | UfoPlotServer.luau:2168-2185 | 1 Hz income loop: 2 pcalls + a Cash FireClient per player per second | Send Cash only when the client cannot predict it (client extrapolates CashPerSec); every 2-3 s | S |
| M | UfoRunServer.luau:227-232 | Ghost loop builds a fresh list + a pcall closure every 0.1 s | Confirm ghostR is UnreliableRemoteEvent, hoist the closure, reuse the table | S |
| L | UfoGuardianServer.luau:122 | Snap is a 7-key dictionary per tick | Pack as array/buffer like S.packEscape | S |
| L | UfoPlotServer.luau:2208-2220 | Void check every 0.5 s with FindFirstChild x2 per player | Cache from CharacterAdded (P.charConn) | S |
| L | UfoPlotServer.luau:2222-2228 | P.scan every 10 s forever | Event-driven, 60 s fallback | S |
| L | UfoServer.luau:1919-1931 | Two 60 s loops (autosave spawns a thread per player) | Merge into one loop | S |

### Memory / leaks (mostly clean)
- Cleared on leave: profiles, ownsPass, noRandom, policyKnown, receiptUnsaved, sessionStart, sessionOf, lastAct, burst, dirty, cheatPts, cheatLog, F.PUSH.* (UfoServer 1900-1917); runs, lastEnd, forceBand, padOverride, suspect, saveAt, ghostOf (UfoRunServer 623-624); plot tables (UfoPlotServer 2202). P.econAcc and P.seen are weak-keyed.
- Possible leak (L, S): `R.savePending[p]` is only cleared inside the save callback (UfoRunServer 131). Add `R.savePending[p] = nil` at line 623. Also check `P.warned` (no removal path found).
- Client: run and escape connections go through the janitor; UfoHatch popBase is weak-keyed; permanent module Heartbeats (UfoUI rainbow, UfoPetWalk, UfoAlive, UfoShop) are intentional singletons.

## Top-6 order
1. Streaming OFF, ~13k parts resident (UfoWorldBuilder 2946).
2. UfoHud 708 per-frame money text rebuild.
3. 4 always-on UfoHud RenderStepped animators.
4. UfoClient 677 tutorial guide per-frame allocations plus 0.2 s poll.
5. UfoServer 925 full-State rebuild per push; Cash FireClient 1 Hz per player.
6. Paving per-cell Parts (WorldBuilder 1682).
