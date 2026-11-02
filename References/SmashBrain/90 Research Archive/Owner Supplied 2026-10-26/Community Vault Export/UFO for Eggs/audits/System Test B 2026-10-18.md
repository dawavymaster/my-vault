> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# System Test B (META SYSTEMS) 2026-10-18

Status: PARTIAL. Session cap (8 min) reached after install + selftest. Only the items below were run.

## Done this session
| Item | Expected | Actual | Evidence |
|---|---|---|---|
| studio.lock taken after `studio.next` cleared | Lock taken only when free | Taken 00:11:53Z, released after save | Bash lock file |
| Install (Install.luau, Edit) | 55 files, HttpEnabled false | ok, 55 files, HttpEnabled false | VERIFIED (Studio Edit run) |
| Selftest (ServerStorage.UfoTest "selftest") | PASS | PASS 592 | VERIFIED (Studio Play, Server) |
| Console after Play | No new errors | Only pre-existing asset-permission and UIBlox warnings; "[Analytics] not in Analytics Plan" and "product refused" lines come from selftest's deliberate bad inputs | VERIFIED (get_console_output) |
| Save | Saved | SaveStudio sent | VERIFIED |

## NOT tested yet (UNVERIFIED)
- Index (claims per animal/mutation, rewards, counts)
- Fuse
- Sell
- Daily wheel (free spin, countdown, paid spin prompt cancel, odds)
- Daily rewards
- Playtime gifts
- Free Rewards (Group gate)
- Quests (stand-buy quest replacing Train60)
- Level rewards
- Events (start/end, tint, Lighting restore, tokens +2/+1, event egg claim)
- Boosts and timers
- Offline earnings + Welcome back (Claim, Robux x3 prompt cancel)
- Weight/gender tags
- Leaderboards (world boards, default Roblox board Money/Rebirths/Thrust)
- Settings (music, SFX, ReducedMotion)
- Update Log
- VIP tag + trail (Studio helper grant)
- Exploit spam on remotes for each system
- Screenshots `Screenshots\V57_B_*` (none taken)

## Bugs found
None yet.
