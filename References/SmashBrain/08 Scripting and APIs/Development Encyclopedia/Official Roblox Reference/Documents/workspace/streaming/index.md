---
title: Instance streaming — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/streaming/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Instance streaming

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

In-game **instance streaming** allows the Roblox engine to dynamically load and unload 3D content and related instances in the [Workspace](../../reference/engine/classes/Workspace.md). This can improve the overall player experience in several ways, including:

- <Chip label="Faster Join Times" size="small" variant="outlined" color="success" /> — Players can start playing in one part of the world while more of the world loads in the background.
- <Chip label="Memory Efficiency" size="small" variant="outlined" color="success" /> — Games can be played on devices with less memory since content is dynamically streamed in and out. More immersive and detailed worlds can be played on a wider range of devices.
- <Chip label="Improved Performance" size="small" variant="outlined" color="success" /> — Better frame rates and performance, as the server can spend less time and bandwidth synchronizing changes between the world and players in it. Clients spend less time updating instances that aren't currently relevant to the player.
- <Chip label="Level of Detail" size="small" variant="outlined" color="success" /> — When configured, distant models, platform avatars, and terrain remain visible even when they're not streamed to clients, keeping the game optimized without entirely sacrificing background visuals. [SLIM](slim.md) provides the highest-fidelity level of detail for both models and avatars.

Instance streaming is controlled through the [Workspace.StreamingEnabled](../../reference/engine/classes/Workspace.md) property, enabled by default for new places created in Studio. This property cannot be set in a script.

[Upstream media: The Properties window with the StreamingEnabled property enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Workspace-StreamingEnabled.png)



Once you review this technical guide, it's recommended that you review the [streaming techniques](techniques.md) guide on how to use streaming efficiently and effectively, and the [SLIM](slim.md) guide for enabling high‑fidelity level‑of‑detail on models and avatars.



## Technical behavior

### Scope

Streaming logic and features apply exclusively to instances that are descendants of [Workspace](../../reference/engine/classes/Workspace.md), while instances stored in other containers such as [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) and [ReplicatedFirst](../../reference/engine/classes/ReplicatedFirst.md) are ineligible for streaming. For example, placing an [atomic](#atomic) model under [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) does not guarantee atomic replication.

### Stream in

When a player joins a game with instance streaming enabled:

1. Instances in the [Workspace](../../reference/engine/classes/Workspace.md) are replicated to the client **excluding** the following:

   

    
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Wait.png)

    

    [BaseParts](../../reference/engine/classes/BasePart.md) ([Parts](../../reference/engine/classes/Part.md) and [MeshParts](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)
    

   


   

    
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Wait.png)

    

    [Models](../../reference/engine/classes/Model.md) set to [Atomic](#atomic), [Persistent](#persistent), or [PersistentPerPlayer](#persistentperplayer); see [per‑model streaming controls](#model-streaming-controls)
    

   


   

    
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Wait.png)

    

    [Models](../../reference/engine/classes/Model.md) set to [Nonatomic](#nonatomic) (default) when [Workspace.ModelStreamingBehavior](../../reference/engine/classes/Workspace.md) is set to [Improved](../../reference/engine/enums/ModelStreamingBehavior.md)
    

   


   

    
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Wait.png)

    

    Descendants of the above instances
    

   


2. During gameplay, the server may stream instances in the above deferred categories to the client based on the game's [streaming properties](#streaming-properties), player position, client device performance, and other conditions.

### Stream out

During gameplay, a client may remove regions of [BaseParts](../../reference/engine/classes/BasePart.md) from the player's [Workspace](../../reference/engine/classes/Workspace.md) based on the behavior set by [Workspace.StreamOutBehavior](../../reference/engine/classes/Workspace.md). The process begins with regions furthest away from the [replication foci](#replication-focus) and moves in closer, as needed. Regions inside the [Workspace.StreamingMinRadius](../../reference/engine/classes/Workspace.md) range never stream out.

Note that a [Model](../../reference/engine/classes/Model.md) with no [BasePart](../../reference/engine/classes/BasePart.md) descendants, such as one used merely as a "container" for non‑[BasePart](../../reference/engine/classes/BasePart.md) instances like scripts, is **exempt** from streaming out **unless** it is made a descendant of a [BasePart](../../reference/engine/classes/BasePart.md).



Instances which are **created** or **cloned** by client-side scripts are exempted from streaming out unless they are parented under a server‑created instance.





When an instance streams out, it is parented to `nil` so that any existing Luau state will reconnect if the instance streams back in. As a result, removal signals such as [ChildRemoved](../../reference/engine/classes/Instance.md) or [DescendantRemoving](../../reference/engine/classes/Instance.md) fire on its **parent** or **ancestor**, but the instance itself is not destroyed in the same sense as an [Instance:Destroy()](../../reference/engine/classes/Instance.md) call. Local-only changes to instance properties (changes that exist on a client and have not been replicated to the server) can be lost if the instances streams out and later streams back in.



### Assemblies

Physical [assemblies](../../physics/assemblies.md) stream **in** as complete units, including their associated [Constraints](../../reference/engine/classes/Constraint.md) and [Attachments](../../reference/engine/classes/Attachment.md), helping to ensure consistent physics updates on clients. The only exception is when the assembly is [anchored](../../physics/assemblies.md#anchoring-behavior), in which case only the [BaseParts](../../reference/engine/classes/BasePart.md) within the streaming radius are streamed in alongside their associated [Constraints](../../reference/engine/classes/Constraint.md) and [Attachments](../../reference/engine/classes/Attachment.md).

Assemblies do not stream **out** until all of their [BaseParts](../../reference/engine/classes/BasePart.md) are eligible to stream out.



Avoid creating moving assemblies with unnecessarily large numbers of instances, as all of the instances streaming in unison may cause network/CPU spikes.



## Streaming properties

The following properties control how instance streaming applies to your game. All of these properties are **non-scriptable** and must be set on the [Workspace](../../reference/engine/classes/Workspace.md) object in Studio.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Workspace-Streaming.png)

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[EnableSLIMAvatars](../../reference/engine/classes/Workspace.md)</td>
    <td>Controls whether a [SLIM](slim.md#enabling-slim-for-avatars) model is generated for avatar characters in the game. When enabled, avatars render using SLIM in the same way that setting [Model.LevelOfDetail](../../reference/engine/classes/Model.md) to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) works for other models. See [SLIM](slim.md) for details.</td>
  </tr>
  <tr>
    <td>[ModelStreamingBehavior](../../reference/engine/classes/Workspace.md)</td>
    <td>Controls how [Nonatomic](#nonatomic) (default) models stream in and out.

<Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Use [Improved](../../reference/engine/enums/ModelStreamingBehavior.md) to enable the most efficient streaming for [Models](../../reference/engine/classes/Model.md) with [BasePart](../../reference/engine/classes/BasePart.md) descendants.</td>
  </tr>
  <tr>
    <td>[PredictiveStreamingMode](../../reference/engine/classes/Workspace.md)</td>
    <td>Opts in to [predictive streaming](#predictive-streaming) which uses engine signals to proactively stream areas a player is likely to need soon, such as respawn locations or regions the player recently left via [CFrame](../../reference/engine/datatypes/CFrame.md) change. Predictions are additive, expire after a short time if unused, and are skipped on resource‑constrained clients.</td>
  </tr>
  <tr>
    <td>[StreamingIntegrityMode](../../reference/engine/classes/Workspace.md)</td>
    <td>The game may behave in unintended ways if a player moves into a region of the world that hasn't been streamed to them. This property offers a way to avoid those potentially problematic situations.

<Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Use [PauseOutsideLoadedArea](../../reference/engine/enums/StreamingIntegrityMode.md) to balance gameplay integrity without pausing unnecessarily or too often. You can also [customize the pause screen](#pause-screen-customization).</td>
  </tr>
  <tr>
    <td>[StreamingMinRadius](../../reference/engine/classes/Workspace.md)</td>
    <td>This property indicates the radius around the [replication foci](#replication-focus) in which instances stream in at the highest priority. Care should be taken when increasing the default, as doing so will require more memory and more server bandwidth at the expense of other components.

<Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Use the default of `64` to maximize how much the engine can scale the game down for low‑end devices.</td>
  </tr>
  <tr>
    <td>[StreamingTargetRadius](../../reference/engine/classes/Workspace.md)</td>
    <td>This property controls the maximum distance away from the [replication foci](#replication-focus) in which instances stream in. Note that the engine is allowed to retain previously loaded instances beyond the target radius, memory permitting.

A smaller [StreamingTargetRadius](../../reference/engine/classes/Workspace.md) reduces server workload, as the server will not stream in additional instances beyond the set value. However, the target radius is also the maximum distance players will be able to see the full detail of your game, so you should pick a value that creates a nice balance between these.

<Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Use the default of `1024` to strike a good balance between visibility for players on high‑end devices and a reasonable memory footprint.</td>
  </tr>
  <tr>
    <td>[StreamOutBehavior](../../reference/engine/classes/Workspace.md)</td>
    <td>This property sets the [streaming out](#stream-out) behavior according to the value of [StreamOutBehavior](../../reference/engine/enums/StreamOutBehavior.md). If set to [LowMemory](../../reference/engine/enums/StreamOutBehavior.md) (default), the client only streams out regions beyond the minimum radius in a low memory situation. If set to [Opportunistic](../../reference/engine/enums/StreamOutBehavior.md), regions beyond [StreamingTargetRadius](../../reference/engine/classes/Workspace.md) can be removed on the client even when there is no memory pressure (in this mode, the client never removes instances that are within the target radius, except in low memory situations).

<Chip label="RECOMMENDED" size="small" variant="outlined" color="success" /> Use [Opportunistic](../../reference/engine/enums/StreamOutBehavior.md) to allow the client to aggressively garbage collect content, significantly reducing memory usage and helping prevent out‑of‑memory crashes.</td>
  </tr>
</tbody>
</table>



[StreamingTargetRadius](../../reference/engine/classes/Workspace.md) should be larger than [StreamingMinRadius](../../reference/engine/classes/Workspace.md). 3D content between the target radius and the minimum radius acts as a buffer in case the client temporarily stops receiving new content from the server. If the minimum radius and the target radius are equal, there is no buffer, which can lead to an increase in network pauses or an otherwise suboptimal player experience.



## Replication focus

By default, streaming occurs around the local player's character's [PrimaryPart](../../reference/engine/classes/Model.md), although you can specify a different replication focus point through [Player.ReplicationFocus](../../reference/engine/classes/Player.md).

You can also add and remove additional replication foci through [Player:AddReplicationFocus()](../../reference/engine/classes/Player.md) and [Player:RemoveReplicationFocus()](../../reference/engine/classes/Player.md) to dynamically enable streaming in multiple areas of the game.



Use caution when adding additional replication foci as each additional focus increases the server's workload for streaming and updating regions. For example, a single player with nine dynamically moving foci could generate server networking and streaming processing comparable to ten players moving around the game.

On the client, too many foci for a player can limit the engine's ability to adjust to memory limitations and make it more likely for clients to be killed by the OS for using too much memory.







### Physics Simulation


Client-side physics simulation, including prediction and resimulations when [server authority](../../projects/server-authority/index.md) is implemented, only occurs in streamed areas, even for locally created instances and for [Persistent](../../reference/engine/enums/ModelStreamingMode.md) instances. If you have instances that you'd like to keep simulating even when they're far away from the character, create an additional replication focus near those instances.




### Movement Between Zones


In many games, players frequently move back and forth between the same areas, for example between their "home&nbsp;base" and a "trading&nbsp;hub." In such cases, you can create a replication focus point in each area to ensure those areas are readily present on client devices.




### Distant Viewpoints


Multiple replication points are useful when players can view specific, important regions through a scope, such as enemy bases scattered across a barren landscape. In such cases, you can create a replication focus point in each base to ensure players see details and simulated physics from afar.





## Predictive streaming

Predictive streaming is an opt‑in feature that uses engine signals to anticipate player movement and proactively stream areas the player is likely to need soon. When enabled by setting [PredictiveStreamingMode](../../reference/engine/classes/Workspace.md) to [Enabled](../../reference/engine/enums/PredictiveStreamingMode.md), it can reduce streaming pauses and visual pop‑in without any code changes.

Predictive streaming is **additive**. It creates small, temporary streaming foci in addition to your existing [replication foci](#replication-focus), streams a small amount of extra content, and does not change your game logic or streaming contracts. If a prediction isn't needed, the predicted area expires after a short time and the engine unloads the content. The engine also takes client memory and performance into account, skipping predictions on resource‑constrained devices.

When [PredictiveStreamingMode](../../reference/engine/classes/Workspace.md) is [Enabled](../../reference/engine/enums/PredictiveStreamingMode.md), the following predictive features are active:

<table>
<thead>
	<tr>
		<th>Feature</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>Spawn pre‑fetching</td>
		<td>When a player dies, the engine creates small, temporary streaming foci at possible spawn locations so that likely respawn areas begin streaming before the player character appears, reducing pauses and missing content immediately after respawn.</td>
	</tr>
	<tr>
		<td>[CFrame](../../reference/engine/datatypes/CFrame.md) return optimization</td>
		<td>When a player [CFrames](../../reference/engine/datatypes/CFrame.md) away from an area, the engine creates a small, temporary streaming focus at the location they left. This helps keep that area streamed in if the player returns shortly after, a common scenario when moving between buildings, sublevels, shops, or hubs.</td>
	</tr>
</tbody>
</table>



Predictive streaming works seamlessly with manually created pre‑fetches ([Player:RequestStreamAroundAsync()](https://create.roblox.com/docs/reference/engine/classes/Player.md%29) and multiple replication foci ([Player:AddReplicationFocus()](https://create.roblox.com/docs/reference/engine/classes/Player.md%29). If you've already created a pre‑fetch or replication focus at a specific location, predictive streaming does not add another streaming focus there.



## Model streaming controls

To avoid issues with streaming on a per-model basis and minimize use of [WaitForChild()](../../reference/engine/classes/Instance.md), you can customize how [Models](../../reference/engine/classes/Model.md) and their descendants stream through their [ModelStreamingMode](../../reference/engine/classes/Model.md) property.

### Nonatomic

By default, models are [Nonatomic](../../reference/engine/enums/ModelStreamingMode.md) and they stream in/out based on whether [Workspace.ModelStreamingBehavior](../../reference/engine/classes/Workspace.md) is set to [Legacy](../../reference/engine/enums/ModelStreamingBehavior.md) (default) or [Improved](../../reference/engine/enums/ModelStreamingBehavior.md).

<h6>Legacy</h6>

When [Workspace.ModelStreamingBehavior](../../reference/engine/classes/Workspace.md) is set to [Legacy](../../reference/engine/enums/ModelStreamingBehavior.md) (default), the [Model](../../reference/engine/classes/Model.md) container and its **non**‑[BasePart](../../reference/engine/classes/BasePart.md) descendants such as [Scripts](../../reference/engine/classes/Script.md) replicate to the client when the player joins. Then, when eligible, the model's [BasePart](../../reference/engine/classes/BasePart.md) descendants stream in.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Model-Stream-In-Default.png)

<h6>Improved</h6>

When [Workspace.ModelStreamingBehavior](../../reference/engine/classes/Workspace.md) is set to [Improved](../../reference/engine/enums/ModelStreamingBehavior.md), model streaming behavior varies by whether the model contains [BasePart](../../reference/engine/classes/BasePart.md) descendants or does **not** contain [BasePart](../../reference/engine/classes/BasePart.md) descendants:

- A model with [BasePart](../../reference/engine/classes/BasePart.md) descendants streams **in** only when **one** of its [BasePart](../../reference/engine/classes/BasePart.md) descendants is eligible to stream in. At that point, the model and the eligible [BasePart](../../reference/engine/classes/BasePart.md) streams in, along with the model's **non**‑[BasePart](../../reference/engine/classes/BasePart.md) descendants.

  When the very last remaining [BasePart](../../reference/engine/classes/BasePart.md) of the model streams **out**, the model itself will stream out along with it.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Model-Stream-In-Improved-Spatial.png)

- A model with no [BasePart](../../reference/engine/classes/BasePart.md) descendants, such as one used merely as a "container" for non‑[BasePart](../../reference/engine/classes/BasePart.md) instances like scripts, replicates to the client soon after the player joins. This type of model is **exempt** from streaming out **unless** it is made a descendant of a [BasePart](../../reference/engine/classes/BasePart.md).

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Model-Stream-In-Improved-Non-Spatial.png)

### Atomic

If a [Model](../../reference/engine/classes/Model.md) is set to [Atomic](../../reference/engine/enums/ModelStreamingMode.md), all of its initial descendants are streamed in together when a descendant [BasePart](../../reference/engine/classes/BasePart.md) is eligible to be streamed in. As a result, a client‑side script that needs to access instances **inside** the model would need to use [WaitForChild()](../../reference/engine/classes/Instance.md) on the model itself, but not on a descendant [MeshPart](../../reference/engine/classes/MeshPart.md) or [Part](../../reference/engine/classes/Part.md) since they are sent alongside the model.

An atomic model is only streamed out when all of its descendant parts are eligible for streaming out, at which point the entire model streams out together.

[Upstream media: A diagram showing Atomic model streaming along with children.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Model-Streaming-Mode-Atomic.png)

### Persistent

[Persistent](../../reference/engine/enums/ModelStreamingMode.md) models are not subject to normal streaming in or out. They are sent as a complete atomic unit soon after the player joins and before the [Workspace.PersistentLoaded](../../reference/engine/classes/Workspace.md) event fires. Persistent models and their descendants are never streamed out, but to safely handle streaming in within a client‑side script, you should wait for the [PersistentLoaded](../../reference/engine/classes/Workspace.md) event to fire.

[Upstream media: A diagram showing Persistent model streaming along with children.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Model-Streaming-Mode-Persistent.png)



Persistent models are intended for very rare circumstances, such as when a small number of parts must always be present on clients for client‑side scripts to access. If possible, server-side [Scripts](../../reference/engine/classes/Script.md) should be used, or client scripts should be tolerant of parts streaming in and out. Persistent models are **not** intended to circumvent streaming, and overuse may negatively impact performance.



### PersistentPerPlayer

Models set to [PersistentPerPlayer](../../reference/engine/enums/ModelStreamingMode.md) behave the same as [Persistent](../../reference/engine/enums/ModelStreamingMode.md) for players that have been added using [Model:AddPersistentPlayer()](../../reference/engine/classes/Model.md). For other players, behavior is the same as [Atomic](../../reference/engine/enums/ModelStreamingMode.md). You can revert a model from player persistence via [Model:RemovePersistentPlayer()](../../reference/engine/classes/Model.md).

## Pause screen customization

Assuming [Workspace.StreamingIntegrityMode](../../reference/engine/classes/Workspace.md) is set to the recommended [PauseOutsideLoadedArea](../../reference/engine/enums/StreamingIntegrityMode.md), the game will pause if a player moves into a region of the world that hasn't been streamed to them. In these cases, the [Player.GameplayPaused](../../reference/engine/classes/Player.md) property indicates the player's current pause state which can be used with a [GetPropertyChangedSignal()](../../reference/engine/classes/Instance.md) connection to show or hide a custom GUI.

```lua title="LocalScript"
local Players = game:GetService("Players")
local GuiService = game:GetService("GuiService")

local player = Players.LocalPlayer

-- Disable default pause modal
GuiService:SetGameplayPausedNotificationEnabled(false)

local function onPauseStateChanged()
	if player.GameplayPaused then
		-- Show custom GUI
	else
		-- Hide custom GUI
	end
end

player:GetPropertyChangedSignal("GameplayPaused"):Connect(onPauseStateChanged)
```

## Runtime debugging

The engine includes multiple on-screen debug panels that can be enabled on the client using keyboard shortcuts. To access streaming debug information:

1. Open the **Network Stats** debug overlay. In a live experience, press <kbd>Shift</kbd><kbd>F3</kbd>. When playtesting in Studio, press <kbd>Shift</kbd><kbd>Ctrl</kbd><kbd>F3</kbd> (Windows) or <kbd>Shift</kbd><kbd>⌘</kbd><kbd>F3</kbd> (Mac).
2. Once the debug overlay is open, press <kbd>Shift</kbd><kbd>1</kbd> repeatedly to cycle through the available panels. The fourth panel is the **Streaming** debug view which displays useful runtime information:
   - Active streaming settings
   - Currently loaded (streamed in) regions
   - Streaming behavior and state

Once enabled, colored highlighted regions appear in the 3D viewport:

<table>
<thead>
	<tr>
		<th>Color</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td><ColorSwatch value="rgb(255,0,0)" /></td>
		<td>Less than [StreamingMinRadius](../../reference/engine/classes/Workspace.md)</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(255,255,0)" /></td>
		<td>Greater than or equal to [StreamingMinRadius](../../reference/engine/classes/Workspace.md) and less than [StreamingTargetRadius](../../reference/engine/classes/Workspace.md)</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(0,0,255)" /></td>
		<td>Equal to [StreamingTargetRadius](../../reference/engine/classes/Workspace.md)</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(0,255,0)" /></td>
		<td>Greater than [StreamingTargetRadius](../../reference/engine/classes/Workspace.md)</td>
	</tr>
</tbody>
</table>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/Streaming-Debug.mp4)




To increase the ability to zoom the default camera considerably far out while debugging, temporarily increase [StarterPlayer.CameraMaxZoomDistance](../../reference/engine/classes/StarterPlayer.md) while in edit mode or [Player.CameraMaxZoomDistance](../../reference/engine/classes/Player.md) during runtime. A value of `1000`, for example, allows you to pull the camera out to view most of the 3D world while still navigating the character around.

Related: [Subject index](../../../Indexes/workspace.md) · [Reference home](../../../INDEX.md)
