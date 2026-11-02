---
title: Script types and locations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: scripting/locations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/locations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Script types and locations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/locations.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import ScriptLocations from '../includes/engine-comparisons/script-locations.md'





For many developers, the fundamental challenge of adapting to Roblox scripting is the importance of file location and the [Script.RunContext](../reference/engine/classes/Script.md) property. Depending on script type, location in the **Explorer**, and run context, scripts can behave very differently. Certain method calls might fail, objects in your game might be inaccessible, or scripts might not run at all.

The reason for this complexity is that Roblox games are multiplayer by default. Scripts need the ability to only run on the server, only run on the client, or be shared across both. The evolution of the Roblox platform over time has further complicated the situation.

## Script types

Roblox has three types of scripts:

- [Script](../reference/engine/classes/Script.md) - Code that runs on either the server or the client, depending on its location and [Script.RunContext](../reference/engine/classes/Script.md) property.
- [LocalScript](../reference/engine/classes/LocalScript.md) - Code that runs only on the client. Does not have a run context.
- [ModuleScript](../reference/engine/classes/ModuleScript.md) - Code that you can reuse in other scripts. Does not have a run context.

When you create a [Script](../reference/engine/classes/Script.md), its default run context is `Legacy`, meaning that it a) is a server-side script and b) only runs if it is in a server container, such as [ServerScriptService](../reference/engine/classes/ServerScriptService.md) or [Workspace](../reference/engine/classes/Workspace.md).

- If you change the script's run context to `Server`, it can now also run in [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md), but we don't recommend it. The contents of that location are replicated to clients, so it's a poor location for server-side scripts.
- If you change the script's run context to `Client`, it can run in [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md). It can also run in [StarterCharacterScripts](../reference/engine/classes/StarterCharacterScripts.md) and [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md). Starter containers are copied to clients, though, so the original script **and** the copy run, which isn't desirable.

To change a script run context, select it in the [Explorer](../studio/explorer.md) and change the value in the [Properties](../studio/properties.md) window.

[Upstream media: RunContext property indicated for a Script.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Script-RunContext.png)

## Recommendations

- Put a single [Script](../reference/engine/classes/Script.md) with a `RunContext` of `Client` into [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md).
- Put a single [Script](../reference/engine/classes/Script.md) with a `RunContext` of `Server` into [ServerScriptService](../reference/engine/classes/ServerScriptService.md).
- Use [ModuleScripts](../reference/engine/classes/ModuleScript.md) for as much client and server code as possible. Require these modules from your client script and your server script.

  This approach gives your code a single entry point on the client and server sides, which simplifies organization and makes it easy to isolate or disable problematic modules. Add a `start()` function to each [ModuleScript](../reference/engine/classes/ModuleScript.md) so that all modules can load before you begin executing their code:

  ```lua title="Sample server script"
  --!strict
  local ServerScriptService = game:GetService("ServerScriptService")
  local SampleModule = require(ServerScriptService.SampleModule)
  local AnotherSampleModule = require(ServerScriptService.AnotherSampleModule)
  SampleModule.start()
  AnotherSampleModule.start()
  ```

  ```lua title="Sample module"
  --!strict
  local CollectionService = game:GetService("CollectionService")

  local NPC_TAG = "npc"

  local SampleModule = {}

  local function setUpNpc(npc: Instance)
      -- initialize each NPC
  end

  local function cleanUpNpc(npc: Instance)
      -- run when event fires
  end

  function SampleModule.start() -- add the function to the table
      -- example loop for setup based on tags
      for _, npc in CollectionService:GetTagged(NPC_TAG) do
          setUpNpc(npc)
      end

      -- run functions when events fire
      CollectionService:GetInstanceAddedSignal(NPC_TAG):Connect(setUpNpc)
      CollectionService:GetInstanceRemovedSignal(NPC_TAG):Connect(cleanUpNpc)
  end

  return SampleModule
  ```

- To share code, use [ModuleScripts](../reference/engine/classes/ModuleScript.md) in `ReplicatedStorage` and require them in both your client script and your server script.
- If necessary for your game, repeat the same pattern in [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md) with a single client script and a minimal number of [ModuleScripts](../reference/engine/classes/ModuleScript.md) to implement a loading screen. To learn more about `ReplicatedFirst`, see [Replication order](attributes.md#replication-order).
- Use [LocalScripts](../reference/engine/classes/LocalScript.md) sparingly. If you must use them, put them in `StarterCharacterScripts`, `StarterPlayerScripts`, `StarterGui`, or `StarterPack`.

  Scripts in these containers clone to player containers rather than running from one location, which can complicate debugging. Using `ReplicatedStorage` for client code lets you click lines in the **Output** window and go to `ReplicatedStorage.YourScript` (the stable location of the script) rather than `Players.YourName.PlayerScripts.YourLocalScript` (the ephemeral location that the script was copied to at runtime).

- Avoid attaching scripts directly to instances in [Workspace](../reference/engine/classes/Workspace.md). Instead, [tag instances](../studio/properties.md#instance-tags) and use [CollectionService](../reference/engine/classes/CollectionService.md) to work with them from a single [ModuleScript](../reference/engine/classes/ModuleScript.md).

  The key exception is if you distribute models or packages on the Creator Store. In that case, you might need to include scripts within the instance hierarchy; specify a `RunContext` for each script to remove ambiguity from how it runs. Explicitly setting this property makes models and packages more likely to work properly from a variety of locations.

### Example project structure

The [Plant](../resources/plant-reference-project.md) reference project shows how you might organize your code in a large, complex game. It stores the vast majority of its code as reusable [ModuleScripts](../reference/engine/classes/ModuleScript.md).

## Script locations

<ScriptLocations components={props.components} />

This image shows which **Explorer** window locations can contain client scripts. Remember, `ReplicatedFirst` and `ReplicatedStorage` can contain [Scripts](../reference/engine/classes/Script.md) with a [RunContext](../reference/engine/classes/BaseScript.md) of [Client](../reference/engine/enums/RunContext.md), whereas the `Starter[]` containers should use [LocalScripts](../reference/engine/classes/LocalScript.md).

[Upstream media: Diagram showing which script locations run on clients.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/client-server/Client-Script-Containers.png)

Related: [Subject index](../../Indexes/scripting.md) · [Reference home](../../INDEX.md)
