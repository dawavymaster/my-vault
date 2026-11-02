> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SDD ledger - plan: Plans/2026-10-02-build-a-nest-v2.md

- Setup: Ruling: no git worktree/commits - the vault isn't a git repo and the game lives in Roblox Studio. The progress record is this file, the "tests" are the Studio selftest hook (ServerStorage.NestTest:Invoke("selftest")) plus play-tests - cost if wrong: no per-task diff history (the vault files are the source).
- Pre-flight: Task 2 consumes Task 1's C.* functions; Task 4 consumes Task 2's attributes/remotes; Task 2 consumes Task 3's plot part names (BuildArea, CollectPad, UpgradeSpot, Stand). The names are fixed in the plan, so there's no conflict.
- Task 1: complete (NestConfig rewritten; tests: NestTest selftest pure-math checks → pass)
- Task 1: Ruling: added C.CellPosition / C.NextBuy / C.WindowStock to config (not named in the plan) so server and client share one formula - cost if wrong: none (pure functions).
- Task 3: complete (NestWorldBuilder: plot tree removed, BuildArea/CollectPad/UpgradeSpot/Stand/SignSpot added; built "v2: 6 plots")
- Task 2: complete (NestServer rewritten; selftest 22 → 23 checks, 0 failed after fixes)
- Task 2: Ruling: area.LookVector bug caught by selftest (RED: "LookVector is not a valid member") → area.CFrame.LookVector (GREEN).
- Task 2: Ruling: selftest pickup expectation was wrong (7 vs 8) - the test was wrong, not the code; fixed the test.
- Task 2: Ruling: Studio-only "give" test command added to build a late-game nest for screenshots - cost if wrong: none (IsStudio only).
- Task 4: complete (NestClient rewritten; played as a new player: collect +$100 → UPGRADES → Build spotlight → tap cell → +$2/s, all under 30 s)
- Task 4: Ruling: money formatter rounded $999.96M up to "$1000M" → round down per unit. Test "money never rounds up a unit" RED ($1000M) → GREEN.
- Task 4: Ruling: UI lists needed SortOrder=LayoutOrder (buttons showed in name order) - fixed.
- Task 4: Ruling: tutorial spotlight was offset by the top-bar inset → add GuiInset.
- Task 5: install via http server, selftest 23/23, console clean. Final review: roblox-reviewer (opus) dispatched.
- Final review (roblox-reviewer, opus): 0 Critical, 6 Important, 14 Minor.
- Final: fixed I1 padded cell key ("01,1") bypassed the stack limit - test "padded cell key refused" added, suite 24/24
- Final: fixed I2 golden eggs now anchored + tweened by the server (clients can't drag them)
- Final: fixed I3/I4 BindToClose waits for leave-saves; autosave skips players who are leaving
- Final: fixed I5 nest rebuild debounced to 2/s (Place/Pickup spam can't lag the server)
- Final: fixed I6 build-tap raycast ignores characters
- Final: fixed M1 offline cash ignores the temporary Mega boost
- Final: minor (deferred): M2 multi-touch tap tracking, M3 save() reports success when lock lost, M4 receipts list grows, M5 Studio lock after quick re-test, M6 Collect remote from anywhere, M7 non-table save value, M8 Max Players must be 6, M9 selftest restore in pcall, M10/M11 per-frame client work, M12 leaderboard height column, M13 east/west island edges unfenced, M14 --!strict
