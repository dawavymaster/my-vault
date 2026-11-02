---
title: Workspace — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Workspace.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Workspace

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Workspace.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`Workspace` houses 3D objects which are rendered to the 3D world. Objects not
descending from it will not be rendered or physically interact with the world.


The core job of [Workspace](Workspace.md) is to hold objects that exist in the 3D
world, effectively [BaseParts](BasePart.md) and
[Attachments](Attachment.md). While such objects are descendant of
[Workspace](Workspace.md), they will be active. For [BaseParts](BasePart.md), this
means they will be rendered, and physically interact with other parts and the
world. For [Attachments](Attachment.md), this means that objects adorned to
them, such as [ParticleEmitters](ParticleEmitter.md), [Beams](Beam.md),
and [BillboardGuis](BillboardGui.md), will render.

Understanding this behavior is important, as it means objects can be removed
from [Workspace](Workspace.md) when they are not needed. For example, map
[Models](Model.md) can be removed when a different map is being played on.
Objects that are not immediately needed in the 3D world are generally stored
in [ReplicatedStorage](ReplicatedStorage.md) or [ServerStorage](ServerStorage.md).

In its role as the holder of active 3D objects, [Workspace](Workspace.md) includes a
number of useful functions related to parts, their positions, and joints
between them.

#### Accessing the Workspace

[Workspace](Workspace.md) can be accessed several ways, all of which are valid.

- `workspace`
- `game:GetService("Workspace")`
- `game.Workspace`

#### Notes

- Objects that require adornment, such as
  [ParticleEmitters](ParticleEmitter.md) and
  [BillboardGuis](BillboardGui.md), will be at the
  
`(0, 0, 0)`
 position when parented to
  [Workspace](Workspace.md) without an adornee otherwise being set.
- The [Model:MakeJoints()](Model.md) and [Model:BreakJoints()](Model.md) methods
  inherited from the [Model](Model.md) class are overridden by
  [Workspace:MakeJoints()](Workspace.md) and [Workspace:BreakJoints()](Workspace.md) which can
  only be used in plugins.
- It is impossible to delete [Workspace](Workspace.md).
- [Workspace](Workspace.md) automatically cleans up [BaseParts](BasePart.md) that
  fall beneath
  [FallenPartsDestroyHeight](Workspace.md).
- A client's current [Camera](Camera.md) object can be accessed using the
  [Workspace.CurrentCamera](Workspace.md) property.
- The [Terrain](Terrain.md) object can be accessed using the
  [Workspace.Terrain](Workspace.md) property.


**Inherits:** [WorldRoot](WorldRoot.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** BaseParts

## Properties

### Workspace.AirDensity

The air density at ground level, used in the aerodynamic force model.


The ground level (**Y** of 0) air density in RMU/stud&sup3; units (see
[Roblox Units](https://create.roblox.com/docs/physics/units.md%29), used to calculate the
aerodynamic force if [Workspace.FluidForces](Workspace.md) is
[Experimental](../enums/FluidForces.md). The default corresponds to realistic sea
level air density at standard temperature and pressure. Air density decays
as the **Y** altitude increases, reaching 5% of its ground level value at
100,000 studs. Below **Y** of 0, the air density is fixed at the input
value.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AirProperties

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Environment"]

**Simulationaccess:** true

### Workspace.AirTurbulenceIntensity

Controls the strength of turbulence present in the wind velocity field,
affecting the aerodynamic force model.


Controls the intensity of turbulence by determining the magnitude of
fluctuations in wind velocities. Ranges from `0` to `1`, with a value of
`0` disabling turbulence and a value of `1` providing the most intense
turbulence. The values of `AirTurbulenceIntensity` roughly correspond to
the following levels:

- `(0, 0.4]`: Low intensity turbulence
- `(0.4, 0.7]`: Moderate intensity turbulence
- `(0.7, 1]`: High intensity turbulence

The magnitude of the fluctuations at a fixed intensity scale linearly with
the magnitude of the global wind, except in the case that the global wind
is zero. When the global wind is zero, the magnitude of the fluctuations
scale exponentially with `AirTurbulenceIntensity`, allowing low and high
intensity turbulence to exist with wind velocities that still average out
to zero.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AirProperties

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics", "Environment"]

**Simulationaccess:** true

### Workspace.AllowThirdPartySales

Determines whether assets created by other users can be sold in the game.


This [Workspace](Workspace.md) property determines whether assets created by other
uses can be sold in the game.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Monetization"]

### Workspace.AuthorityMode

Sets the server authority mode.


Sets the server authority mode. See [AuthorityMode](../enums/AuthorityMode.md) for options.


**Type:** AuthorityMode

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.AvatarUnificationMode

Enables the R6 to R15 adapter, allowing R15 avatars to join R6
experiences.


When [AvatarUnificationMode.Enabled](../enums/AvatarUnificationMode.md), R15 avatars can join R6
experiences via the R6 to R15 adapter. R15 characters receive invisible
adapter parts with R6-compatible names welded to their corresponding R15
parts, preserving R6-like scale and movement while enabling R15 features
such as layered clothing and animatable heads. Only relevant when the
experience's avatar type is set to R6.


**Type:** AvatarUnificationMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.ClientAnimatorThrottling

Specifies the animation throttling mode for the local client.


Specifies the [ClientAnimatorThrottlingMode](../enums/ClientAnimatorThrottlingMode.md) to use for the local
client.

When enabled, animations on remotely-simulated [Model](Model.md) instances
will begin to throttle. The throttler calculates throttling intensity
using:

- Visibility of a [Model](Model.md) in relation to the [Camera](Camera.md)
- In-game FPS
- Number of active animations


**Type:** ClientAnimatorThrottlingMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### Workspace.CurrentCamera

The [Camera](Camera.md) object being used by the local player.


The [Camera](Camera.md) object being used by the local player.

#### How to use CurrentCamera

When looking for a client's [Camera](Camera.md) object, use this property
rather than looking for a child of [Workspace](Workspace.md) named "Camera".

When you set this property, all other `Camera` objects in the `Workspace`
are destroyed, including the previous `CurrentCamera`. If you set this
property to `nil` or to a camera that is not a descendant of the Workspace
(or the `CurrentCamera` is otherwise destroyed), a new `Camera` will be
created and assigned. Avoid these scenarios, as destroying the camera can
have unintended consequences.

For more information, see
[Script the camera](../../../workspace/camera/index.md#script-the-camera).


**Type:** Camera

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Workspace.DistributedGameTime

The amount of time, in seconds, that the game has been running.


The amount of time, in seconds, that the game has been running.

Despite the title, this value is currently not 'Distributed' across the
client and the server. Instead, on the server it represents how long the
server has been running. On the client, it represents how long the client
has been connected to the server.

Developers should not rely on the above behavior, and it is possible this
property will be synchronized across clients and the server in the future.

Those looking for the time since the program started running should use
the 'time' function instead. See below for a comparison between
DistributedGameTime and its alternatives.


**Code Samples:** ["Workspace-DistributedGameTime"]

**Type:** double

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Workspace.EnableSLIMAvatars

Controls whether SLIM rendering is used for avatars in the experience.


This [RolloutState](../enums/RolloutState.md) property controls whether a
[SLIM](../enums/ModelLevelOfDetail.md) model is generated for avatar characters in
the experience. When enabled and instance streaming is active, avatars
render using SLIM in the same way that setting [Model.LevelOfDetail](Model.md)
to [SLIM](../enums/ModelLevelOfDetail.md) works for other models.

When set to [Enabled](../enums/RolloutState.md), avatars use SLIM rendering. When
set to [Disabled](../enums/RolloutState.md), avatars use the traditional rendering
approach. [Default](../enums/RolloutState.md) follows the current engine-wide
rollout state.

This property cannot be set through developer-facing Luau and must be set
in Studio through the Properties window, Command Bar, or a plugin.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### Workspace.FallenPartsDestroyHeight

Determines the height at which falling [BaseParts](BasePart.md) and
their ancestor [Models](Model.md) are removed from [Workspace](Workspace.md).


This property determines the height at which the engine automatically
removes falling [BaseParts](BasePart.md) and their ancestor
[Models](Model.md) from [Workspace](Workspace.md) by parenting them to `nil`.
This is to prevent parts that have fallen off the map from continuing to
fall forever.

If a part removed due to this behavior is the last part in a
[Model](Model.md), that model will also be removed. This applies to all model
ancestors of the part.

This property is clamped between -50,000 and 50,000 because
[BaseParts](BasePart.md) do not simulate or render properly at a great
distance from the origin due to floating point inaccuracies.

This property can be read by scripts, but can only be set by plugins, the
command bar, or the properties window in Studio.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Workspace.FallHeightEnabled

Controls whether parts that fall below
[Workspace.FallenPartsDestroyHeight](Workspace.md) are automatically destroyed.


When `false`, the kill plane defined by
[Workspace.FallenPartsDestroyHeight](Workspace.md) is disabled and falling parts
are not automatically removed. Defaults to `true`.

This property can be read by scripts but can only be set by plugins, the
command bar, or the properties window in Studio.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Workspace.FilteringEnabled

Determines whether changes made from the client will replicate to the
server or not.


This property is discontinued and no longer takes effect.


**Type:** boolean

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is discontinued.


**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Workspace.FluidForces

Determines whether the physics engine computes aerodynamic forces on
[BaseParts](BasePart.md) whose
[EnableFluidForces](BasePart.md) property is true.


With this property enabled, the physics engine computes aerodynamic forces
on [BaseParts](BasePart.md) whose
[EnableFluidForces](BasePart.md) property is true. The
default, [Default](../enums/FluidForces.md), disables aerodynamic forces. Note
that this property cannot be set through developer-facing Luau and instead
must be toggled in Studio.


**Type:** FluidForces

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.GlobalWind

Specifies the global wind vector for animated terrain grass, dynamic
clouds, and particles.


This property specifies the direction and strength that wind blows through
the experience, affecting terrain grass, dynamic clouds, and particles.
See the [Global Wind](../../../environment/global-wind.md) article for
details.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** AirProperties

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Workspace.Gravity

Determines the acceleration due to gravity applied to falling
[BaseParts](BasePart.md).


Determines the acceleration due to gravity applied to falling
[BaseParts](BasePart.md). This value is measured in studs per second
squared and by default is set to 196.2 studs/second<sup>2</sup>. By
changing this value, developers can simulate the effects of lower or
higher gravity in game.


**Code Samples:** ["Low-Gravity-Button"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

**Simulationaccess:** true

### Workspace.IKControlConstraintSupport

Enables support for constraints for IKControls. If disabled, IKControls
ignore physics constraints.


Enables support for constraints for IKControls. The `Default` value is the
same as `Enabled`. If disabled, IKControls ignore physics constraints. See
[IKControl](IKControl.md) for additional details.


**Type:** IKControlConstraintSupport

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.ImprovedAnimationConstraint

Controls whether improved behavior is enabled for
[AnimationConstraints](AnimationConstraint.md).


When enabled, [AnimationConstraints](AnimationConstraint.md) use
separate strength and damping settings for linear and angular motion.
[Default](../enums/RolloutState.md) follows the default for this feature.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.ImprovedPhysicsReplication

Controls whether the experience uses the improved physics replication path
between the server and clients.


When enabled, the experience uses the improved physics replication path.
[Default](../enums/RolloutState.md) follows the default for this feature.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.InsertPoint

The world position at which new objects are placed when inserted from the
toolbox.


Stores the world-space position used when inserting new objects into the
workspace via the Studio IDE.


**Type:** Vector3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.InterpolationThrottling

Deprecated setting that configured the interpolation throttling mode; it
no longer takes effect.


This property has `Physics` read security and `Plugin` write security. It
is hidden in the Studio Properties window. Do not use it for new work.


**Type:** InterpolationThrottlingMode

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property should not be used for new work.


**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

### Workspace.LayeredClothingCacheOptimizations

Controls whether layered clothing cache optimizations are enabled.


Controls whether the engine caches layered clothing rendering data to
improve performance for experiences with many characters wearing layered
clothing. [Default](../enums/RolloutState.md) follows the current engine-wide
rollout state.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Workspace.LuauTypeCheckMode

Sets the Luau type checking mode for scripts in the experience.


Controls the Luau type checking mode applied to scripts in the experience.
See [LuauTypeCheckMode](../enums/LuauTypeCheckMode.md) for the available modes.


**Type:** LuauTypeCheckMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scripting

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["PluginOrOpenCloud"]

### Workspace.MeshPartHeadsAndAccessories

Sets whether character Heads and Accessories should be downloaded as
MeshParts.


Sets whether character Heads and Accessories should be downloaded as
[MeshParts](MeshPart.md). The `Default` value is the same as `Enabled`.
If this feature is enabled, built-in avatars will use
[MeshParts](MeshPart.md) for the character's head and accessories.


**Type:** MeshPartHeadsAndAccessories

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.MeshStreamingAndImprovedLods

Controls whether the experience uses the new mesh streaming and improved
LOD system.


This [RolloutState](../enums/RolloutState.md) property determines whether the experience uses
the new mesh streaming and Wild Mesh Simplifier LOD system. When set to
[Enabled](../enums/RolloutState.md), mesh requests fetch the lowest quality LOD
first and stream in higher detail over time. When set to
[Disabled](../enums/RolloutState.md), the legacy mesh loading behavior is used.
[Default](../enums/RolloutState.md) follows the current engine-wide rollout state.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.ModelStreamingBehavior

Controls how [Models](Model.md) are replicated in experiences when
instance streaming is enabled.


This [ModelStreamingBehavior](../enums/ModelStreamingBehavior.md) property controls how
[Models](Model.md) are replicated in experiences when instance streaming
is enabled.


**Type:** ModelStreamingBehavior

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.NextGenerationReplication

When `true`, enables an alternate replication system that alters and
improves how properties are replicated under the hood.


When `true`, enables an alternate replication system that alters and
improves how properties are replicated under the hood; note that when
`true`, you should not rely on the ordering of property replication and
remote events.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.NextGenerationReplicationAlias

**Type:** RolloutState

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.PathfindingUseImprovedSearch

Controls whether an improved search algorithm is used by
[PathfindingService](PathfindingService.md).


When [Enabled](../enums/PathfindingUseImprovedSearch.md),
[PathfindingService](PathfindingService.md) uses an improved pathfinding algorithm.
[Default](../enums/PathfindingUseImprovedSearch.md) follows the current
engine-wide rollout state.


**Type:** PathfindingUseImprovedSearch

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.PhysicsSteppingMethod

Sets how the solver will advance the physics simulation forward in time.


Sets how the solver will advance the physics simulation forward in time.
This option cannot be set through developer-facing Luau and must be set
from the **PhysicsSteppingMethod** property of **Workspace** within
Studio. See
[Adaptive Timestepping](../../../physics/adaptive-timestepping.md) for
details.

Note that when assemblies of different simulation rates become connected
via [Constraints](Constraint.md) or collisions, the combined mechanism
will default to the highest simulation rate for stability.


**Type:** PhysicsSteppingMethod

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.PlayerCharacterDestroyBehavior

Controls whether the engine automatically calls `Destroy()` on a player's
character when it is replaced and on the `Player` object when the player
leaves.


When enabled, the engine automatically calls `Destroy()` on a player's old
character when it is replaced (for example, on respawn) and on the
[Player](Player.md) object itself when the player leaves the server.


**Type:** PlayerCharacterDestroyBehavior

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.PlayerScriptsUseInputActionSystem

Controls whether the built-in player scripts are updated to use the Input
Action System.


Controls whether the built-in player scripts are updated to use the
[Input Action System](../../../input/input-action-system.md). When
enabled, the player scripts live under [StarterPlayer](StarterPlayer.md) (controlled
by [StarterPlayer.CreateDefaultPlayerModule](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer.md%29) and the server is able
to process player inputs.


**Type:** RolloutState

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.PlayerScriptsUseInputActionSystemAlias

**Type:** RolloutState

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.PredictiveStreamingMode

Controls whether the engine can make predictive streaming decisions.


When enabled, the engine can prepare content for anticipated changes to a
player's replication focus. This includes movement along likely paths,
predicted spawn locations, and large changes in focus position.
[Default](../enums/PredictiveStreamingMode.md) currently behaves like
[Disabled](../enums/PredictiveStreamingMode.md).


**Type:** PredictiveStreamingMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.PrimalPhysicsSolver

Controls whether the experimental Primal Physics Solver is enabled.


The Primal Physics Solver is an experimental constraint solver that can
improve accuracy in complex setup. Setting this property to
[Experimental](../enums/PrimalPhysicsSolver.md) enables it.


**Type:** PrimalPhysicsSolver

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.RejectCharacterDeletions

Controls whether the server rejects attempts by clients to delete player
characters from the workspace.


When enabled, the server ignores client requests to delete player
[character](Model.md) objects from the workspace, preventing exploits
that attempt to abuse this replication path.
[Default](../enums/RejectCharacterDeletions.md) is currently equivalent to
`Enabled`.


**Type:** RejectCharacterDeletions

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Networking

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.RenderingCacheOptimizations

Controls whether rendering cache optimizations are enabled.


Controls whether the engine caches rendering state data to reduce
redundant per-frame work. When enabled, the renderer can skip recomputing
state for static objects, improving frame rates in scenes with many parts.


**Type:** RenderingCacheOptimizationMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### Workspace.ReplicateInstanceDestroySetting

Controls how `Instance:Destroy()` calls are replicated from the server to
clients.


Determines the replication behavior when `Instance:Destroy()` is called on
the server. When [Enabled](../enums/ReplicateInstanceDestroySetting.md), the
engine uses improved replication semantics for instance destruction.


**Type:** ReplicateInstanceDestroySetting

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.Retargeting

Controls whether animation retargeting is enabled for character
animations.


Sets the animation retargeting mode. Retargeting adapts animations to
character rigs of different proportions, allowing a single animation to
play correctly on characters of varying sizes and shapes.


**Type:** AnimatorRetargetingMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### Workspace.SandboxedInstanceMode

Controls whether sandboxed instance mode (script capabilities) is enabled.


When set to [Experimental](../enums/SandboxedInstanceMode.md), the engine enables
sandboxed instance mode, which lets you use script capabilities.


**Type:** SandboxedInstanceMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Permissions

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.SignalBehavior

Configures when the engine resumes event handlers.


This property determines whether event handlers will be resumed
immediately when the event fires, or deferred and then resumed at a later
resumption point. Resumption points currently include:

- Input processing (resumes once per input to be processed, see
  [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService.md%29)
- [RunService.PreRender](RunService.md)
- Legacy waiting script resumption such as `wait()`, `spawn()`, and
  `delay()`
- [RunService.PreAnimation](RunService.md)
- [RunService.PreSimulation](RunService.md)
- [RunService.PostSimulation](RunService.md)
- Waiting script resumption such as [task.wait()](../libraries/task.md),
  [task.spawn()](../libraries/task.md), and [task.delay()](../libraries/task.md)
- [RunService.Heartbeat](RunService.md)
- [DataModel.BindToClose](DataModel.md)

For more information, see
[Deferred Events](../../../scripting/events/deferred.md).


**Type:** SignalBehavior

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.SignalBehaviorAlias

**Type:** SignalBehavior

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.StreamingEnabled

Whether content streaming is enabled for the place.


This property determines whether in-experience content streaming is
enabled for the place. This property is not scriptable and therefore must
be set on the `Workspace` object in Studio.

#### See also

- [Workspace.StreamingMinRadius](Workspace.md)
- [Workspace.StreamingTargetRadius](Workspace.md)
- [Workspace.StreamingIntegrityMode](Workspace.md)


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.StreamingEnabledAlias

**Type:** boolean

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.StreamingIntegrityMode

Determines whether streaming integrity mode is active.


If instance [streaming](../../../workspace/streaming/index.md) is enabled,
an experience may behave in unintended ways if a player's character moves
into a region of the world that has not been streamed to their client. The
streaming integrity feature offers a way to avoid those potentially
problematic situations.


**Type:** StreamingIntegrityMode

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.StreamingMinRadius

Minimum distance that content will be streamed to players with high
priority.


This property indicates the radius around the player's character or the
current [ReplicationFocus](Player.md) in which content
will be streamed in at the highest priority. Defaults to 64 studs.

Care should be taken when increasing the default minimum radius since
doing so will require more memory and more server bandwidth at the expense
of other components.

#### See also

- [Workspace.StreamingEnabled](Workspace.md) which controls whether content
  streaming is enabled
- [Workspace.StreamingTargetRadius](Workspace.md)
- [Workspace.StreamingIntegrityMode](Workspace.md)


**Type:** int

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.StreamingTargetRadius

Maximum distance that content will be streamed to players.


This property controls the maximum distance away from the player's
character or the current [ReplicationFocus](Player.md)
in which content will be streamed in. Defaults to 1024 studs.

Note that the engine is allowed to retain previously loaded content beyond
the target radius, memory permitting.

#### See also

- [Workspace.StreamingEnabled](Workspace.md) which controls whether content
  streaming is enabled
- [Workspace.StreamingMinRadius](Workspace.md)
- [Workspace.StreamingIntegrityMode](Workspace.md)


**Type:** int

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.StreamOutBehavior

Configures how the engine decides when to stream content away from
players.


This property controls where content will be unloaded from the
[ReplicationFocus](Player.md) based on device memory
conditions, or based on the streaming radius.

#### See also

- [Workspace.StreamingEnabled](Workspace.md) which controls whether content
  streaming is enabled
- [Workspace.StreamingMinRadius](Workspace.md)
- [Workspace.StreamingTargetRadius](Workspace.md)
- [Workspace.StreamingIntegrityMode](Workspace.md)


**Type:** StreamOutBehavior

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Streaming

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.Terrain

A reference to the [Terrain](Terrain.md) object parented to the
[Workspace](Workspace.md).


This property is a reference to the [Terrain](Terrain.md) object parented to the
[Workspace](Workspace.md).

[Upstream media: Terrain object within the Workspace hierarchy](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace-Terrain.png)

See [Environmental Terrain](../../../parts/terrain.md) for more
information.


**Type:** Terrain

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.TouchesUseCollisionGroups

Determines whether [parts](BasePart.md) in different groups set to not
collide will ignore collisions and touch events.


This property determines whether [parts](BasePart.md) in different
groups set to not collide will ignore collisions and touch events. By
default, the value of this property is set to `false`.

When this property is enabled, parts in different groups set to not
collide will also ignore the [CanTouch](BasePart.md) property,
similar to how [BasePart.CanCollide](BasePart.md) is ignored. For more
information on the behavior of CanTouch, please visit its property page.


**Type:** boolean

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.UseFixedSimulation

When `true`, enables [RunService:BindToSimulation()](RunService.md) which calls a
function at a fixed frequency, updates physics stepping logic, and makes
the `RobloxGlobals.time()` function return the fixed stepped frame
time.


When `true`, enables [RunService:BindToSimulation()](RunService.md) which calls a
function at a fixed frequency. Also updates physics stepping logic such
that character controller updates and joint transforms are performed at a
fixed frequency rather than once per frame, as well as makes the
`RobloxGlobals.time()` function return the fixed stepped frame
time.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### Workspace.UseFixedSimulationAlias

**Type:** RolloutState

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Server Authority

**Serialization:** {"can_load": false, "can_save": false}

### Workspace.UseNewLuauTypeSolver

Controls whether the new Luau type solver is used for type inference.


This [RolloutState](../enums/RolloutState.md) property controls whether the new Luau type
solver is used for type inference and type checking in scripts. The new
type solver provides improved accuracy and performance for type analysis.
Note that [Workspace.LuauTypeCheckMode](Workspace.md) controls the mode (strict,
nonstrict, etc.) while this property controls which solver implementation
is active. [Default](../enums/RolloutState.md) follows the current engine-wide
rollout state.


**Type:** RolloutState

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scripting

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### Workspace:ApplyRecommendedStreamingSettings

Applies Roblox's recommended instance streaming settings to the
[Workspace](Workspace.md).


Applies the current recommended instance streaming settings to the
[Workspace](Workspace.md). Only settings that differ from their recommended values
are changed.


**Returns**

- result (`boolean`): `true` if one or more streaming properties were changed; `false` if
every value already matched its recommended setting.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Workspace:BreakJoints

Goes through all [BaseParts](BasePart.md) given, breaking any joints
connected to these parts.


Goes through all [BaseParts](BasePart.md) given, breaking any joints
connected to these parts. This function will break any of the following
types of joints:

- [JointInstances](JointInstance.md) such as [Welds](Weld.md)
- [WeldConstraints](WeldConstraint.md)

Unlike [Model:MakeJoints()](Model.md), this function requires an array of
[BaseParts](BasePart.md) as a parameter. This array is given as follows:

```lua
local Workspace = game:GetService("Workspace")

Workspace:BreakJoints({part1, part2, part3})
```

Note, this function cannot be used in developer-facing Luau and will only
function in plugins.


**Parameters**

- objects (`Instances`): An array of [BaseParts](BasePart.md) for whom joints are to be
broken.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Workspace:GetNumAwakeParts

Returns the number of [BaseParts](BasePart.md) that are deemed
physically active, due to being recently under the influence of physics.


Returns the number of [BaseParts](BasePart.md) that are deemed
physically active, due to being recently under the influence of physics.

This function provides a measure of how many [BaseParts](BasePart.md)
are being influenced by, or recently under the influence of, physical
forces.

```
local Workspace = game:GetService("Workspace")

print(Workspace:GetNumAwakeParts())
```

In order to ensure good performance, the engine sets
[BaseParts](BasePart.md) in which physics are not being applied to a
"sleeping" state. [BaseParts](BasePart.md) with
[BasePart.Anchored](BasePart.md) set to `true`, for example, will always be
sleeping as physics doesn't apply to them. When a force is applied to a
non‑anchored [BasePart](BasePart.md), an "awake" state will be applied. Whilst a
[BasePart](BasePart.md) is awake, the physics engine will perform continuous
calculations to ensure physical forces interact correctly with the part.
Once the [BasePart](BasePart.md) is no longer subject to physical forces, it will
revert to a "sleeping" state.


**Returns**

- result (`int`): The number of awake parts.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Workspace:GetPhysicsThrottling

Returns an integer, between 0 and 100, representing the percentage of real
time that physics simulation is currently being throttled to.


Returns an integer, between `0` and `100`, representing the percentage of
real time that physics simulation is currently being throttled to. Physics
throttling occurs when the physics engine detects it cannot keep up with
the game in real time. When physics is being throttled, it will update
less frequently causing [BaseParts](BasePart.md) to appear to move
slower.

Objects associated with [Humanoids](Humanoid.md) are exempt from physics
throttling.

#### See also

- [Workspace:SetPhysicsThrottleEnabled()](Workspace.md).


**Returns**

- result (`int`): The percentage of real time that physics simulation is currently being
throttled to.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Workspace:GetRealPhysicsFPS

Returns the number of frames per second that physics is currently being
simulated at.


Returns the number of frames per second that physics is currently being
simulated at.

#### Using GetRealPhysicsFPS to combat exploiters

A common use of this function is to detect if exploiters are increasing
their local physics frame rate to move faster. This is generally done by
comparing the result returned by a client's GetRealPhysicsFPS to a maximum
that will not be breached in normal circumstances (usually 65 or 70). If
this limit is breached, developers can use the [Player:Kick()](Player.md)
function to remove that [Player](Player.md) from the game. It is important to
remember that, although this practice may be effective sometimes,
client-side anti-exploiter measures are never 100% reliable.


**Code Samples:** ["Workspace-GetRealPhysicsFPS1"]

**Returns**

- result (`double`): Returns the number of frames per second that physics is currently
being simulated at.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Workspace:GetServerTimeNow

Returns the server's Unix time in seconds.


This method returns the client's best approximation of the current time on
the server. It is useful for creating synchronized experiences, as every
client will get roughly the same results regardless of their timezone or
local clock.

This method returns a Unix timestamp, similar to [os.time()](../libraries/os.md),
that you can use with [os.date()](../libraries/os.md) or
[DateTime.fromUnixTimestamp()](../datatypes/DateTime.md). The timestamp is smoothed so
that:

- It is monotonic; its value will never decrease.
- It moves at the same rate as the local clock to within 0.6%.

This method is useful for making sure an event starts at the right
real-world time and for periodic adjustments to keep a series of events in
sync. For benchmarking or other use cases that require higher precision,
consider [os.clock()](../libraries/os.md).

This method relies on the server, so calling it from a client that isn't
connected will throw an error. Also note that this method is not suitable
for things like timed rewards, as it is not secure compared to tracking
such timers on the server.

#### See also

- [DistributedGameTime](Workspace.md), a game-time
  clock
- [os.time()](../libraries/os.md)
- [DateTime](../datatypes/DateTime.md)


**Returns**

- result (`double`): The estimated Unix timestamp on the server.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Workspace:JoinToOutsiders

Creates joints between the specified [Parts](BasePart.md) and any
touching parts depending on the parts' surfaces and the specified joint
creation mode.


This function creates joints between the specified [Parts](BasePart.md)
and any touching parts depending on the parts' surfaces and the specified
joint creation mode.

This function creates joints between the specified Parts and any planar
touching surfaces, depending on the parts' surfaces and the specified
joint creation mode.

- Glue, Studs, Inlets, Universal, Weld, and Smooth surfaces will all
  create Weld instances.
- Spheres will not surface-weld to anything. The rounded sides of
  cylinders will not surface-weld, but the flat end sides will.
- Hinge and Motor surfaces will still create [Rotate](Rotate.md) and
  [RotateP](RotateP.md) joint instances, regardless of part shape.

The first parameter is an array of [BaseParts](BasePart.md). Joints will
only be created between the parts in the array and not in the array.
Joints will not be created between the parts in the array.

The second parameter is a [JointCreationMode](../enums/JointCreationMode.md) that determines how
joints will be created. Passing in either enum value,
[Enum.JointCreationMode.All](../enums/JointCreationMode.md) or
[Enum.JointCreationMode.Surface](../enums/JointCreationMode.md), has the same
behavior which equates to Join Always

This function is used by the Roblox Studio **Move** tool when the user
finishes moving a selection. In conjunction with
[Plugin:GetJoinMode()](Plugin.md) and [Workspace:UnjoinFromOutsiders()](Workspace.md)
it can be used to retain join functionality when developing custom studio
build tools. See the snippets below for an example.

```lua
local Workspace = game:GetService("Workspace")

-- Finished moving a selection; make joints
local function finishedMovingParts(parts)
	local joinMode = Plugin:GetJoinMode()
	Workspace:JoinToOutsiders(parts, joinMode)
end
```

```lua
local Workspace = game:GetService("Workspace")

-- Started moving a selection; break joints
local function startMovingParts(parts)
	Workspace:UnjoinFromOutsiders(parts)
end
```


**Parameters**

- objects (`Instances`): An array of [BaseParts](BasePart.md) for whom joints are to be made.


- jointType (`JointCreationMode`): The [JointCreationMode](../enums/JointCreationMode.md) to be used. Passing in
[Enum.JointCreationMode.All](../enums/JointCreationMode.md) or
[Enum.JointCreationMode.Surface](../enums/JointCreationMode.md) has the same
behavior which equates to Join Always.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Workspace:MakeJoints

Goes through all [BaseParts](BasePart.md) given. If any part's side has
a [SurfaceType](../enums/SurfaceType.md) that can make a joint it will create a joint with any
adjacent parts.


**Deprecated**

SurfaceType based joining is deprecated, do not use MakeJoints for new
projects. [WeldConstraints](WeldConstraint.md) and
[HingeConstraints](HingeConstraint.md) should be used instead.

Goes through all [Parts](BasePart.md) given. If any part's side has a
[SurfaceType](../enums/SurfaceType.md) that can make a joint it will create a joint with any
adjacent parts.

Joints will be created between the specified Parts and any planar touching
surfaces, depending on the parts' surfaces.

- Smooth surfaces will not create joints
- Glue surfaces will create a [Glue](Glue.md) joint
- Weld will create a [Weld](Weld.md) joint with any surface except for
  Unjoinable
- Studs, Inlet, or Universal will each create a [Snap](Snap.md) joint with
  either of other the other two surfaces (e.g. Studs with Inlet and
  Universal)
- Hinge and Motor surfaces create [Rotate](Rotate.md) and [RotateV](RotateV.md) joint
  instances

Unlike [Model:MakeJoints()](Model.md), this function requires an array of
parts as a parameter. This array is given as follows:

```
local Workspace = game:GetService("Workspace")

Workspace:MakeJoints({part1, part2, part3})
```

Joints are broken if enough force is applied to them due to an
[Explosion](Explosion.md), unless a [ForceField](ForceField.md) object is parented to the
[BasePart](BasePart.md) or ancestor [Model](Model.md). For this reason, they are
often used to make simple destructible buildings and other models.


**Parameters**

- objects (`Instances`): An array of [parts](BasePart.md) for whom joints are to be made.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### Workspace:PGSIsEnabled

Returns `true` if the game has the PGS Physics solver enabled.


Returns `true` if the game has the PGS Physics solver enabled.

As [Workspace.PGSPhysicsSolverEnabled](Workspace.md) cannot be accessed by
scripts, the PGSIsEnabled function allows developers to tell which physics
solver the game is using.


**Returns**

- result (`boolean`): True if the PGS solver is enabled.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Workspace:UnjoinFromOutsiders

Breaks all joints between the specified [BaseParts](BasePart.md) and
other [BaseParts](BasePart.md).


Breaks all joints between the specified [BaseParts](BasePart.md) and
other [BaseParts](BasePart.md).

This function requires an array of [BaseParts](BasePart.md). Note,
joints will not be broken between these [BaseParts](BasePart.md) (each
other), only between these [BaseParts](BasePart.md) and other
[BaseParts](BasePart.md) not in the array.

This function is used by the Roblox Studio **Move** tool when the user
starts moving a selection. In conjunction with
[Plugin:GetJoinMode()](Plugin.md) and [Workspace:JoinToOutsiders()](Workspace.md) it
can be used to retain join functionality when developing custom Studio
build tools. See the snippets below for an example.

```
local Workspace = game:GetService("Workspace")

-- Finished moving a selection; make joints
local function finishedMovingParts(parts)
	local joinMode = Plugin:GetJoinMode()
	Workspace:JoinToOutsiders(parts, joinMode)
end
```

```
local Workspace = game:GetService("Workspace")

-- Started moving a selection; break joints
local function startMovingParts(parts)
	Workspace:UnjoinFromOutsiders(parts)
end
```


**Parameters**

- objects (`Instances`): An array of [BaseParts](BasePart.md) for whom joints are to be
broken.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Physics"]

### Workspace:ZoomToExtents

Positions and zooms the [Workspace.CurrentCamera](Workspace.md) to show the extent
of [BaseParts](BasePart.md) currently in the [Workspace](Workspace.md).


Positions and zooms the [Workspace.CurrentCamera](Workspace.md) to show the extent
of [BaseParts](BasePart.md) currently in the [Workspace](Workspace.md). It
exhibits similar behavior to the "focus" command but it shows the extents
of the [Workspace](Workspace.md) rather than the currently selected object.

This function cannot be used in developer-facing Luau but will function in
the Command Bar or plugins.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### Workspace.PersistentLoaded

Fires when persistent models have been sent to the specified player.


This event fires every time a player has been sent all current persistent
models and part-less atomic models. The `player` parameter indicates which
player has received all applicable instances.

Note that experience loading happens before persistent loading, and firing
of the [DataModel.Loaded](DataModel.md) event does not indicate that all
persistent models are present.


**Parameters**

- player (`Player`): The player who has received all current persistent models and
part-less atomic models.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#workspace) — 58 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
