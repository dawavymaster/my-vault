> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Security + perf review 2026-10-17 overhaul (roblox-reviewer, read-only)
1. HIGH UfoPlotServer.luau:686-687: Mystery eggs replicate the true Species/Rarity/Mutation/Size/SizeX as attributes on workspace.Runtime.Animals. Fix: set only the shell attributes while Mystery; reveal in the owner-only Fx at hatch.
2. MED UfoFuseServer.luau:152: Fuse never marks the mutation index. Fix: markFound(d, rec.Mutation, rec.Species) in the commit.
3. MED UfoHud.luau:1076-1170: the tint `orig` holds strong refs and `list` caches Decor across rebuilds. Fix: weak-keyed orig; clear list when the map changes.
4. LOW UfoServer.luau:1060-1075: Act calls prompt-only handlers directly. Fix: PROMPT_ONLY set or a proximity check.
5. LOW UfoServer.luau:842,850,866 + UfoShopServer.luau:92: `if noRandom[p]` fails open. Fix: F.noRandom(p).
6. LOW Deal kind defined twice (UfoServer:741 vs UfoPlotServer:1523): delete the UfoServer copy.
7. LOW: add --!strict to UfoFuseServer/UfoFreeRewardsServer/UfoEventServer/UfoPlotServer.
8. LOW (note) Free reward: one per alt account.
9. LOW (accepted) Escape from client positions, bounded.
10. LOW UfoHud.luau:1215-1231: apply() rebuilds the boards every second. Fix: redraw on change only.
Clean: rate limits, every Act has a handler, receipts idempotent, index claim flags before paying, free reward lock, Train distance, Board validation, server guardian, events no input, leave cleanup, UpdateAsync + session lock + BindToClose, odds + PolicyService.
