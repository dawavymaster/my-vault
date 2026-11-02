> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# System Test A 2026-10-18 (PARTIAL)

Seat: system-test-a. Lock taken 00:19:55Z, released after save. Studio "Ufo For Eggs" (place 119930753740257), stayed on screen.

## Done
| Step | Result | Evidence |
|---|---|---|
| Install.luau (Edit, 55 files) | PASS | HttpEnabled false after |
| Selftest (server, fresh session) | PASS 592 | ServerStorage.UfoTest:Invoke("selftest") |
| Console scan during selftest | PASS with notes | see below |
| check.ps1 | CHECK PASS | Lune + selene 0 errors; luau-lsp 166 warnings (pre-existing) |
| Save | PASS | SaveStudio.ps1 sent |

## Not done (UNVERIFIED)
Tutorial start-to-finish, Thrust/Speed stand buys (cash + Robux prompt cancel), launch meter/timing/assist, flight + landings per zone, egg pickup, escape (keyboard + GO-flag), guardian chase, instant catch, "Caught!", run-1 shield, egg carry home, placement (ghost green/red, cap 6/14), growing, hatching (normal/SKIP/Golden), pen + income, rebirth, zone unlocks. Fresh-profile (`reset`) and mid-game (`tutdone`) runs not executed in this session. No shots V57_A_* taken. No fixes made.

## Console findings (open)
1. Many "User is not authorized to access Asset" errors for sound ids (e.g. 129416806869914, 96595477884583). The experience lacks permission for these assets. Needs owner: share access or swap ids (Sound IDs 2026-10-17.md).
2. A third-party script loaded at play start: `cloud_2971874773.Atmos.PluginUpdates` / `Atmos.Script` ("Requiring asset 6738245247"). Not ours. Must be scanned for code injection and removed if it is a leftover from a Creator Store model.
3. UIBlox "FoundationProvider not found" warnings: pre-existing, harmless so far.
4. luau-lsp: 166 type warnings (e.g. Key 'StateRE' not found in table 'U' at UfoClient.luau:41). Not from this session; untouched.

Selftest run log lines (expected, from the selftests): product refusal, anti-cheat, analytics-plan rejects, forced run resets.
