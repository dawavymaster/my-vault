---
title: Techniques and conversion — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/streaming/techniques.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/techniques.md
license: CC-BY-4.0 prose; MIT code samples
---

# Techniques and conversion

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/techniques.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

This guide outlines several techniques for using in-game [instance streaming](index.md) efficiently and effectively. While there's no "one size fits all" solution for designing a streaming game, following these high‑level steps will get you most of the way there.



If you are converting a non-streaming game to streaming, be sure to check out the [AI streaming conversion skill](#ai-streaming-conversion-skill) which can convert games to streaming automatically.



## Streaming properties

Once [StreamingEnabled](../../reference/engine/classes/Workspace.md) is toggled on for the [Workspace](../../reference/engine/classes/Workspace.md) object in Studio, set its related properties to the following recommended values:

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Recommendation</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[EnableSLIMAvatars](../../reference/engine/classes/Workspace.md)</td>
		<td>Use [Enabled](../../reference/engine/enums/RolloutState.md) to render R15 avatars as lightweight, animated stand‑ins when appropriate. See [SLIM avatars](#slim-avatars) for more info.</td>
	</tr>
	<tr>
		<td>[ModelStreamingBehavior](../../reference/engine/classes/Workspace.md)</td>
		<td>Use [Improved](../../reference/engine/enums/ModelStreamingBehavior.md) to enable the most efficient streaming for [Models](../../reference/engine/classes/Model.md) with [BasePart](../../reference/engine/classes/BasePart.md) descendants.</td>
	</tr>
	<tr>
		<td>[StreamingIntegrityMode](../../reference/engine/classes/Workspace.md)</td>
		<td>Use [PauseOutsideLoadedArea](../../reference/engine/enums/StreamingIntegrityMode.md) to balance gameplay integrity without pausing unnecessarily or too often.</td>
	</tr>
	<tr>
		<td>[StreamingMinRadius](../../reference/engine/classes/Workspace.md)</td>
		<td>Use the default of `64` to maximize how much the engine can scale the game down for low‑end devices.</td>
	</tr>
	<tr>
		<td>[StreamingTargetRadius](../../reference/engine/classes/Workspace.md)</td>
		<td>Use the default of `1024` to strike a good balance between visibility for players on high‑end devices and a reasonable memory footprint.</td>
	</tr>
	<tr>
		<td>[StreamOutBehavior](../../reference/engine/classes/Workspace.md)</td>
		<td>Use [Opportunistic](../../reference/engine/enums/StreamOutBehavior.md) to allow the client to aggressively garbage collect content, significantly reducing memory usage and helping prevent out‑of‑memory crashes.</td>
	</tr>
</tbody>
</table>

## Model level-of-detail

[Model.LevelOfDetail](../../reference/engine/classes/Model.md) helps fill in non‑streamed [Model](../../reference/engine/classes/Model.md) content with lightweight composite or imposter meshes, making the world look visually complete. [SLIM](slim.md) (Scalable Lightweight Interactive Models) are particularly effective, as players often cannot distinguish a SLIM mesh from the fully streamed‑in original.

For best results:

- Group parts that are spatially and logically related, for example all the parts of a car.
- Set [LevelOfDetail](../../reference/engine/classes/Model.md) to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) on models that contain **static** meshes and parts. Models that are modified at runtime or play animations are not supported.
- Keep the spatial extent of each model under ~64 cubic studs to increase the likelihood that the entire actual model streams in together. If a model has very large extents, break it up into smaller modular models and apply an appropriate [LevelOfDetail](../../reference/engine/classes/Model.md) to each one.

<GridContainer numColumns="2">
	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Disabled.jpg)
		
[Disabled](https://create.roblox.com/docs/reference/engine/enums/ModelLevelOfDetail.md%29/reference/engine/enums/ModelLevelOfDetail)

	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Enabled.jpg)
		
[SLIM](../../reference/engine/enums/ModelLevelOfDetail.md)

	

</GridContainer>

## Model structure

Beyond setting [model level‑of‑detail](#model-level-of-detail), the structure and settings of your [Models](../../reference/engine/classes/Model.md) has a significant impact on how well streaming performs. As you build out or convert an existing game:

- **Use atomic models for logical grouping** — When a script needs access to all of the parts within a model, set its [ModelStreamingMode](../../reference/engine/classes/Model.md) to [Atomic](../../reference/engine/enums/ModelStreamingMode.md). This allows client‑side scripts to safely access instances inside the model without excessive use of [WaitForChild()](../../reference/engine/classes/Instance.md) (although such scripts must still use [WaitForChild()](../../reference/engine/classes/Instance.md) for the overall atomic model).

	

	Atomicity guarantees apply only during initial replication. Once an atomic model has been replicated to the client, any **new** instances added under that model are **not** replicated atomically and are instead streamed according to normal [streaming behavior](index.md#technical-behavior). Systems that dynamically modify atomic models must handle late‑arriving instances explicitly where necessary.
	


- **Minimize persistent models** — [Persistent](index.md#persistent) models load after join and never stream out, permanently occupying memory. Set a model's [ModelStreamingMode](../../reference/engine/classes/Model.md) to [Persistent](../../reference/engine/enums/ModelStreamingMode.md) only if it **must** remain available and accessible to scripts at all times.

- **Decompose container models** — A common non‑streaming pattern is a single huge [Model](../../reference/engine/classes/Model.md) that contains many NPCs, props, or similar groupings. Under streaming, container models decrease streaming efficiency and they aren't optimal for [model level‑of‑detail](#model-level-of-detail) which works best with closely grouped instances. Decompose container models into smaller models with physically close or logically related parts.

- **Flatten deeply nested model hierarchies** — Nesting a [persistent](index.md#persistent) model inside an [atomic](index.md#atomic) model effectively forces the atomic model to behave as persistent. Flat hierarchies are easier to reason about under streaming.

## SLIM avatars

Platform avatars outside of the currently streamed area are not visible by default, but enabling [Workspace.EnableSLIMAvatars](../../reference/engine/classes/Workspace.md) renders R15 avatars as lightweight, animated stand‑ins when appropriate. Effectively, the engine:

- Renders a SLIM version when an actual avatar model streams out.
- Swaps between SLIM and full-resolution representations based on available resources, even inside the streaming radius.
- Throttles SLIM animations based on scene importance and available bandwidth.

SLIM avatars support R15 player characters with a body, dynamic head, [standard](../../avatar/character-bodies/specifications.md#standard-r15-rigs) or [advanced](../../avatar/character-bodies/specifications.md#advanced-r15-rigs) R15 rig, and rigid/layered accessories. R6 avatars, NPCs, and avatars with custom proportions are excluded. For the full list of supported and excluded avatar configurations, performance data, and troubleshooting tips, see [SLIM avatars](slim.md#enabling-slim-for-avatars).

## Script patterns

The following script patterns are most commonly affected by streaming. The correct strategy depends on the intent of the code, so each pattern lists multiple options where appropriate.

### Direct index to descendants

Indexing into [Workspace](../../reference/engine/classes/Workspace.md) descendants with the `.` operator throws an error if any instance in the path isn't currently streamed in. The same applies to [FindFirstChild()](../../reference/engine/classes/Instance.md), [FindFirstChildWhichIsA()](../../reference/engine/classes/Instance.md), and [FindFirstChildOfClass()](../../reference/engine/classes/Instance.md) which return `nil` if the child has not streamed in.

```lua title="Descendant Lookup"
local house1 = workspace:FindFirstChild("House1") -- nil if "House1" has not streamed in
local door = workspace.House1.Door -- Broken if "House1" or "Door" has not streamed in
```

A similar pattern is accessing the [Humanoid](../../reference/engine/classes/Humanoid.md) or other character descendants directly inside a [Player.CharacterAdded](../../reference/engine/classes/Player.md) connection. Under streaming, the character model is parented to [Workspace](../../reference/engine/classes/Workspace.md) before all of its descendants have replicated, so direct indexing fails.

```lua title="Character Descendants"
local Players = game:GetService("Players")

local player = Players.LocalPlayer

player.CharacterAdded:Connect(function(character)
	local humanoid = character.Humanoid
end)
```





### Strategy #1


If the script cannot make progress without an instance, wait for it with [WaitForChild()](../../reference/engine/classes/Instance.md):

```lua title="Descendant Lookup"
local house1 = workspace:WaitForChild("House1")
local door = house1:WaitForChild("Door")
```





### Strategy #2


When an instance may not be streamed in but the script can proceed without it, `nil`‑check with [Instance:FindFirstChild()](../../reference/engine/classes/Instance.md).

```lua title="Descendant Lookup"
local house1 = workspace:FindFirstChild("House1")
local door = house1 and house1:FindFirstChild("Door")
if door then
	door.Color = Color3.new(1, 0, 0)
end
```





### Strategy #3


Make the parent a [Model](../../reference/engine/classes/Model.md), set its [ModelStreamingMode](../../reference/engine/classes/Model.md) to [Atomic](../../reference/engine/enums/ModelStreamingMode.md), and place objects like `Door` as descendants. The engine guarantees all of the **initial** descendants are present once the atomic model itself is available, but you'll still need to use [WaitForChild()](../../reference/engine/classes/Instance.md) on the model itself, as well as instances added to the model **after** it's been replicated.

```lua title="Descendant Lookup"
local house1 = workspace:WaitForChild("House1")

-- House model is atomic; its initial descendants are guaranteed to be present
local door = house1.Door
```






### Instances sent remotely

A [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md%29/reference/engine/classes/RemoteFunction) signal and the instance it refers to travel independently, so the signal can arrive on the client before the instance is present&nbsp;— or the instance may never be present at all. Two likely causes include:

- Under streaming, there may be a slight delay between when a part/model is created on the server and when it gets replicated to clients. Effectively, a part referenced by a [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent.md%29/reference/engine/classes/RemoteFunction) may simply not exist yet, even inside a streamed area.

- Sending a part/model reference from server to client through a [RemoteEvent](../../reference/engine/classes/RemoteEvent.md) or [RemoteFunction](../../reference/engine/classes/RemoteFunction.md) requires that the instance is replicated to the receiving client. Sending an instance path as a string has the same issue, as the path may resolve to a non‑existent location on the client:

	```lua title="Client Script"
	local ReplicatedStorage = game:GetService("ReplicatedStorage")

	local remoteEvent = ReplicatedStorage:FindFirstChildOfClass("RemoteEvent")

	remoteEvent.OnClientEvent:Connect(function(data)
		local checkpoint = data.checkpoint -- Errors if "checkpoint" isn't streamed in
		local level = workspace.Levels[data.levelPath] -- Errors if path isn't streamed in
	end)
	```





### Strategy #1


If the receiving client script needs the instance to proceed, include [WaitForChild()](../../reference/engine/classes/Instance.md) before using it. Note that this can yield indefinitely if the instance never streams in, so consider adding a timeout as the second parameter of [WaitForChild()](../../reference/engine/classes/Instance.md).




### Strategy #2


Pre‑fetch the area with [Player:RequestStreamAroundAsync()](../../reference/engine/classes/Player.md) before firing the event. This makes it likely (though not guaranteed) that the instance is present when the client receives the event. See [proactive streaming](#proactive-streaming).




### Strategy #3


If the script can tolerate the instance being absent for some clients, simply `nil`‑check with [Instance:FindFirstChild()](../../reference/engine/classes/Instance.md) and skip the work for those clients.





### Client desynchronization

Client‑side desynchronization should be treated as an exception, not a standard design pattern. Introducing client‑only copies or reparenting instances locally can create serious issues. Audit your code for places which rely on these types of changes persisting on the client.

For example, reparenting an instance locally from [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) to [Workspace](../../reference/engine/classes/Workspace.md) can make that instance eligible to be streamed out. Similarly,
cloning an instance locally ([Instance:Clone()](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29) from [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) into [Workspace](../../reference/engine/classes/Workspace.md) creates a client‑only copy that is no longer part of the server replication pipeline and will not receive property updates from the original server‑owned instance.

The same concept applies when calling [Instance:Destroy()](../../reference/engine/classes/Instance.md) on the client for a server‑owned object. This removes the instance locally but the server still has it, so it will stream in again with its original state when eligible.

### Proactive streaming

When a player's next destination can be anticipated, make server‑side calls to [Player:RequestStreamAroundAsync()](../../reference/engine/classes/Player.md) to stream in transient areas for temporary loading, or use [Player:AddReplicationFocus()](../../reference/engine/classes/Player.md) on a **limited** basis for areas that should remain loaded until explicitly released.

For example, when a player character is about to teleport by [CFrame](../../reference/engine/datatypes/CFrame.md) change to another player's house in a distant location, you can pre‑fetch the destination area to minimize pop‑in and provide a smoother transition. The following script shows how a client-to-server [remote event](../../scripting/events/remote.md) can be fired to move a player character using a pre-fetching method. If the pre-fetch request is successful when the function returns, the minimum radius around the target location should be present on the client.

```lua title="Server Script - Teleport Player Character"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local teleportEvent = ReplicatedStorage:WaitForChild("TeleportEvent")

local function teleportPlayer(player, teleportTarget)
	-- Request streaming around target location
	player:RequestStreamAroundAsync(teleportTarget)

	-- Teleport character
	local character = player.Character
	if character and character.Parent then
		local currentPivot = character:GetPivot()
		character:PivotTo(currentPivot * CFrame.new(teleportTarget))
	end
end

-- Call teleport function when the client fires the remote event
teleportEvent.OnServerEvent:Connect(teleportPlayer)
```

### Instance property reads

Once an instance streams out, its property updates are no longer replicated to that client. Reading properties such as [BasePart.Position](../../reference/engine/classes/BasePart.md) continue to succeed but return the last replicated value which can be arbitrarily stale.

```lua
local Players = game:GetService("Players")

local player = Players.LocalPlayer

-- Position may be stale if "target" has streamed out
local dist = (target.Position - player.Character.HumanoidRootPart.Position).Magnitude
```





### Strategy #1


Move the logic to the server, as server‑side scripts see all instances at all times. This is generally the most reliable option for distance checks and other position‑sensitive logic.




### Strategy #2


Detect stream out using [signal change](#signal-change-handling) detection, or test [Instance:FindFirstAncestorWhichIsA("Workspace")](../../reference/engine/classes/Instance.md) as `false` to skip the stale property check for instances no longer present.




### Strategy #3


If the part must always be available, group it inside a [Model](../../reference/engine/classes/Model.md) and set the model's [ModelStreamingMode](../../reference/engine/classes/Model.md) to [Persistent](../../reference/engine/enums/ModelStreamingMode.md). Use this approach sparingly, as persistent models never stream out and permanently occupy memory.





### Waiting on the critical path

Some non‑streaming games load their map by cloning it from [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) into [Workspace](../../reference/engine/classes/Workspace.md), then wait for it on the client before dismissing a loading screen and signaling readiness. Under streaming this hangs indefinitely&nbsp;— the client's character hasn't spawned yet, so there's no [replication focus](index.md#replication-focus), and the spatial map instance never streams in.





### Strategy #1


Move the loading screen logic so that it doesn't depend on a specific spatial instance being present, for example by signaling readiness once the character has spawned and the immediate surrounding area is streamed in.




### Strategy #2


Call [Player:AddReplicationFocus()](../../reference/engine/classes/Player.md) at the desired spawn location to give the client a [replication focus](index.md#replication-focus) before the character spawns.





### Signal change handling

Signals such as [Instance.ChildAdded](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29/reference/engine/classes/Instance) and [CollectionService](../../reference/engine/classes/CollectionService.md) signals like [GetInstanceAddedSignal()](../../reference/engine/classes/CollectionService.md) or [GetInstanceRemovedSignal()](../../reference/engine/classes/CollectionService.md) also fire on stream in/out, indistinguishable from real spawns/removals. Receiving scripts can't tell the difference from the signal alone, so logic which assumes a signal corresponds to a "real" event needs to be updated.





### Strategy #1


Audit scripts for any signal listeners that could break or change significantly when triggered by stream in and/or stream out. For example, if you play audio or visual effects when an enemy NPC initially spawns into the world, assign each enemy an [attribute](../../studio/properties.md#instance-attributes) such as `Spawned` on the first spawn, and skip replaying the same audio/effects in future stream‑ins of the enemy.

```lua title="Attribute Tracking"
local CollectionService = game:GetService("CollectionService")

local TAG_NAME = "Enemy"

CollectionService:GetInstanceAddedSignal(TAG_NAME):Connect(function(enemy)
	if not enemy:GetAttribute("Spawned") then
		-- Set "Spawned" attribute on enemy for initial spawn
		enemy:SetAttribute("Spawned", true)

		-- Play audio/visual effects for this initial spawn
		playSpawnEffects(enemy)
	end
end)
```





### Strategy #2


Assign a logical [CollectionService](../../reference/engine/classes/CollectionService.md) tag to all of the affected objects using [AddTag()](../../reference/engine/classes/CollectionService.md) or the [Tags](../../studio/properties.md#instance-tags) section of an instance's properties in Studio. Then, from a client‑side script, detect when a tagged object streams in or out through [GetInstanceAddedSignal()](../../reference/engine/classes/CollectionService.md) and [GetInstanceRemovedSignal()](../../reference/engine/classes/CollectionService.md) and handle the object accordingly.

```lua title="Tagged Object Streaming Detection"
local CollectionService = game:GetService("CollectionService")

local TAG_NAME = "FlickerLightSource"

local random = Random.new()
local flickerSources = {}

-- Detect tagged parts currently streamed in
for _, light in CollectionService:GetTagged(TAG_NAME) do
	flickerSources[light] = true
end

-- Detect new tagged parts streaming in or out
CollectionService:GetInstanceAddedSignal(TAG_NAME):Connect(function(light)
	flickerSources[light] = true
end)
CollectionService:GetInstanceRemovedSignal(TAG_NAME):Connect(function(light)
	flickerSources[light] = nil
end)

-- Flicker loop
while true do
	for light in flickerSources do
		light.Brightness = 8 + random:NextNumber(-0.4, 0.4)
	end
	task.wait(0.05)
end
```






### Iteration over collections

Client-side collection iterations like [Instance:GetChildren()](../../reference/engine/classes/Instance.md) and [Instance:GetDescendants()](../../reference/engine/classes/Instance.md) return only the streamed‑in subset of descendants. This applies even when the parent itself is always replicated, such as a [Folder](../../reference/engine/classes/Folder.md) directly under [Workspace](../../reference/engine/classes/Workspace.md) whose spatial descendants stream in and out.

```lua
local Players = game:GetService("Players")

local player = Players.LocalPlayer

-- Folder "Homes" is always replicated but its children stream in and out
-- This loop may miss homes that aren't currently streamed in
for _, home in workspace.Homes:GetChildren() do
	if home.Settings.Owner.Value == player.Name then
		return home
	end
end
```





### Strategy #1


If a complete enumeration is required, perform the scan on the server and pass the result to the player through a [RemoteEvent](../../reference/engine/classes/RemoteEvent.md) if needed.




### Strategy #2


If the anticipated enumeration set is small enough, group each descendant as a [Model](../../reference/engine/classes/Model.md) and set [ModelStreamingMode](../../reference/engine/classes/Model.md) to [PersistentPerPlayer](../../reference/engine/enums/ModelStreamingMode.md). This is appropriate for things like a roster of player‑owned plots that's small and game‑critical.




### Strategy #3


If the script's purpose is to find the nearest match or operate on whatever's currently visible, partial results may be acceptable. Comment on this assumption inside the script so that other maintainers don't reintroduce it as a bug.





### Spatial queries

Client‑side spatial queries like [WorldRoot:Raycast()](../../reference/engine/classes/WorldRoot.md), [WorldRoot:GetPartBoundsInBox()](../../reference/engine/classes/WorldRoot.md), and [Model:GetBoundingBox()](../../reference/engine/classes/Model.md) reflect only streamed‑in content. Whether that's a problem depends on what the query is used for.





### Strategy #1


Use the server for queries whose result must reflect the full world, for example a raycast that checks whether the player has line of sight to a distant target.




### Strategy #2


If the query is intentionally local, for example a small radius around the player, it's already operating on streamed content and no change is needed.




### Strategy #3


To spatially query a complete [Model](../../reference/engine/classes/Model.md), set its [ModelStreamingMode](../../reference/engine/classes/Model.md) to [Atomic](../../reference/engine/enums/ModelStreamingMode.md). An atomic model is guaranteed to have all of its initial descendants present once the model itself is available, so bounds and extents will be accurate.




### Strategy #4


If a model's geometry is known at edit time, store its bounds as [attributes](../../studio/properties.md#instance-attributes) on the model itself and read those instead of recomputing on the client.





### Other patterns

The following patterns also may also apply and should be carefully considered:

- A [Sound](../../reference/engine/classes/Sound.md) or [AudioPlayer](../../reference/engine/classes/AudioPlayer.md) parented to a 3D object stops when that object streams out. For ambient audio that should persist regardless of streaming, parent the emitter to a [persistent](index.md#persistent) model or to a non‑streaming container.

- In-game [UI](../../ui/in-experience-containers.md) objects like [BillboardGui](../../reference/engine/classes/BillboardGui.md) or [SurfaceGui](../../reference/engine/classes/SurfaceGui.md) as well as [visual effects](../../effects/index.md) like [Beams](../../reference/engine/classes/Beam.md) or [Highlights](../../reference/engine/classes/Highlight.md) whose adornee or attachment streams out simply stop rendering. This may be the intended behavior, but you should verify it.

- [BasePart.Touched](../../reference/engine/classes/BasePart.md) events, [ProximityPrompts](../../reference/engine/classes/ProximityPrompt.md), [DragDetectors](../../reference/engine/classes/DragDetector.md), and [ClickDetectors](../../reference/engine/classes/ClickDetector.md) do not operate for players whose client doesn't have the associated part/model streamed in. If interaction must be possible from any range, the model needs to be [persistent](index.md#persistent) or the interaction needs a different mechanism.

- For [PathfindingService](../../reference/engine/classes/PathfindingService.md) and client‑side pathfinding, the pathfinder only sees streamed‑in geometry on the client and it may route through obstacles that exist on the server. For strategies, see [Pathfinding - Strategies](../../characters/pathfinding.md#streaming-compatibility) for strategies.

## Realistic test conditions

Once [scripts are updated](#script-patterns), test the game thoroughly. Streaming bugs often only manifest at the edges of the streamed area or during transitions, so only testing near spawn or at target radius isn't sufficient.

- Test with [Workspace.StreamingTargetRadius](../../reference/engine/classes/Workspace.md) set to its minimum value (`64`). Some streaming bugs only appear when the streamed area is small.

- Play through the full traversal patterns of the game, teleport between distant areas, and revisit areas after leaving them. These are the situations that exercise stream in and stream out the most.

- Use the [streaming debug overlay](index.md#runtime-debugging) to monitor the active streaming settings, currently loaded regions, and runtime streaming state.

- Watch the [Output](../../studio/output.md) window and [Developer Console](../../studio/developer-console.md) for errors, as many of the [script patterns](#script-patterns) produce errors rather than silent misbehavior. Pay particular attention to errors of the form `attempt to index nil with ...` which often indicate a missing [WaitForChild()](../../reference/engine/classes/Instance.md) call.

- Equip and activate [Tools](../../reference/engine/classes/Tool.md), fire weapons, and trigger different game interactions.

## AI streaming conversion skill

To assist with streaming conversion and optimization, Roblox offers an **AI streaming skill** that evaluates your game, applies recommended configurations, and cleans up compatibility issues, including:





### Model & World Adjustments


- Configures streaming settings to the [recommended baselines](#streaming-properties).
- Sets [level-of-detail](#model-level-of-detail) for models to [SLIM](slim.md) where applicable.
- Refactors [model structures](#model-structure) to achieve optimal sizes and visual quality.





### Script & Replication Fixes


- Automatically adds necessary [WaitForChild()](../../reference/engine/classes/Instance.md) calls and `nil` checks to handle streaming environments.
- Updates client-side [spatial queries](#spatial-queries) and other [script patterns](#script-patterns) that behave differently under streaming.
- Intelligently adds pre-fetches and multiple replication foci for [CFrames](../../reference/engine/datatypes/CFrame.md) and remote gameplay areas.





### Built-in Guardrails


- Runs a validation safety step to ensure basic gameplay functions properly after conversion.
- Performs a brief playability check to ensure players can successfully join, move around, and don't get stuck in infinite death loops.
- Provides a summary of changes directly in Studio and saves a comprehensive change log to a file.








Even if your game already utilizes streaming, the skill will scan your existing setup, identify potential issues or areas for improvement, and automatically apply fixes to optimize it further.




To use the AI skill in your game:

1. <Chip label="IMPORTANT" size="small" variant="outlined" color="error" /> Back up your game. The conversion process can be complex, so you should **always** save a backup (**File**&nbsp;⟩&nbsp;**Publish&nbsp;to&nbsp;Roblox&nbsp;As**) before running the skill.

2. You can run this skill directly in Assistant or using any LLM you prefer through the [Model Context Protocol (MCP)](../../studio/mcp.md) in Studio. Higher-end AI models with large context windows are recommended; for a typical conversion, a frontier model might take 20-30 minutes and utilize roughly 200,000 tokens of context.

   1. [Enable and connect the MCP server in Studio](../../studio/mcp.md).
   2. Open your game in Studio.
   3. Open **Assistant Settings** ⟩ **Skills** and ensure that `rbx-convert-to-streaming` is toggled on.
   4. Prompt Assistant (or your LLM connected via MCP) to use the skill.

Related: [Subject index](../../../Indexes/workspace.md) · [Reference home](../../../INDEX.md)
