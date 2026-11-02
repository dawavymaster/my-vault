> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Claude Technical Notes

The detailed working notes I use (more technical than the other notes). You don't need to read these.

## Place
- Studio place "+1 Anime Awakening", placeId 70614926971178, universe 10767673359.
- World 1 stages: `Workspace.Worlds.World01.Stages.StageNN`, route runs +X from the lobby (centre Z 7.5, ground Y 4). World 2: `Worlds.World02` (Lobby + Stages), +3000 Z. Boss Arena at z ≈ -3000. World 1 lobby is `Workspace."Spawn Lobby"`.
- Helper `ReplicatedStorage.AnimeGame.Worlds`: Lobby(i), Stages(i), SpawnCFrame, All/Multi.
- StreamingEnabled is on.

## Data and balance
- `GameBalance`: Stages / Stages2, Characters, Bags (PassOf links W2 bags to W1 passes), Eggs, PremiumEggs, RebirthLevel (10/20/32 then 40+3(k-3) to 10, then 61+(k-10)), LevelBase 50 × 1.25, Monetization, Quests (QuestRewardMultiples 0.2-0.5), DailyRewards, PlaytimeRewards, ServerBosses (QueueSeconds 30, Scale 2.6, FirstSpawn/Interval 600), ExclusivePet FactorOfBest 3, PowerBoostBase().
- Profile fields: Strength, Wins, Rebirths, Characters, EquippedCharacter, Pets, EquippedPets, Boosts, Potions, Items, EquippedItems, Upgrades, Settings, Stats, QuestTiers, BestStage/BestStage2, World, TutorialDone, TutorialSkipped, ReviveCredits, RevengeCredits, Census.
- `RS.AnimeGame.Format` is the only number formatter. No new number formats, no save migration.

## Key scripts
- Server: Core (Action handler with per-action rate limits, State sender, Hurt/Down/Revive), Stages (S.Tick every 0.1 s from Bootstrap; walk-in runs; win pad; Return streams lobby first), ServerBosses, Purchases (register(key,id,grant), ProcessReceipt, Studio grants free when id 0), TrainingPasses (bag passes, SpeedPass, AutoRebirth loop), MoveReplication, CharacterPodiumEquip (Core.Morph; adds Animator), PetPopulation, Leaderboards, Funnels.
- Client: AnimeGameClient (menus via OpenUI; refresh(); tapConnect; countTo; bigText), LobbyHUD + UI.ReferenceHUD (surface() tiles, place() layouts), TrainingCombatClient, BossClient, ReviveClient, WorldsClient, TutorialClient, NextGoalClient, WinPadClient, PetFollowClient (welds, outline budget 24), ButtonJuiceClient, CharacterShowcaseClient, RewardPadDashes.
- Pets: `ServerStorage."Claude Assets".PetBuilder` (ell, rbox, plate, tri, eyes, catMouth) + `PetRecipes` (R.Pets table, R.Build, R.Loose check). Rebuild: clone both into a temp folder, require, Build, scale to old height, replace in RS.Pets.
- Map tools: `"Claude Assets".StageBuilder`, `StageThemes`, `SnowThemes`.
- Portals: built with `.tools/PortalBuilder.luau` in this vault (themes Ice / Void). `Portal` part = server trigger box (ServerBosses) and holds the SurfaceGuis (`Vortex` CanvasGroup with `Swirl`/`Swirl2` images, `Title`, `Status`). WorldsClient `portalFX` spins the swirls + shimmer only within 160 studs of the camera.

## Testing
- `ServerStorage.StudioTestHook` (Studio only) commands: ready, set, get, action, run, clear, boss, hurt, products, grant, feedback, selftest (340), calctest (67), systemtest (33), prompt (key) -> false when blocked.
- If execute_luau can't invoke the hook ("Capabilities" error), set ServerStorage attribute `RunTests` = `set|["TutorialDone",true];selftest;calctest;systemtest` on the Server and read `TestResult`.
- UI: `user_mouse_input` with instance paths (e.g. `LocalPlayer.PlayerGui.LobbyHUD.ReferenceHUD.Menu.Pets`). The tutorial Skip needs two clicks within 3 s. Daily Rewards pops up after skipping.
- Screenshots: screen_capture works in Play and Edit (a Scriptable camera helps).

## Pipelines
- Custom images: draw with Python/PIL, serve with `python -m http.server 8765`, Studio MCP `upload_image`.
- Cut-outs: rembg isnet-anime model.
- Analytics: Claude in Chrome on create.roblox.com (logged in as ezeefu4). Dashboard products: Monetization > Developer products / Passes; turn managed pricing off so prices match the HUD.

## Rules recap
See [[Design Rules]] and [[Lessons Learned]].

## Paid random items (2026-10-02)
- `GameBalance`: `EggWeights(pool, lucky)` (luck = 2x every entry except pool[1]), `EggOdds`, `OddsText` (up to 4 decimals), `OddsRoundingNote`, `IsPaidRandomKey(key)`, `PaidRandomBlockedText`. Core.EggWeights calls B.EggWeights, so rolls and labels always match.
- Purchases: `checkPolicy` sets the `PaidRandomBlocked` player attribute. If PolicyService fails, it assumes restricted and retries. `P.Blocked(p,key)` runs in `P.Prompt` and the StarterPack pass prompt.
- Core sets the `LuckUntil` attribute (os.time) when a Luck potion is used and on join. The clients (EggPopupClient, LobbyHUD store) check it every second against `workspace:GetServerTimeNow()`.
- The LobbyHUD store rebuilds on resize, so `oddsLabels` and its loop live at the top of the script (`table.clear` per build).
- Screen captures don't show the EggPopup BillboardGui. To see it, clone `Root` into a temporary ScreenGui.
- Display names are only `Name` fields: GameBalance Characters/ServerBosses/Items, the world `Equip<Id>` prompt ObjectText and `ExclusiveTitle.CharacterName` labels. Ids/Keys never change.

## Installing long scripts fast (2026-10-02)
Serve the vault folder with `python -m http.server 8766`. Then in Studio Edit mode (execute_luau): `HttpService.HttpEnabled = true`, `GetAsync('http://localhost:8766/File.luau', true)` into each script's `.Source`, then `HttpEnabled = false`. This avoids pasting 20 KB through the tool and keeps the vault files the source of truth. Stop the python server afterwards.


## Build a Nest install (2026-10-02 Update 1)
- Serve `.tools` with `python -m http.server 8766 --bind 127.0.0.1`. In Edit mode (execute_luau): HttpEnabled on, GetAsync `BuildANest/NestConfig.luau`, `NestServer.luau`, `NestClient.luau`, `NestLoading.luau` (ReplicatedFirst) into `.Source`, and run the map with `loadstring(GetAsync("NestWorldBuilder.luau"))()` (loadstring works in the plugin context). HttpEnabled off. Compare byte sizes with `wc -c`.
- Before every install: `python .tools/comment_scan.py` (flags `--` comments on lines whose statement continues).
- Studio MCP input: 3D clicks use screenshot coordinates; GUI buttons are easiest by `instance_path` (`LocalPlayer.PlayerGui.NestHUD.Frame.Tools.Build`). ProximityPrompts need keyDown, wait 200 ms, keyUp.
- Saving the place for the owner: send Ctrl+S to the Studio window from PowerShell (see the save note in Lessons/this file). Save to Roblox does not publish; the owner still republishes.

## Roblox Open Cloud key (2026-10-09)
- File: `C:\Users\<user>\roblox_blender_key.txt` (OUTSIDE the vault - never copy it into Notes, never print it; read it only in code as the `x-api-key` header).
- Owner: user 3744109040 (personal account, not the Swoozy group). Permissions: assets read/write + asset-permissions write (Blender uploads). Tested 2026-10-09: GET assets/v1/assets/<id> = 200.
- Upload flow: Blender -> export FBX -> POST https://apis.roblox.com/assets/v1/assets (multipart: request JSON {assetType:"Model", displayName, description, creationContext:{creator:{userId:"3744109040"}}} + fileContent) -> poll the returned operation (GET assets/v1/operations/<id>) until done -> assetId -> insert in Studio (InsertService:LoadAsset in Edit, or the Studio MCP insert_asset tool).

## Local dev tools (installed 2026-10-10, owner: "install whichever would actually help")
- `C:\Users\<user>\tools\bin\`: lune.exe 0.10.5 (Luau runtime - run sims/tests without Studio), selene.exe 0.32.0 (linter), stylua.exe 2.6.0 (formatter - only for new files). Downloaded from the official GitHub releases (lune-org/lune, Kampfkarren/selene, JohnnyMorganz/StyLua); zip sizes matched the GitHub API.
- Not set up (need the owner's own accounts): Kaggle API token (free GPU image->3D), Cloudflare Workers AI token (free image generation).

## Local checks before Studio (Egg VS Egg, 2026-10-10)
- Run: `powershell -ExecutionPolicy Bypass -File "C:\Users\<user>\Notes\Roblox\.tools\EggVsEgg\local\check.ps1"` (add `fast` to skip the ~10 s sim). Prints the win-rate table, then one line `CHECK PASS|FAIL: tests ..., selene N errors`; exit 0/1.
- `local/run_tests.luau` (Lune): fake `game` whose ReplicatedStorage children are proxies for `<name>.luau` (`.Source`, `require`), Roblox datatypes from `@lune/roblox`, `loadstring` = `luau.load`, `task.wait` no-op, and `Random` = Roblox/Luau PCG32 written in Luau (checked bit-for-bit against Luau's math.random). Runs **EggSimTest.luau unchanged** - same seeds give the same numbers as Studio (PASS 51205, Common 43.5 .. Secret 66.2, matching the 2026-10-10 changelog). Suite `config`: odds sum 1, RollIncubator valid + seeded, LevelRewardFor / DailyStore / DailyCosmetics / QuestsOf deterministic, every Pass/Product Id is a number and equals `product_ids.json`, EggParts <= 40 parts with sane sizes for every egg (+ Mood#1/2) x phase x crack x scale.
- `local/selene.toml` (run from `local/`, uses `local/roblox.yml`): only real-bug lints are on (undefined/global vars, wrong std arg counts, unused results of pure calls, duplicate keys, ...); style lints are off. Selene's Roblox std does NOT flag bare `wait()/spawn()/delay()`.
- Only Studio can test: Instances/UI, remotes, DataStores, the server selftest. Use local checks first, Studio second.
- `.tools/EggVsEgg/.stylua.toml` is for NEW files only - never run stylua over existing Egg*.luau (rewrites every file under other agents).

## More keys (2026-10-10) - paths only, never print values
- Kaggle API token: `C:\Users\<user>\.kaggle\kaggle.json` - the file holds a raw new-style token (37 chars, not the old JSON); it works as `Authorization: Bearer <token>` on the Kaggle API (also env KAGGLE_API_TOKEN for the kaggle CLI). Free GPU ~30 h/week for image->3D.
- Cloudflare Workers AI: `C:\Users\<user>\cloudflare_ai.txt` = token line (starts `cfut_`) + 32-hex Account ID line. Image gen tested OK 2026-10-10: POST /client/v4/accounts/<id>/ai/run/@cf/black-forest-labs/flux-1-schnell {prompt, steps:4} -> result.image (base64 JPEG). Free tier.
- Roblox GROUP Open Cloud key (Swoozy Games): `C:\Users\<user>\roblox_group_key.txt` - assets + asset-permissions. Verified: asset read 200. Egg VS Egg is now group-owned, so group uploads need no extra permission grant.

## Opening Studio without the owner (2026-10-10)
- `.tools\OpenStudio.ps1 -PlaceId <id> -UniverseId <id> -TitleWord "<window word>" -Minimize` uses the official `roblox-studio:1+launchmode:edit+task:EditPlace+placeId:...+universeId:...` link. Skips if that place is already open; -Minimize hides it once loaded. Egg VS Egg: PlaceId 97016256678872, UniverseId 10769687650, TitleWord "Egg VS Egg". Studio must already be signed in. Agents: if list_roblox_studios shows no Egg VS Egg, run this, wait ~1 min, then list again.

## Claude Code hooks (owner OK 2026-10-10)
- `.claude/settings.json` (this vault): PostToolUse Edit/Write -> `.tools/hooks/post_luau.py` runs `<Game>/local/check.ps1 fast` after any `.tools/<Game>/*.luau` edit; FAIL -> exit 2 so the agent sees it (another agent may be mid-edit - re-run before blaming).
- PreToolUse Bash/PowerShell/Studio MCP -> `.tools/hooks/no_publish.py` blocks Open Cloud place publish, SavePlaceAsync/PublishToRoblox, Alt+P. Only when the owner says publish: create `.tools/hooks/allow_publish`, publish, delete it.

## Studio MCP extra tools 2026-10-10
- Wired into skills: roblox-map-checker + roblox-ui-checker (scenario run: spawn -> each pad/machine with `character_navigation`; `search_game_tree` / `inspect_instance` / `script_grep` instead of big `execute_luau` dumps), swoozy-game-template + roblox-3d-pipeline (same lookups + procedural props/materials section, always scan inserted results for scripts).
- `subagent` types in this Studio build: `explore`, `screen_capture`, `unit_test` - **no `playtest` yet** (docs/news mention it as beta). Roblox `skill` guides: rbx-device-simulator-lua, rbx-scene-analysis, rbx-debug, rbx-perf-profiling, rbx-unit-test, rbx-docs-search, rbx-create-skill.
- `search_game_tree` needs `datamodel_type` (Edit rejected in play; Client/Server then). `script_grep` caps at 50 hits. `character_navigation` is Client-only, accepts `instance_path` or x/y/z, speed 0.1-10.
- Proof (Egg VS Egg, Play, ~3 min): spawn -> Board1.PadA, EggMachines, Portal2v2.Pad, Board11.PadB2 all reached (0.7 studs off). No stuck spots, no game errors. Gotchas: navigation **always returns "Success"**, check the position yourself; a board PadA/PadB starts a 1v1 (WalkSpeed 0), so the next walk silently goes nowhere - respawn (`Humanoid.Health = 0` on Client) first. Model target = bounding-box centre. Console also showed the third-party Atmos plugin requiring asset 6738245247 (its update check, not the game).
- Generators (`generate_procedural_model` async + `wait_job_finished`, `generate_material`, `generate_texture` replaces in place, `segment_mesh`): not run in the proof. Procedural models are **scripted** and auto-insert into Workspace - throwaway folder, scan scripts, delete leftovers.

## Studio off-screen (2026-10-10)
- Owner: Studio must never pop up on his monitor. `OpenStudio.ps1 -Minimize` now parks every Studio window at (-20000,-20000) the moment it appears (0.3 s poll, no activate). `StudioOffscreen.ps1 [-TitleWord] [-Minimize]` parks or minimizes an open one. A parked window still renders, so screen_capture works (tested) - no more restoring it on screen.
- Click-to-show (owner: "i wanna see the project if i click to open it but it shouldnt open randomly"): `.tools/StudioWatch.ps1` runs hidden (OpenStudio.ps1 starts it). When a Studio window becomes the foreground window while parked off-screen, the owner clicked it (taskbar / alt-tab) -> it moves on-screen maximized. SaveStudio.ps1 writes `.tools/studio_save.flag` while it focuses Studio for Ctrl+S, so the watcher ignores saves; it also un-minimizes off-screen. StudioOffscreen.ps1 leaves the window alone when the owner has it on screen. Tested: save keeps it at -20000.
