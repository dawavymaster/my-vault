> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Scripting and Architecture

How to write Luau and structure a Roblox game so it works, stays fast and is easy to change. Checked 2026-10-02.

Related: [[Security and Anti-Exploit]], [[Data and Saving]], [[Performance and Optimization]], [[Studio Workflow and Tools]], [[Testing and QA]], Current Engine, Claude Technical Notes, Lessons Learned.

## Luau essentials (modern style)
- **task library, always.** `task.wait(s)`, `task.spawn(f, ...)` (runs now), `task.defer(f, ...)` (runs at end of this frame's resumption cycle), `task.delay(s, f, ...)`, `task.cancel(thread)`. Never use the old globals `wait()`, `spawn()`, `delay()` - they throttle and are imprecise.
- **String interpolation:** `` `Wins: {wins}` `` (backticks). Cannot contain a `{` without escaping (`\{`).
- **Generalized iteration:** `for k, v in t do` works on any table (no `pairs`/`ipairs` needed). Arrays still iterate in order 1..n.
- **if-expressions:** `local label = if n == 1 then "pet" else "pets"`.
- **Compound assignment:** `x += 1`, `s ..= "!"`.
- **`continue`** exists in loops.
- **buffer** type: fixed-size raw bytes. `buffer.create(n)`, `buffer.writeu8/u16/u32/f32/f64/string`, `buffer.readu8...`. Use for compact networking and big save blobs. Remotes send buffers compactly.
- **Integer division:** `a // b`.
- **Attributes on functions:** `@native` (compile that function natively, server-heavy math only), `@deprecated`. `--!native` at the top does the whole script. Only helps CPU-heavy code; does nothing for code that mostly calls Roblox APIs.
- **Luau classes:** an RFC landed in Aug 2026 but it is not on by default. Do not use yet; keep using plain tables + metatables or modules.

### Types
- Put `--!strict` at the top of new ModuleScripts. `--!nonstrict` is the default; `--!nocheck` turns checking off.
- The **New Type Solver** is generally released (late 2025; beta toggle removed Jan 2026). It adds type functions, `read`/`write` property modifiers, fewer false warnings.
- Common pattern - narrow `Instance?` results:
```lua
--!strict
local part = workspace:FindFirstChild("Pad")
if part and part:IsA("BasePart") then
	part.Color = Color3.new(1, 1, 0)
end
```
- `:: Type` is a cast. Avoid `:: any` except at untrusted boundaries (remote args), where you validate anyway.

### Hard limits and gotchas
- **~200 local variables per function.** Error: `Out of local registers when trying to allocate ... registers: exceeded limit`. Big client scripts hit this. Fix: group values into tables (`local UI = {}; UI.title = ...`), split into ModuleScripts, or wrap sections in `do ... end` blocks so locals are freed.
- **Upvalue limit (~200 per function)** - a function capturing too many outer locals fails to compile. Same fix: tables/modules.
- **Mid-line `--` comments.** Anything after `--` to the end of the line is a comment. If code is pasted/edited so that code follows a comment on the same line, it silently becomes a comment. This broke the whole Worlds menu once (Lessons Learned). After any edit, check the console for compile errors and run tests.
- **`local function X` vs `function X`.** When inserting code before a function, check whether it is `local function`; inserting text between `local` and `function` broke a whole client script once.
- `#t` is only reliable on arrays without holes. Setting `t[i] = nil` in the middle makes `#` undefined - use `table.remove`.
- Numbers are doubles: exact integers only up to 2^53 (~9e15). Simulator stats beyond that lose precision - store big numbers as mantissa/exponent if you need more.
- `table.freeze(t)` for constant config tables (catches accidental writes).
- Mixed tables (array + string keys, or number keys with holes) do NOT survive remotes or data stores properly. Keep tables either pure array or pure string-keyed.
- `tostring(nil)` is fine, but `"x" .. nil` errors. Use interpolation, which handles nil.

## Client/server model
- The **server** owns the truth: data, currency, damage, rewards, purchases. The **client** owns its input, camera, UI, local effects and its own character physics (see [[Security and Anti-Exploit]]).
- Changes made on the client to shared instances do **not** replicate to the server (FilteringEnabled is always on). Changes on the server replicate to all clients.
- With **StreamingEnabled** (on in our game; required for Server Authority), the client may not have far parts loaded. Use `WaitForChild` with timeouts, `Player:RequestStreamAroundAsync(pos)` before teleports, and `ModelStreamingMode = Persistent` for models the client must always see.

## Where scripts run
| Place | Runs | Use for |
|---|---|---|
| ServerScriptService | Server `Script` | All game logic, saving, purchases |
| ServerStorage | Nothing runs; server-only storage | Server modules, templates, secrets |
| ReplicatedStorage | Nothing runs; visible to both | Shared modules, remotes, config, assets |
| ReplicatedFirst | Client, before everything | Loading screen only |
| StarterPlayerScripts | `LocalScript`, once per join | Client controllers (input, UI logic) |
| StarterCharacterScripts | Copied into each new character | Per-character logic (resets on death) |
| StarterGui | Copied into PlayerGui | ScreenGuis (+ LocalScripts inside) |
| Workspace | `Script` (server) | Avoid; prefer tagged objects + one manager |
- **RunContext**: a `Script` with `RunContext = Client` runs on the client from anywhere (even Workspace/ReplicatedStorage); `Server` runs on the server; `Legacy` = old behavior by location. Useful but makes it harder to see where code runs; keep the table above as the default.
- Never put server secrets (admin lists, webhook URLs, reward tables you don't want leaked) in ReplicatedStorage: exploiters can read everything replicated, including all LocalScript/ModuleScript source sent to clients.

## Architecture for simulators
- **One bootstrap Script per side** that requires ModuleScripts ("services" on server, "controllers" on client). Avoid dozens of independent Scripts that race each other.
```lua
-- ServerScriptService/Bootstrap.server.lua
local Services = script.Parent.Services
local order = { "Data", "Core", "Stages", "Pets", "Purchases" }
local loaded = {}
for _, name in order do
	loaded[name] = require(Services[name])
end
for _, name in order do
	local s = loaded[name]
	if s.Start then task.spawn(s.Start, s) end
end
```
- **Config modules** in ReplicatedStorage (like our `GameBalance`): all numbers in one place, read by both sides. Client reads for display only; server recomputes everything.
- **One number formatter** (our `RS.AnimeGame.Format`). Never write a second one.
- **Pure logic modules** (formulas: cost of rebirth, egg odds) with no Instance access - easy to test with self-tests (see [[Testing and QA]]).
- Avoid `_G` / `shared`. Use `require`. Circular requires deadlock (`Requested module was required recursively`) - break the cycle by passing references in `Start` or using a small shared signal module.
- A ModuleScript runs once per environment (server and each client have separate copies). `require` caches.
- Single "state" push: the server sends the player's state (or diffs) to the client; client UI renders from that. Version fields (like our `PetsVer`) cut traffic, but **always support a full resync** request.

## Remotes
- **RemoteEvent** - one-way, ordered, reliable. `FireServer(...)`, `FireClient(p, ...)`, `FireAllClients(...)`. Default choice.
- **UnreliableRemoteEvent** - may drop/reorder; payload limit ~1000 bytes (measured ~900). For frequent cosmetic updates (positions, VFX triggers). Never for currency/state.
- **RemoteFunction** - request/response, yields. Client->server `InvokeServer` is OK for "ask the server" calls. **Never `InvokeClient`** from the server: a client can hang it forever or error.
- **BindableEvent/BindableFunction** - same-side communication. Prefer a Signal module (GoodSignal / LemonSignal) or direct module calls; Bindables deep-copy tables and are slower.
- What can be sent: nil, booleans, numbers, strings, buffers, tables (pure arrays or string-keyed), Instances (arrive as nil if the receiver can't see them), Roblox datatypes (Vector3, CFrame, Color3...). Functions and metatables are stripped. Non-string keys in dictionaries are converted to strings.
- **Events fired before any listener connects are queued, and the whole queue goes to the first listener that connects.** If two client scripts listen to the same remote, one can "steal" the early events. Fix: one listener per remote that redistributes, or a resync request after setup. Warning `Remote event invocation queue exhausted` = events were fired and nobody listened.
- Cost: each fire has header overhead; batch many small updates into one fire per frame/tick. Limit total send rate (aim well under ~50 KB/s per player).
- Group remotes in a `ReplicatedStorage.Remotes` folder created by the server. One generic "Action" remote with an action name is fine for small games (ours does this) but every action must still validate (see [[Security and Anti-Exploit]]).
- Networking libraries (2026): **Blink** and **Zap** (IDL -> generated typed code, buffer-packed), **Packet** (Suphi), **ByteNet** (check maintenance before using). All pack into buffers and batch per frame. Worth it for games with heavy traffic; plain RemoteEvents are fine for small simulators.

## Signals and events
- ~~`SignalBehavior` default is now **Deferred**~~ `Workspace.SignalBehavior = Default` still acts as **Immediate**; new template places are set to **Deferred**, and Server Authority (`AuthorityMode = Server`) requires Deferred. Under Deferred, event handlers run slightly later (end of the current resumption point), not instantly inside the `:Fire`/property set. Don't rely on a handler having run on the next line (checked 2026-10, source: https://create.roblox.com/docs/scripting/events/deferred).
- `:Once(fn)` connects for one fire. `:Wait()` yields until the next fire.
- `Instance:GetPropertyChangedSignal("Name")` for one property; `.Changed` on ValueObjects gives the new value.

## Attributes vs ValueObjects vs tags
- **Attributes** (`inst:SetAttribute("Wins", 10)`, `GetAttributeChangedSignal`): replicate, light, show in Properties. Types: string, number, boolean, Vector3, CFrame, Color3, UDim2, etc. No tables or Instances. Name max 100 chars. Under Server Authority, 64 attributes max per instance. Default choice for flags/stats on instances.
- **ValueObjects** (IntValue, StringValue): needed for leaderstats (the player list reads `leaderstats` folder ValueObjects). Each one is an Instance - rebuilding hundreds of them replicates a lot (our pet-folder rebuild was a lag exploit; update by difference instead).
- **CollectionService tags** (`inst:AddTag("KillPart")`, `CollectionService:GetTagged`, `GetInstanceAddedSignal`): one manager script handles all tagged objects. Works with streaming (handle added/removed signals, objects can stream in later).
```lua
local CollectionService = game:GetService("CollectionService")
local function setup(part: BasePart) --[[ connect once ]] end
for _, p in CollectionService:GetTagged("RewardPad") do setup(p) end
CollectionService:GetInstanceAddedSignal("RewardPad"):Connect(setup)
```

## Players and characters
- Always handle players already in the game when your script starts (Studio solo test can add the player before the script connects):
```lua
local function onPlayer(p: Player) ... end
Players.PlayerAdded:Connect(onPlayer)
for _, p in Players:GetPlayers() do task.spawn(onPlayer, p) end
```
- Same for characters: connect `CharacterAdded` and also handle `player.Character` if it already exists.
- `Players.CharacterAutoLoads = false` + `player:LoadCharacter()` for custom spawns. `LoadCharacter` yields.
- `CharacterAppearanceLoaded` fires after accessories load (use before scaling/morphing).
- Death: `humanoid.Died`. The old character is destroyed on respawn (`Players.CharacterAutoLoads`, `RespawnTime`). Since 2024+ `Workspace.PlayerCharacterDestroyBehavior` cleans up characters on leave/respawn - keep it Enabled so connections on old characters are freed.
- `ScreenGui.ResetOnSpawn`: default true = the GUI is rebuilt on every respawn (and its LocalScripts restart). Set **false** for HUDs/menus that hold state.
- Animations: `Animator:LoadAnimation` (Humanoid:LoadAnimation is deprecated). Server must create the `Animator` for NPCs/morphs or other players see them sliding (Lessons Learned).

## RunService loops
- `PreRender` (client, before frame render; replaces `RenderStepped`) - camera and things that must match this frame. Keep tiny.
- `PreAnimation`, `PreSimulation` (replaces `Stepped`), `PostSimulation` (replaces `Heartbeat`; `Heartbeat` still works).
- Server game ticks: one loop (`task.wait(0.1)` or Heartbeat with accumulator) that handles all players, not one loop per object. Our Stages `S.Tick` runs every 0.1 s from Bootstrap.
- Don't allocate tables/closures per frame in hot loops; don't `FindFirstChild` chains every frame - cache references. More in [[Performance and Optimization]].

## Memory leaks
- Every `:Connect` returns an RBXScriptConnection. Connections on instances are freed when that instance is `:Destroy()`ed - **not** when it is just parented to nil.
- Connections on long-lived things (Players, RunService, a remote) live forever unless you `:Disconnect()` them. Per-player connections must be cleaned up on `PlayerRemoving`.
- Per-player tables (`data[player] = ...`) must be cleared on `PlayerRemoving`, or use weak keys only when you know why.
- **Trove** (sleitnick) / **Janitor** / **Maid**: collect connections, instances, threads, functions; clean all at once.
```lua
local trove = Trove.new()
trove:Connect(humanoid.Died, onDied)
trove:Add(effectPart)          -- destroyed on Clean
trove:Add(task.delay(5, fn))   -- thread cancelled on Clean
player.CharacterRemoving:Once(function() trove:Clean() end)
```
- Watch `Memory` in the Developer Console (F9) - steadily climbing `LuaHeap` or instance count = leak.

## Parallel Luau
- Scripts under an `Actor` can run in parallel: `task.desynchronize()` (go parallel), `task.synchronize()` (back to serial; needed to write to most Instances), `RBXScriptSignal:ConnectParallel`.
- Share data between actors with `SharedTable` or `Actor:SendMessage`.
- Worth it only for heavy CPU work (pathfinding many NPCs, terrain gen, raycasts). Simulators rarely need it.

## Common errors and what they mean
- `attempt to index nil with 'X'` - something was nil (missing child, not loaded yet, streamed out). Use WaitForChild or a nil check.
- `Infinite yield possible on 'X:WaitForChild("Y")'` - warning after 5 s; Y never appeared (wrong name, or streamed out).
- `X is not a valid member of Y` - wrong name, or the child doesn't exist yet (use FindFirstChild/WaitForChild).
- `Requested module was required recursively` - circular requires.
- `Module code did not return exactly one value` - ModuleScript missing `return`.
- `attempt to call a nil value` - function name typo or module didn't export it.
- `Script timeout: exhausted allowed execution time` - a loop without a yield.
- `Out of local registers` / upvalue errors - 200-local limit (above).
- `Unable to cast value to Object` / `Argument 1 missing or nil` - wrong argument type to a Roblox API.
- `DataStore request was added to queue` - over budget; see [[Data and Saving]].
- `The current thread cannot ... (lacking capability ...)` - code running with restricted capabilities (sandboxed script, or the Studio MCP thread). Our MCP `execute_luau` sometimes can't call into game modules; workaround: set a server attribute that a Studio-only hook script reads (Claude Technical Notes).

## Deprecated - don't use
- `wait`, `spawn`, `delay` -> `task.*`. `:connect` (lowercase) -> `:Connect`.
- `Humanoid:LoadAnimation` -> `Animator:LoadAnimation`.
- `RenderStepped/Stepped/Heartbeat` -> prefer `PreRender/PreSimulation/PostSimulation`.
- BodyVelocity/BodyGyro/BodyPosition -> `LinearVelocity`, `AlignOrientation`, `AlignPosition`.
- Legacy chat (Chat service) -> `TextChatService`. Legacy chat was retired: no new experiences after 30 Nov 2024, removed 30 Apr 2025, unmigrated games auto-migrated May 2025 (checked 2026-10, source: https://devforum.roblox.com/t/-/3237100).
- `MarketplaceService:PlayerOwnsAsset` for passes -> `UserOwnsGamePassAsync`.
- `TeleportService:Teleport` -> `TeleportAsync`.
- `Instance.new("Part", parent)` with parent arg -> set properties first, parent last.
- `Mouse`-based input for new code -> `UserInputService`/`ContextActionService`, or the new **Input Action System** (InputContext/InputAction instances; required by Server Authority).
- Knit framework - archived July 2024. Don't start new games on it.

## Libraries commonly used in 2026
- Data: **ProfileStore** (loleris, successor to ProfileService) - see [[Data and Saving]].
- Cleanup: **Trove**, Janitor. Signals: GoodSignal, LemonSignal.
- Async: **Promise** (evaera) - useful, but `task` + pcall is enough for most simulators.
- Networking: Blink, Zap, Packet, ByteNet (above).
- UI: **Fusion** (0.3), **React-lua** (jsdotlua), **Vide**. Plain Instances + helper functions is fine for small games - our game uses helpers (`tile`, `studded`, `txt`).
- Get modules from GitHub/Wally or the official Creator Store page by the author. Never insert random free models with scripts (backdoors - see [[Security and Anti-Exploit]]).

## External tooling (brief)
- **Rojo** (sync files <-> Studio), **Argon** (Rojo alternative). **Rokit** installs tool versions (replaced Aftman/Foreman).
- **Wally** / **Pesde** - package managers.
- **Lune** - run Luau scripts outside Roblox (build scripts, tests). **Lute** - Luau team's standalone runtime.
- **Selene** - linter. **StyLua** - formatter. **luau-lsp** - language server for VS Code.
- Our current game is edited directly in Studio through the Studio MCP, not Rojo. See [[Studio Workflow and Tools]].

## Checklist
- [ ] New modules start with `--!strict`; no `wait/spawn/delay`.
- [ ] One bootstrap per side; no circular requires; no `_G`.
- [ ] Every remote has exactly one listener per side (or a resync path).
- [ ] PlayerAdded/CharacterAdded handle already-existing players/characters.
- [ ] HUD ScreenGuis have `ResetOnSpawn = false`.
- [ ] Every per-player table and connection is cleaned on PlayerRemoving.
- [ ] No script near 200 locals; large scripts split into modules.
- [ ] Console has zero errors after Play test (server and client tabs).
- [ ] Config numbers live in one balance module; one formatter.
- [ ] Nothing secret in ReplicatedStorage.

## Mistakes we've made / common mistakes
- Mid-line `--` comment swallowed code and broke the Worlds menu.
- Inserting before `function X(` split `local` off `local function X(` - whole client script broke.
- Huge client script hit the 200-local limit - split into tables/modules.
- Two scripts listened to the same `State` remote; one stole the first event (which had Pets) and the other had `Pets = nil`. Fix: single listener or full resync + `state.Pets or {}` fallbacks.
- Rebuilding a whole folder of StringValues (ClearAllChildren + recreate) on every pet action replicated thousands of changes - update by difference, debounce client rebuilds with `task.defer`.
- MCP thread lacked capabilities to call game modules - use the attribute-triggered test hook.
- Common: forgetting `ResetOnSpawn = false`, connecting in loops without disconnecting, using RemoteFunction InvokeClient, trusting values the client sends.

## Sources
- [Luau syntax](https://luau.org/syntax/)
- [New Type Solver general release](https://devforum.roblox.com/t/general-release-luau%E2%80%99s-new-type-solver/4084991)
- [Luau classes RFC PR #242](https://github.com/luau-lang/rfcs/pull/242)
- [Remote events and callbacks (docs)](https://create.roblox.com/docs/scripting/events/remote)
- [Introducing UnreliableRemoteEvents](https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155)
- [UnreliableRemoteEvent real limits thread](https://devforum.roblox.com/t/what-are-real-limits-of-data-being-sent-when-using-unreliableremoteevent/3038324)
- [Knit archival note](https://github.com/Sleitnick/Knit/blob/main/ARCHIVAL.md)
- [Server Authority full release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)
- [ProfileStore API](https://madstudioroblox.github.io/ProfileStore/api/)
