> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Performance and Optimization

How to keep a Roblox game smooth on cheap phones, and how to find lag when it shows up. Checked 2026-10-02.

Owner rule: **nothing may lag** (Design Rules). Phones are most players, so the phone is the target, not the PC.

## Targets
- **Who plays:** most sessions are phones and tablets. Many are low-end Android phones with 2-4 GB RAM, of which the game gets far less.
- **Frame rate:** 60 fps on mid phones, never below 30 fps on low-end phones, even in a full server with pets and a boss fight.
- **Client memory:** aim to keep total client memory under about 1.5 GB on phones (lower is better). Most mobile crashes are the OS killing the app for using too much memory. Roblox staff (Nov 2025): "the overwhelming majority of crashes on mobile are memory-related" - that is, within our control.
- **Server:** server heartbeat near 60/s, memory stable over hours (not climbing).
- **Join time:** the spawn area should be ready in a few seconds; far areas can stream in later.
- Rough budget for a simulator lobby: a few thousand parts in view, not tens of thousands. Fewer, bigger parts beat many small ones.

## StreamingEnabled (instance streaming)
Turn it on for every game (it is on in +1 Anime Awakening). The client only gets parts near the player.

| Property (Workspace) | Default | What we use |
|---|---|---|
| `StreamingEnabled` | on for new places | on |
| `StreamingMinRadius` | 64 | 64-128 (always loaded around you, top priority) |
| `StreamingTargetRadius` | 1024 | 512-1024 (lower = less memory) |
| `StreamOutBehavior` | LowMemory | `Opportunistic` if memory is tight (removes far parts sooner) |
| `StreamingIntegrityMode` | Default | `PauseOutsideLoadedArea` if players fall through unloaded ground |
| `ModelStreamingBehavior` | Legacy | `Improved` (recommended by Roblox) |

**Per-model `ModelStreamingMode`:**
- `Default` / `Nonatomic`: parts stream one by one. Parts of a model can be missing on the client.
- `Atomic`: the whole model arrives together. `WaitForChild` the model, then its children are there.
- `Persistent`: sent at join, never streamed out. Use for things the client UI must always find: podiums, eggs, bags, portals, leaderboards. Wait for `workspace.PersistentLoaded` before using them. Don't overuse it; every persistent model costs memory everywhere.
- `PersistentPerPlayer`: persistent only for players added with `model:AddPersistentPlayer(player)`.

**Rules that follow from streaming:**
- Client scripts must never assume a part exists: use `WaitForChild` (with a timeout) or `CollectionService:GetInstanceAddedSignal` and handle the part being removed again later.
- Before teleporting a player far away (stages 1000+ studs out, other worlds), call `player:RequestStreamAroundAsync(position)` on the server first, or they land in the void. We hit this with "Return to lobby" and with far stages (Lessons Learned).
- Server scripts see everything; only the client is affected.
- Touch-based things (win pads) still work on the server, but client visuals on far pads won't exist until streamed in.

```lua
-- server: load the target area before moving the player
local function teleportTo(player: Player, cf: CFrame)
	pcall(function() player:RequestStreamAroundAsync(cf.Position, 5) end)
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if root then root.CFrame = cf end
end
```

```lua
-- client: tagged things may come and go
local CollectionService = game:GetService("CollectionService")
local function setup(pad: BasePart) --[[ add effects ]] end
for _, p in CollectionService:GetTagged("WinPad") do setup(p) end
CollectionService:GetInstanceAddedSignal("WinPad"):Connect(setup)
```

## LOD and mesh streaming (2025-2026)
- **Mesh Streaming + improved cloud LODs** (opt-in Apr 2026, default about July 2026, later mandatory): `Workspace.MeshStreamingAndImprovedLoDs = Enabled`. The engine keeps a mesh memory budget and streams lower-detail versions of far or small meshes (about 50-60% fewer triangles). With it on, `MeshPart.RenderFidelity` is ignored. Check in a fresh Studio that our meshes still look right.
- **Model `LevelOfDetail`** (with streaming): `StreamingMesh` shows a cheap untextured "imposter" of a model outside the streaming radius. **SLIM** (Scalable Lightweight Interactive Models, beta, Dec 2025) builds better low-res versions of a whole model; Roblox's demo cut triangles from 20M to 3.35M. Use it for big static scenery seen from far away (mountains, castles), not for small props.
- `RenderFidelity` (without mesh streaming): `Automatic` for most meshes; `Performance` for small props.

## Parts, meshes and unions
- **Plain parts** (Block) are cheapest to render and batch well when they share material and colour.
- **MeshParts** are best for detailed shapes (trees, rocks, pets): one draw instead of many parts. Reuse the same MeshId; copies of one mesh are cheap, many unique meshes are not. Max 20,000 triangles per mesh; most props should be far below that (a few hundred to a few thousand).
- **Unions** (CSG) are convenient but heavier than a mesh, and their collision can be bad. Export complex unions to Blender and bring them back as meshes when they are reused a lot. Unions also caused a real problem here: the Studio MCP can't copy models with "sandboxed" unions (goblin swords).
- Merge tiny decorative detail into one mesh or delete it. Players don't see 0.2-stud trim at phone size.
- Count parts in a region from the command bar:

```lua
local n = 0
for _, d in workspace:GetDescendants() do if d:IsA("BasePart") then n += 1 end end
print("BaseParts:", n)
```

## Collision and physics flags
For every decorative part (trees, flowers, signs, lamps, trims) set:

| Property | Set to | Why |
|---|---|---|
| `Anchored` | true | no physics simulation |
| `CanCollide` | false (unless players should bump it) | fewer collision checks |
| `CanTouch` | false | no Touched events to process |
| `CanQuery` | false | raycasts and region queries skip it (needs CanCollide false) |
| `CastShadow` | false | shadows are one of the biggest GPU costs |
| `CollisionFidelity` (meshes/unions) | `Box` or `Hull` | `Default`/`PreciseConvexDecomposition` are expensive |

- Use one invisible box part as the collider for a complex prop instead of precise mesh collision.
- **Unanchored parts are expensive.** Only characters, pets that need physics and real physics props should be unanchored. Pets here are welded to the player's body (no physics of their own).
- **Physics throttling:** when a server has too many moving assemblies, Roblox slows physics (things move in slow motion). Keep moving NPC counts sane and anchor everything else.
- **Network ownership:** an unanchored part is simulated by the nearest player's device by default. For enemies that hurt players, set `part:SetNetworkOwner(nil)` (server owns it) so exploiters can't move them. Server ownership costs server CPU, so keep enemy counts per stage modest. See [[Security and Anti-Exploit]].

## Rendering costs
- **Shadows:** turn `CastShadow` off on small and decorative parts. Keep shadows on big buildings and characters.
- **Lights:** few `PointLight`/`SpotLight`s, small `Range`, `Shadows = false` on most. Each shadow-casting light is costly.
- **Lighting style:** since 2025 `Lighting.Technology` is replaced by `LightingStyle` (Realistic / Soft) and `PrioritizeLightingQuality`. Phones scale lighting down automatically; `PrioritizeLightingQuality = Disabled` lets low-end devices drop lighting quality first to keep frame rate. See [[Building and Lighting]].
- **Post effects** (Bloom, ColorCorrection, SunRays, DepthOfField, Atmosphere): fine in moderation; DepthOfField is the most expensive - skip it.
- **Textures:** each unique texture costs memory. Upload at 512 or 1024 max (1024 is the upload limit). Reuse textures; a 1024 texture on a tiny prop is waste.
- **SurfaceAppearance (PBR):** 4 maps per material (color, normal, metal, rough), so up to 4x the texture memory. Use it on a few hero objects, not every prop. MaterialVariants (like our "Studs") are shared, so they are cheap once loaded.
- **Decals/Textures:** each one is a draw; avoid hundreds.
- **Highlights:** limit raised from 31 to **255** (Nov 2025). Each highlighted object is drawn again, and any visible highlight adds a post-process pass. Highlights outside Workspace still count. We still budget them (pet outline budget 24) - see [[Animation, VFX and Audio]].
- **Transparency:** many overlapping transparent parts (glass, water, fog cards) are slow on phones.

## Particles and beams
- `Rate` 3-6 for ambient decoration; bursts use `:Emit(n)` with small n (5-20).
- Keep `Lifetime` short and `Size` modest; big overlapping particles (smoke, glow) cost a lot on phones (overdraw).
- Turn off emitters far from the camera (`Enabled = false` when more than ~150 studs away).
- Beams and Trails are cheap individually; still cap how many are active.
- `LightEmission` 1 glows without needing a light.

## Client script costs
- **Every connection is a cost.** Disconnect when done; destroy instances you clone (Destroy disconnects their events).
- **RenderStepped / Heartbeat:** one shared loop per system, not one per object. Do as little as possible per frame; don't create tables or instances every frame.
- **Throttle things that don't need 60 Hz:** we update the lobby showcase and pad outlines 30 times a second and only when visible (Systems).
- **Skip work that is far away or off screen.** Portal swirls only animate within 160 studs of the camera.
- **Tweens:** fine, but don't start hundreds. Cancel old tweens before starting new ones on the same object. A CanvasGroup redraws every frame while anything inside moves - keep animated CanvasGroups small and few.
- **BillboardGuis:** set `MaxDistance` (for example 60-100) so far ones are not drawn. Hide name tags and damage numbers you can't read.
- **UI:** hide closed menus with `Visible = false` (or disable the ScreenGui) instead of moving them off screen.

```lua
-- one throttled loop that skips far objects
local RunService = game:GetService("RunService")
local cam = workspace.CurrentCamera
local acc = 0
RunService.Heartbeat:Connect(function(dt)
	acc += dt
	if acc < 1/30 then return end
	acc = 0
	for _, obj in activeShowcases do
		if (obj.Position - cam.CFrame.Position).Magnitude < 150 then
			-- update it
		end
	end
end)
```

## Server costs
- **No per-player loops.** One loop over all players beats a `while true` per player. Our stages use one `S.Tick` every 0.1 s from Bootstrap.
- `task.wait()` in a tight loop is 60 Hz; most game logic needs 1-10 Hz.
- **Don't spam remotes.** Batch updates, send only what changed, and rate-limit what clients can send. A real bug: anyone could lag the whole server by spamming pet actions, because each one rebuilt every pet value and all clients rebuilt pets too. Fix: only refresh when something actually changed.
- **Replicated folders** (leaderstats, pet value folders) send every change to every client. Don't clear and refill them; change only the values that changed.
- Use `CollectionService` tags instead of scanning `workspace:GetDescendants()` repeatedly.
- DataStore calls are slow and rate limited; never call them in a loop ([[Data and Saving]]).

## Tools for finding lag
- **Developer Console (F9, also in live games):**
  - *Memory*: client/server memory by category (PlaceMemory, Graphics textures, Sounds, Animation, Script). Watch for numbers that keep growing.
  - *Network*: data sent/received per second; spikes mean remote spam.
  - *Scripts*: CPU % and rate per script - find the busy one.
  - *Log*: errors (errors in a loop also lag).
  - *ServerStats / ServerJobs*: server heartbeat and physics.
- **MicroProfiler (Ctrl+Alt+F6 in game / Ctrl+F6 in Studio):** frame-by-frame timeline. Pause, find tall frames, look for long bars (scripts, physics, render). Wrap your own code in `debug.profilebegin("Name")` / `debug.profileend()` so it shows by name.
- **Studio:** View > Stats / Summary, Render, Physics, Network stats (Shift+F1-F5). Script Profiler (View > Script Profiler) to find slow functions.
- **Emulate phones:** Studio Device Emulator at phone size (about 844x390) for layout - but it does not emulate phone speed. Test on a real cheap phone when possible.
- **Creator Hub > Analytics > Performance:** live client frame rate, client crash rate and memory by device type, server heartbeat and memory. Compare before and after each update. Memory that keeps rising across a session points to a leak. Note Android crash numbers dropped in Nov 2025 because Roblox reclassified sessions, not because games improved. See Analytics Guide.

```lua
-- tag your code so it shows in the MicroProfiler
debug.profilebegin("PetFollow")
updatePets()
debug.profileend()
```

## Memory leaks to look for
- Connections inside connections (each player join adds another connection that never goes away).
- Tables keyed by Player that are never cleared on `PlayerRemoving`.
- Cloned UI or effects that are hidden but never destroyed.
- Sounds created per hit and never destroyed (use a pool; see [[Animation, VFX and Audio]]).

## Checklist
- [ ] StreamingEnabled on; MinRadius and TargetRadius set; important UI targets set to `Persistent` and waited for with `PersistentLoaded`.
- [ ] Every teleport calls `RequestStreamAroundAsync` first.
- [ ] Client scripts use `WaitForChild` with timeouts or tags; nothing assumes far parts exist.
- [ ] Decor: Anchored, CanCollide/CanTouch/CanQuery off, CastShadow off, Box/Hull collision.
- [ ] No unanchored props except things that must move.
- [ ] Particles low rate, off when far; Highlights budgeted; BillboardGuis have MaxDistance.
- [ ] Textures 512-1024 max and reused; SurfaceAppearance only on hero objects.
- [ ] One loop per system, throttled, skipping far objects; no per-player `while true` on the server.
- [ ] Remotes rate-limited and only send changes.
- [ ] F9 Memory stable over 10+ minutes of play; Network quiet when idle.
- [ ] MicroProfiler shows no regular spikes during combat and hatching.
- [ ] Tested at phone size, and on a real low-end phone if possible.
- [ ] After publishing, compare the Performance dashboard to the previous version.

## Mistakes we've made / common mistakes
- Far stages are 1000+ studs from spawn; teleporting without streaming the area first dropped players into nothing.
- Pet action spam rebuilt every pet value on the server and every pet model on every client - one player could lag the whole server.
- Lobby showcase and pad outlines updated every frame even when nobody could see them; throttling to 30 Hz + visibility fixed it.
- Decor with touch and shadows on cost frame rate for nothing; now off by default.
- Testing only on a PC. The PC runs everything; the phone is the real test.
- (Common) Hundreds of free-model parts with scripts inside, unanchored props falling over, `CollisionFidelity = PreciseConvexDecomposition` on every mesh, one `while true do task.wait()` per coin or pad.
- (Common) Highlights on every pet: before Nov 2025 more than 31 just silently stopped showing; now it's 255 but each one still costs a draw.

Related: [[Building and Lighting]], [[Scripting and Architecture]], [[Testing and QA]], Claude Technical Notes, Lessons Learned.

## Learned on Build a Nest (2026-10-03)
- Building/rebuilding: split big player-built models into small models (one per cell/stack) and rebuild only the changed one. A full rebuild destroys and replicates every part again - the main cause of "placing feels slow".
- Player actions should never wait on a trailing debounce (`task.delay(0.5, rebuild)`); do the work at once and throttle only repeats.
- Client-side prediction: show the placed item locally at the tap, replace it with the server's version when it arrives.
- Parent new models after filling them (build the whole model, then set Parent once).
- Only send attributes when they change; cache decoded JSON on the client.
- Turn CanTouch off on everything except parts with a Touched listener (one map went 925 -> 6).
- Hidden faces/parts (inside stacks) are worth removing: same look, fewer parts.
- Luau functions/scripts have a 200-register limit for locals at one level; very long LocalScripts hit it ("Out of local registers"). Wrap features in their own functions.
- Measure, don't guess: server `workspace:GetRealPhysicsFPS()`, client fps = RenderStepped count over a few seconds, part counts via GetDescendants, round-trip ms by firing a remote and waiting for the result instance.

## Sources
- [Instance streaming (docs)](https://create.roblox.com/docs/workspace/streaming)
- [Streaming techniques (docs)](https://create.roblox.com/docs/workspace/streaming/techniques)
- [ModelStreamingMode enum (docs)](https://create.roblox.com/docs/reference/engine/enums/ModelStreamingMode)
- [Mesh Streaming and Improved Cloud LoDs, opt-in phase (DevForum, Apr 2026)](https://devforum.roblox.com/t/introducing-mesh-streaming-and-improved-cloud-lods-in-published-experiences-opt-in-phase/4601232)
- [Introducing SLIM (Roblox newsroom, Dec 2025)](https://about.roblox.com/newsroom/2025/12/introducing-roblox-slim-scalable-lightweight-interactive-models)
- [Lights, Camera, More Highlights! (DevForum, Nov 2025)](https://devforum.roblox.com/t/lights-camera-more-highlights/4061534)
- [Unified Lighting is fully live (DevForum, Jul 2025)](https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512)
- [PSA: Mobile client crash reclassification (DevForum, Nov 2025)](https://devforum.roblox.com/t/psa-mobile-client-crash-reclassification-in-creator-hub/4053071)
- [Performance dashboard (docs)](https://create.roblox.com/docs/production/analytics/performance)
- [Identify performance issues (docs)](https://create.roblox.com/docs/performance-optimization/identify)
- [Monitor performance (docs)](https://create.roblox.com/docs/performance-optimization/monitor)
