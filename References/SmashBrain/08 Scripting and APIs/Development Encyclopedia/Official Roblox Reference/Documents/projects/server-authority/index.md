---
title: Server authority model — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: projects/server-authority/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/server-authority/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Server authority model

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/projects/server-authority/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

In a **server authority model**, the server is the single **source of truth** for the entire game state, and clients are only trusted to report their own inputs. This architecture is the core netcode foundation of a fair, competitive game because it prevents entire classes of cheating like flyhacks or speedhacks by never trusting a client to report its own position or state.

## Advantages

In a naive server-owned system, clients would simply send their inputs to the server and display the results of the game sent back by the server. While technically correct, such a system would face significant **input latency** because every player action would have to travel to the server, be processed, and have the result sent back to the client before it could be displayed. For most games, especially those fast‑paced, that round‑trip delay would cause gameplay to feel laggy, unresponsive, and unplayable.

In Roblox's **server authority** model, latency is compensated for by having clients instantly [predict](#client-prediction) the effects of their inputs in addition to sending them to the server. For example, when a player presses a key, the client doesn't wait for the server to respond; instead it **predicts** a few frames ahead of the last known server state. This allows the client to show the result of the input action instantly, effectively hiding network latency and making the game feel responsive.

Sometimes the client will get its prediction wrong ([misprediction](#client-misprediction)) and, because of network latency, the client will not know that it has made a mistake for a few frames. For example:



Your client predicts that you've moved forward, but on the server another player used a stun ability that stopped you from moving. The client and server now have different states.



When a misprediction is detected, the client must correct its prediction based on the server's **authoritative state**. If the authoritative state is different from the client's predicted state, the client must [roll back and resimulate](#rollback-and-resimulation) its predicted frames. This system of client‑side prediction, rollback, and resimulation is known as "latency compensation" and helps make server‑authoritative multiplayer games feel smooth and responsive.



Mispredictions are a **normal and expected** part of the server authority architecture because clients inherently cannot predict other players' inputs, so actions by other players will always trigger some amount of misprediction. When tuned correctly, the resulting corrections are small and should be imperceptible to players. Read further on [advanced techniques](techniques.md) to smooth out and mask network artifacts.



## Setup

The server authority model requires certain other engine technologies to function correctly. Confirm the following property settings on the [Workspace](../../reference/engine/classes/Workspace.md) object in the [Explorer](../../studio/explorer.md):

1. [Workspace.AuthorityMode](../../reference/engine/classes/Workspace.md) must be [Server](../../reference/engine/enums/AuthorityMode.md) (setting this automatically sets the following five).
2. [Workspace.NextGenerationReplication](../../reference/engine/classes/Workspace.md) must be enabled.
3. [Workspace.PlayerScriptsUseInputActionSystem](../../reference/engine/classes/Workspace.md) must be enabled.
4. [Workspace.SignalBehavior](../../reference/engine/classes/Workspace.md) must be [Deferred](../../reference/engine/enums/SignalBehavior.md).
5. [Workspace.UseFixedSimulation](../../reference/engine/classes/Workspace.md) must be enabled.
6. [Workspace.StreamingEnabled](../../reference/engine/classes/Workspace.md) must be enabled.

## Concepts

The server authority system runs on a few core concepts as follows.

### Client prediction

Through **client prediction**, the client simulates a few frames ahead of the last known server state to predict the effects of player inputs immediately. This hides input latency, but the prediction may later turn out to be incorrect ([client misprediction](#client-misprediction)) and thus require correction. The client tries to simulate just far enough ahead of the last known authoritative server state so that its inputs arrive on the server at the intended frame. The number of frames the client will predict ahead of the known server state is based on the latency behind the client and server.

### Client misprediction

When the client receives the authoritative state from the server, it checks that state against a historical record of what it predicted locally for that frame. When there is a difference between what the client [predicted](#client-prediction) and what the server actually did, this is a **misprediction**. Mispredictions can occur for several reasons, including shifts in network latency, other players acting in ways the client didn't anticipate, the game running certain logic exclusively on the server, etc.

If the authoritative state is different from the client's predicted state, the client must [roll back and resimulate](#rollback-and-resimulation).

### Rollback and resimulation

When a client detects a [misprediction](#client-misprediction), it must reset to the server's authoritative state and then resimulate to jump back to its predicted frame. Based on the network latency, the client tries to simulate just far enough ahead of the last known authoritative server state so that its inputs arrive on the server at the intended frame.

```mermaid
block-beta
columns 1

    block:Client
        columns 7

        ClientHeader("<span style="color:white;"><b>Client</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>")
        space:6

        C1["3"]
        C2["4"]
        C3["5"]
        C4["6"]
        C5["<span style="font-size:80%">3 4 5 6</span> 7"]
        C6["8"]
        C7["9"]
    end

    block:Middle
        columns 10

        TimeStart("<span style="color:Grey; font-size:80%;">TIME</span>")
        space:8
        TimeEnd(" ")

        space:10
    end

    block:Server
        columns 7

        ServerHeader(["<span style="color:white;"><b>Server</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>"])
        space:6

        S1["1"]
        S2["2"]
        S3["3"]
        S4["4"]
        S5["5"]
        S6["6"]
        S7["7"]
    end

    TimeStart --> TimeEnd
    C1 --"<span style="color:white; background-color:RoyalBlue;">&nbsp; Input (Frame 3) &nbsp;</span>"--> S3
    S3 --"<span style="color:white; background-color:SeaGreen;">&nbsp; Server State (Frame 3) &nbsp;</span>"--> C5

    style Client fill:RoyalBlue
    style ClientHeader stroke-opacity:0, fill-opacity:0

    style Middle fill-opacity:0, stroke-opacity:0
    style TimeStart fill-opacity:75%, stroke-opacity:75%
    style TimeEnd display:none

    style Server fill:SeaGreen
    style ServerHeader stroke-opacity:0, fill-opacity:0

```




In the above diagram, the client is simulating 2 frames ahead of the server. It sends its inputs for frame 3 which arrive at the intended frame (3) on the server. The server sends the authoritative state for frame 3 and the client receives it on frame 7. The client discovers it mispredicted frame 3 so it resets to the server's frame 3 and resimulates frames 4, 5 and 6 before it simulates frame 7. Players may see a noticeable network artifact such as a sudden movement.




In summary, the **client**:

1. Receives the **authoritative state** from the server and compares it against its own **predicted state**.
2. If the client's prediction was incorrect:
   1. Client rolls back to the last known authoritative state received from the server.
   2. Client resimulates from the authoritative state to its predicted state, re-applying any local inputs.

## Implementation

### Network ownership and prediction

In the server authority model, you're able to keep the core gameplay objects server‑owned without incurring the input latency cost normally associated with server ownership. Things like cars, player characters, or other gameplay‑critical objects can remain server‑owned, even when interacting with other players.

By default, Roblox will automatically predict properties with [simulation access](#simulation-access) near the local player [Character](../../reference/engine/classes/Player.md), but if you want more fine‑grained control, you can explicitly force an instance's prediction on or off with [RunService:SetPredictionMode()](../../reference/engine/classes/RunService.md).

### Simulation sync

In the server authority model, the client and the server must both run the core simulation, and the client's simulation needs to be able to [roll back and resimulate](#rollback-and-resimulation) when a [misprediction](#client-misprediction) occurs. To enable this, write your core logic inside functions bound through [RunService:BindToSimulation()](../../reference/engine/classes/RunService.md) in a [ModuleScript](../../reference/engine/classes/ModuleScript.md) that's initialized on both the client and server.

[Upstream media: Server authority setup](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/ReplicatedStorage-Server-Authority.png)

During a resimulation, Roblox will re-run the functions bound to the simulation via [BindToSimulation()](../../reference/engine/classes/RunService.md). Processing player inputs, interacting with synchronized physics objects, and updating the core game state should live inside those bound functions.

Use `RobloxGlobals.time()` for any time-based logic inside a bound simulation function, such as driving an animation speed or oscillating a value over time. When [Workspace.AuthorityMode](../../reference/engine/classes/Workspace.md) is [AuthorityMode.Server](../../reference/engine/enums/AuthorityMode.md), `time()` is synchronized between the client and the server and uses fixed-step simulation time. During [resimulation](#rollback-and-resimulation), it rewinds to the authoritative frame and advances as the client replays frames, so it returns a consistent value each time a frame is simulated.



Other time functions don't share this behavior. `RobloxGlobals.tick()` and [os.time()](../../reference/engine/libraries/os.md) read the local device clock, while [os.clock()](../../reference/engine/libraries/os.md) measures elapsed time from an arbitrary local baseline. They aren't synchronized between the client and the server and don't roll back during resimulation, so avoid them for simulation-affecting logic.







### Simulation


[ModuleScript](../../reference/engine/classes/ModuleScript.md) named `Simulation` in [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md):

```lua title="Simulation"
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

local Simulation = {}

Simulation.Initialize = function()
	RunService:BindToSimulation(function(deltaTime)
		-- Read player inputs
		-- Update game state
	end)
end

return Simulation
```





### ServerLoader



[Script](../../reference/engine/classes/Script.md) named `ServerLoader` as child of the `Simulation` [ModuleScript](../../reference/engine/classes/ModuleScript.md):

```lua title="ServerLoader"
local Simulation = require(script.Parent)

Simulation:Initialize()
```





### ClientLoader



[LocalScript](../../reference/engine/classes/LocalScript.md) named `ClientLoader` as child of the `Simulation` [ModuleScript](../../reference/engine/classes/ModuleScript.md):

```lua title="ClientLoader"
local Simulation = require(script.Parent)

Simulation:Initialize()
```






### State sync with attributes

Roblox automatically synchronizes all properties with [simulation access](#simulation-access) on predicted instances. For custom data, [attributes](../../studio/properties.md#instance-attributes) are the primary way to synchronize instances marked as predicted; on such instances, any mismatch in attribute values between the server's source of truth and the client's prediction will trigger a full [rollback and resimulation](#rollback-and-resimulation).



Use attributes to store game data that affects your core simulation, including player health, ammunition, inventory, or custom rules (see [limitations](#attribute-limits)).





Only write to attributes on **predicted** instances from within functions bound through [BindToSimulation()](../../reference/engine/classes/RunService.md) to ensure that Roblox can fully track relevant game states and resimulate properly.



#### Attribute limits

In order to be replicated, an attribute must meet all of the following criteria:

- It is among the first 64 attributes on its [Instance](../../reference/engine/classes/Instance.md).
- Its name contains at most 50 characters.
- If a string type attribute, its value contains at most 50 characters.

#### Simulation access

Many properties and methods in the engine API reference include the **Simulation Access** label, for example [BasePart.CFrame](../../reference/engine/classes/BasePart.md). Properties with this label will be predicted by the server authority system. Additionally, only properties and methods with this label can be accessed inside functions bound with [RunService:BindToSimulation()](../../reference/engine/classes/RunService.md).



Simulation restrictions apply based on when code runs, not which Luau thread runs it. Because [task.spawn()](../../reference/engine/libraries/task.md) resumes code immediately, calling it from [BindToSimulation()](../../reference/engine/classes/RunService.md) runs the new thread during simulation and keeps the simulation restrictions. Use [task.defer()](../../reference/engine/libraries/task.md) to schedule code outside simulation and its restrictions.



### Input actions

In a server-authoritative game, the primary way for a client to affect the game's state is through the [Input Action System](../../input/input-action-system.md). These inputs are sent to the server and are replayed during resimulation on the client. As a result, [InputActions](../../reference/engine/classes/InputAction.md) should be used for **all inputs that affect the core simulation** and they should be checked for sanity before they're processed.



To reiterate, do not use traditional events like [UserInputService.InputBegan](../../reference/engine/classes/UserInputService.md) in the core simulation of a server-authoritative game.



Note that [InputContexts](../../reference/engine/classes/InputContext.md) must be a descendent of a [Player](../../reference/engine/classes/Player.md) so that the engine knows who has ownership over the [InputContext](../../reference/engine/classes/InputContext.md). One approach is to add your [InputContexts](../../reference/engine/classes/InputContext.md) to a folder under [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md) and use a [Script](../../reference/engine/classes/Script.md) under [ServerScriptService](../../reference/engine/classes/ServerScriptService.md) to clone the [InputContexts](../../reference/engine/classes/InputContext.md) per player:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/IAS-InputSetup.png)

```lua title="InputSetup"
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local InputsFolder = ReplicatedStorage:WaitForChild("Inputs")

local function onPlayerAdded(player)
	local clone = InputsFolder:Clone()
	clone.Parent = player
end

Players.PlayerAdded:Connect(onPlayerAdded)

for _, player in Players:GetPlayers() do
	onPlayerAdded(player)
end
```

Using this pattern, you can read [InputActions](../../reference/engine/classes/InputAction.md) for all players in [RunService:BindToSimulation()](../../reference/engine/classes/RunService.md) on both client and server to receive the same data for a given frame and record the previous frame's input in an [attribute](../../studio/properties.md#instance-attributes), for example to trigger a character run when a `RunAction` input action is triggered.

### Remote events

[Remote events](../../scripting/events/remote.md) can still be used within the server authority model to facilitate discrete communication between client and server. For example, servers can use remote events to broadcast data about players scoring points or picking up objects, and clients can use remote events as an alternative API for sending inputs to the server, such as for button presses or tapping objects in the 3D world.



[RemoteEvents](../../reference/engine/classes/RemoteEvent.md) might not be consistently ordered with property and attribute updates over the network. For example, if you change a property before firing a remote event on a client, the server might receive the property change after the remote event. To learn more, see [replication order](../../scripting/attributes.md#replication-order).



### Animations, sounds, and effects

Client-side effects like animations and sounds must be written knowing that the client simulation is merely a prediction of the authoritative server state. [BindToSimulation()](../../reference/engine/classes/RunService.md) limits what properties and methods can be called from within bound functions to help guide you in writing only to the synchronized simulation state. Displaying the results of this simulation, triggering effects and sounds, etc. should be done in a separate function connected to [RenderStepped](../../reference/engine/classes/RunService.md) that reads the results of the simulation and triggers the desired effects.

Further guidance around rendering a predicted simulation is covered in the [advanced techniques](techniques.md) guide.

## Example projects

In addition to this documentation, the following templates can help you get started:

<GridContainer numColumns="3">
  

    <a href="https://www.roblox.com/games/134686834388911/Racing-Server-Authority-Template">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/SA-Icon-Racing.jpg)</a>
    
Racing

  

	

    <a href="https://www.roblox.com/games/110687099504272/Soccer-Server-Authority-Template">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/SA-Icon-Soccer.jpg)</a>
    
Soccer

  

	

    <a href="https://www.roblox.com/games/90572444221193/Laser-Tag-Server-Authority-Template">[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/SA-Icon-Laser-Tag.jpg)</a>
    
Laser Tag

  

</GridContainer>

Related: [Subject index](../../../Indexes/projects.md) · [Reference home](../../../INDEX.md)
