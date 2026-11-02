---
title: Roblox for Unreal developers — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: unreal.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/unreal.md
license: CC-BY-4.0 prose; MIT code samples
---

# Roblox for Unreal developers

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/unreal.md) · [Attribution and licenses](../Attribution%20and%20licenses.md)

import ScriptTypes from './includes/engine-comparisons/script-types.md'
import CodeSample from './includes/engine-comparisons/fishing-pole-code-sample.md'
import ScriptLocations from './includes/engine-comparisons/script-locations.md'
import Transforms from './includes/engine-comparisons/transforms.md'

This page contains information to help experienced Unreal Engine developers get started with Roblox, including basic orientation, a conceptual comparison, and key differences between the two platforms.

## Get oriented

[Upstream media: The Unreal Editor user interface with markup to show the various windows and panels.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-comparisons/Unreal-Editor-Layout.png)

[Upstream media: The Roblox Studio user interface with markup to show the various windows and panels.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Studio-Layout.png)

Unreal's **Outliner** and Roblox Studio's [Explorer](studio/explorer.md) are the primary windows for organizing elements in 3D spaces. Both display a hierarchy of objects and folders. However, **Outliner** has a flatter, less defined structure and only shows `Actors`. The **Explorer** window has a deeply nested, strict structure and displays all objects as part of the hierarchy, even objects that would be considered components in Unreal.

The Roblox Studio [Asset Manager](projects/assets/manager.md) and [Toolbox](projects/assets/toolbox.md) overlap with the Unreal **Content Browser**. The **Asset Manager** lets you manage all assets within your game, whereas the **Toolbox** lets you access any assets you've published. The **Toolbox** also lets you search the [Creator Store](production/creator-store.md) for assets from Roblox or the community, similar to the Unreal Engine **Marketplace** but accessible directly from the Studio user interface.

## Philosophical differences

Roblox is a "simulation engine" rather than a traditional game engine. Unreal `Actors` and Roblox [Parts](reference/engine/classes/Part.md) both serve as fundamental building blocks, but in practice, the two are quite different:

- **Representation**: `Actors` in Unreal are a higher-level concept for any object in a level, whereas [Parts](reference/engine/classes/Part.md) in Roblox are designed to represent physical objects like wooden blocks and plastic spheres.
- **Physics**: To perform physics simulations in Unreal, you enable physics within certain components (such as the `StaticMeshComponent`) or by adding components to `Actors`, such as physics constraints. In Roblox, physics are built into the [Parts](reference/engine/classes/Part.md) data type; the engine handles interactions automatically.

You can see the difference immediately if you create an `Actor` and a [Part](reference/engine/classes/Part.md). The `Actor` has little more than a location, rotation, and scale. The [Part](reference/engine/classes/Part.md) has that same information, plus a material and color, values for reflectance and transparency, mass and shape, and much more. The two only start to share similar properties when you compare a `StaticMeshActor` in Unreal to a [MeshPart](reference/engine/classes/MeshPart.md) in Roblox.

<GridContainer numColumns="2">


  [Upstream media: An example Unreal actor in the Details panel.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-comparisons/Unreal-Details-Panel.png)
  
Unreal Editor Details panel





  [Upstream media: An example Roblox part in the Properties window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-comparisons/Studio-Properties.png)
  
Roblox Studio Properties window



</GridContainer>

Another useful comparison is the Unreal `Actor` to the Roblox [Model](reference/engine/classes/Model.md). Models act as a container for a collection of interconnected parts in the same way that `Actors` in Unreal are containers for components. You specify one of the model's parts as its [primary part](parts/models.md#set-a-primary-part) to define the pivot point. Models also hold scripts, animations, sound effects, prompts, constraints, particle emitters, and more.

For example, an Unreal `Actor` might have a `NiagaraComponent` that uses several emitters to achieve the desired visual effect, a mesh for the shape, a physics constraint to add springiness, and a script for player interactivity. In Outliner, you see a single `Actor` named `SpringyFireball`.

In Roblox, a comparable `SpringyFireball` model in the **Explorer** window might look something like this:

```text
Model
|- ParticleEmitter
|- MeshPart
|- SpringConstraint
|- ClickDetector
|  |- Script
```

Roblox's physics-by-default philosophy extends to the process of building 3D models. In Roblox, welding multiple parts together into an [assembly](physics/assemblies.md) is an excellent way to quickly build things, because Roblox treats the welded parts as a single rigid body. This approach isn't practical in Unreal.

Rather than using standard metric units for length and mass, Roblox uses notional units called studs and Roblox Mass Units (RMUs). For approximate metric conversions and recommendations around use, see [Units](physics/units.md).

## Location matters

Roblox games are multiplayer by default, so Roblox Studio includes many different storage locations with specific behaviors. For more information, see [client-server runtime](projects/client-server.md) and [object organization](projects/data-model.md#object-organization).

<ScriptLocations components={props.components} />

## Scripting

<ScriptTypes components={props.components} />

Unreal doesn't have the concept of different script types. If you choose to make a multiplayer game, you write additional code to synchronize game state between the server and the clients.

In Unreal, much of the engine's functionality is available by extending built-in classes like `UObject`, `ACharacters`, `ULevel`, and `UWorld` in C++ or Blueprint. Unreal supports custom events, but many classes include events that the engine automatically invokes as part of the natural life cycle of the level.

Compared to the Unreal "ticking" system, Roblox scripts are much more event-driven. You access similar engine functionality by subscribing to services and listening for updates.

### C++ and Luau

For scripting, Unreal uses C++. Roblox uses [Luau](luau/index.md), a scripting language derived from [Lua 5.1](https://www.lua.org/manual/5.1/).

Compared to Luau, C++ has an overall performance advantage, which might or might not be relevant to the kinds of games you want to build. Luau is gradually typed and has a less verbose syntax. In larger projects, however, gradual typing can introduce categories of bugs that strongly typed languages like C++ avoid, so consider enabling [strict type checking](luau/type-checking.md#inference-modes) in Roblox scripts.

Unreal also includes a visual scripting system called **Blueprints**. Roblox has third-party plugins that offer similar functionality, but no comparable system built-in.

### Luau code sample

<CodeSample components={props.components} />

The Roblox script can be relatively concise because Roblox has many built-in assumptions: a [Player](reference/engine/classes/Player.md) with a [Humanoid](reference/engine/classes/Humanoid.md) character connected to the server and can equip [Tools](reference/engine/classes/Tool.md). These assumptions don't exist in Unreal, so the implementation would be very different.

## Assets

Unreal and Roblox both support importing custom meshes and models in `.fbx` format. Certain types of assets may require specific configurations and export settings from your third-party modeling software. For more information, see the following pages:

- [Importer](studio/importer.md)
- [3D modeling specifications](art/modeling/specifications.md)
- [Blender and Maya export requirements](art/modeling/export-requirements.md)

In Unreal, assets import into your `Content` directory, visible in the **Content Browser**. In Roblox, assets import into your Workspace and into the [Toolbox](projects/assets/toolbox.md) or [Asset Manager](projects/assets/manager.md).

Roblox also offers an open-source [Blender plugin](art/modeling/roblox-blender-plugin.md) to streamline the import process, similar to the **Send to Unreal** feature of Blender Tools.

## Transforms

<Transforms engine="Unreal Engine" components={props.components} />

## Collaboration

In Unreal, you collaborate with version control systems like Perforce or SVN, generally through Unreal's built-in user interface. These version control systems use the centralized "checkout" model that locks files while one person works on them.

Roblox files live in the cloud (although you can export copies), so Roblox Studio provides built-in collaboration workflows for simultaneous editing, group management, permissions, script drafting, and more. See [Collaboration](projects/collaboration.md).



Cloud syncing provides further benefits with [packages](projects/assets/packages.md), the Roblox equivalent of Unreal Blueprint classes. Converting an asset or asset hierarchy to a package helps with local reusability, but also with collaboration. When you or your collaborators publish a new version of a package, you can quickly update existing instances of that package within a game or set them to auto-update.



## Plugins

Similar to Unreal, Roblox Studio supports [plugins](studio/plugins.md), which can simplify or give you additional control over various aspects of the development process. Plugins are available in the [Creator Store](production/creator-store.md), just like assets, many for free.

## Glossary

| Unreal          | Roblox                                                                               | Notes                                                                               |
| :-------------- | :----------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------- |
| Level           | [Place](https://create.roblox.com/docs/projects#places)                                                          |                                                                                     |
| Actor           | [Part](reference/engine/classes/Part.md) or [Model](reference/engine/classes/Model.md)                                                        | See [Philosophical differences](#philosophical-differences).                        |
| Blueprint Class | [Package](projects/assets/packages.md)                                               |                                                                                     |
| Transform       | [CFrame](reference/engine/datatypes/CFrame.md)                                                                    | [CFrame](reference/engine/datatypes/CFrame.md) doesn't include scale information. See [Transforms](#transforms). |
| Outliner        | [Explorer](studio/explorer.md)                                                       |                                                                                     |
| Details panel   | [Properties](studio/properties.md)                                                   |
| Level Viewport  | [3D viewport](studio/ui-overview.md#3d-viewport)                                     |                                                                                     |
| Content Browser | [Asset Manager](projects/assets/manager.md) or [Toolbox](projects/assets/toolbox.md) |                                                                                     |
| Landscape Mode  | [Terrain Editor](studio/terrain-editor.md)                                           |                                                                                     |
| PlayerStart     | [SpawnLocation](reference/engine/classes/SpawnLocation.md)                                                                |                                                                                     |
| Output Log      | [Output](studio/output.md)                                                           |                                                                                     |
| Marketplace     | [Creator Store](production/creator-store.md)                                         |                                                                                     |
| Menu bar        | [Toolbar](studio/ui-overview.md#toolbar-and-mezzanine)                               |                                                                                     |
| Plugin          | [Plugin](studio/plugins.md)                                                          |                                                                                     |

Related: [Subject index](../Indexes/overview.md) · [Reference home](../INDEX.md)
