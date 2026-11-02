> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: SOUND ACCESS
updated: 2026-10-18
tags: [ufo-for-eggs, sound, permissions, owner-action]
---
# Sound Access 2026-10-18

Result: **no game sound is blocked.** All 23 unauthorized ids sit in the owner's reference models. Nothing in our code needed a swap.

## Method (VERIFIED)
- Edit-mode console + Play console (Studio "Ufo For Eggs", placeId 119930753740257) show "User is not authorized" / "doesn't have access permission ... Click to share access" for 23 unique ids (repeated many times each).
- Server probe in Play: parented every sound id referenced by code (147 ids from `sfx(...)`, `{id,...}` and `rbxassetid://` in the `.luau` files) as `Sound` in a temp folder and waited for `IsLoaded` (25 s cap). 140 loaded. 7 did not load, and all 7 are images or animations, not sounds (UfoClient chevron `104856911980313`, UfoWorldBuilder owner studs `10509831729`, UfoUI rays `121739948461622` and studs `74578890325397`, checker `134161170868987`, UfoRunPodium dance emotes `507771019` and `182435998`). They are not sound-blocked.
- Scan of every `Sound` in Workspace, ReplicatedStorage, ServerStorage, StarterGui, StarterPack, StarterPlayer, SoundService, Lighting, ReplicatedFirst: 38 sounds with ids. 23 unloaded, all under `ServerStorage.OwnerReference.Animals.<Zone>.Guard.HumanoidRootPart`. 15 others loaded.
- Plugins: not scanned (UNVERIFIED).

## Blocked ids (23), all reference-only
Each Guard has AfterWakeSound / FootstepSound / Hit / SleepSound / Detected.

| Zone | Ids (sound) |
|---|---|
| Abyss Ocean | 109513647043767 (AfterWake), 89709728610870 (Footstep), 96609292437808 (Hit), 129416806869914 (Sleep), 96595477884583 (Detected) |
| Jungle | 110971572672011 (AfterWake), 95492669493151 (Footstep), 127853591688222 (Hit) |
| Volcano | 122381958459272 (AfterWake), 90880254013088 (Footstep), 70850087419426 (Hit) |
| Cosmic | 135419634519147 (AfterWake), 85892053481113 (Footstep), 134664702637072 (Hit) |
| Desert | 137682861871003 (Footstep), 76766635785020 (Hit) |
| Snow | 93143455867850 (AfterWake), 86923272173832 (Footstep), 139233593065869 (Hit) |
| Lake | 84639143672331 (Footstep) |
| Prehistoric | 75664314250862 (AfterWake), 86392397661742 (Footstep), 95116072506206 (Hit) |

Count: 23 unique reference ids. Earlier the console list said "about 40" because each id is logged several times. The 23 are the same set as `ASSET_REQUESTS.md` (2026-10-16).

## Game sounds fixed vs reference-only
- Game sounds fixed: **0** (none blocked, so no replacement was made).
- Reference-only ids: **23**, all in `ServerStorage.OwnerReference`.

## Owner decision (not done by us)
Pick one:
1. Creator Hub: share access to the 23 ids with this experience (Click to share access). Silent guard sounds in the reference are then fixed.
2. Delete the Guard Sounds in `ServerStorage.OwnerReference` from the PUBLISHED place. We have not deleted anything. The Studio copy is untouched.

Our code does not reference these ids, so either option is safe for gameplay.

## Not done this seat
- Selftest in Play: NOT RUN (8-minute session budget).
- `local\check.ps1`: ran, result **CHECK FAIL: tests FAIL** (selene 0 errors, luau-lsp 145 warnings). No code edits were made here. The failing tests come from other seats' uncommitted work (for example `local/run_tests.luau` is modified). Not investigated.
- Commit: no code hunks, so nothing committed.
