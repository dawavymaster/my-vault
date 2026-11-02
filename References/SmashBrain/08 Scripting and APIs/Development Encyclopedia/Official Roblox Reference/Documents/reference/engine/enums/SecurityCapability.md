---
title: SecurityCapability — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SecurityCapability.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SecurityCapability.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SecurityCapability

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SecurityCapability.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies a specific permission capability that a sandboxed script container
may grant or restrict.


`SecurityCapability` is a bitmask-based permission system that controls which
engine APIs and Luau language features are accessible to scripts running
inside sandboxed containers. Each value represents one capability bit that can
be granted or restricted.

When an [Instance](../classes/Instance.md) has its [Sandboxed](../classes/Instance.md) property
enabled, the engine intersects the capabilities of all ancestor containers to
determine the effective permission set of any script that executes within that
container. API members, classes, and Luau built-ins are each annotated with
one or more `SecurityCapability` values; a script's thread must hold every
required capability to call them.


## Items

### RunClientScript

Indicates that a script container is permitted to execute scripts on the
client ([LocalScript](https://create.roblox.com/docs/reference/engine/classes/LocalScript.md%29).


**Value:** 0

### RunServerScript

Indicates that a script container is permitted to execute scripts on the
server ([Script](https://create.roblox.com/docs/reference/engine/classes/Script.md%29).


**Value:** 1

### AccessOutsideWrite

Grants a script read-write access to instances that live outside its
sandboxed container.


**Value:** 2

### AssetRequire

Deprecated. Use [SecurityCapability.LoadUnownedAsset](SecurityCapability.md) instead.


**Value:** 3

**Tags:** ["Deprecated"]

**Deprecation Message:** Use `Enum.SecurityCapability.LoadUnownedAsset` instead.


### LoadString

Allows a script to use the `loadstring()` Luau built-in to compile and
execute a string as code.


**Value:** 4

### ScriptGlobals

Allows a script to access the `shared` and `_G` shared global variable
tables.


**Value:** 5

### CreateInstances

Allows a script to create new `Instance` objects using `Instance.new()`.


**Value:** 6

### Basic

Guards access to a broad set of general-purpose engine APIs that do not
belong to a more specific capability category.


**Value:** 7

### Audio

Guards access to audio engine APIs such as [Sound](../classes/Sound.md),
[AudioPlayer](../classes/AudioPlayer.md), and related classes.


**Value:** 8

### DataStore

Guards access to data store APIs such as [DataStoreService](../classes/DataStoreService.md) and its
associated objects.


**Value:** 9

### Network

Guards access to low-level networking APIs such as [HttpService](../classes/HttpService.md).


**Value:** 10

### Physics

Guards access to physics engine APIs such as [Constraint](../classes/Constraint.md) classes
and [BasePart](../classes/BasePart.md) physics properties.


**Value:** 11

### UI

Guards access to UI engine APIs such as [ScreenGui](../classes/ScreenGui.md), [Frame](../classes/Frame.md),
and other [GuiObject](../classes/GuiObject.md) classes.


**Value:** 12

### CSG

Guards access to Constructive Solid Geometry (CSG) APIs such as
[UnionOperation](../classes/UnionOperation.md) and [NegateOperation](../classes/NegateOperation.md).


**Value:** 13

### Chat

Guards access to chat engine APIs such as [TextChatService](../classes/TextChatService.md) and
related chat classes.


**Value:** 14

### Animation

Guards access to animation engine APIs such as [AnimationController](../classes/AnimationController.md)
and related classes.


**Value:** 15

### Avatar

Deprecated. Use [SecurityCapability.AvatarAppearance](SecurityCapability.md) instead.


**Value:** 16

**Tags:** ["Deprecated"]

**Deprecation Message:** Use `Enum.SecurityCapability.AvatarAppearance` instead.


### Input

Guards access to user input APIs such as [UserInputService](../classes/UserInputService.md) and
[ContextActionService](../classes/ContextActionService.md).


**Value:** 17

### Environment

Guards access to environment and world-setting APIs such as
[Lighting](../classes/Lighting.md) and [Atmosphere](../classes/Atmosphere.md).


**Value:** 18

### RemoteEvent

Guards access to remote event and function APIs such as
[RemoteEvent](../classes/RemoteEvent.md) and [RemoteFunction](../classes/RemoteFunction.md).


**Value:** 19

### LegacySound

Guards access to the legacy [Sound](../classes/Sound.md) and
pre-[VoiceChatService.UseAudioApi](../classes/VoiceChatService.md) sound stack APIs.


**Value:** 20

### Players

Guards access to [Players](../classes/Players.md) service APIs that query or manage
connected players.


**Value:** 21

### CapabilityControl

Guards access to the `Instance.Capabilities` and `Instance.Sandboxed`
properties that configure script sandboxing.


**Value:** 22

### Plugin

Mirrors the legacy `Plugin` permission level, granting access to Studio
plugin APIs.


**Value:** 23

### LocalUser

Mirrors the legacy `LocalUser` permission level, granting access to
IDE-only and Studio-level APIs.


**Value:** 24

### WritePlayer

Mirrors the legacy `WritePlayer` permission level, granting the ability to
modify player identity properties such as name and `UserId`.


**Value:** 25

### RobloxScript

Mirrors the legacy `RobloxScript` permission level, granting access to
`CoreScript` APIs.


**Value:** 26

### RobloxEngine

Mirrors the legacy `RobloxEngine` permission level, granting access to
internal engine-level APIs.


**Value:** 27

### Unassigned

The default capability assigned to API members that have not been
explicitly assigned to any other capability category.


**Value:** 28

### InternalTest

Restricts access to non-sensitive APIs that are intentionally kept
internal.


**Value:** 29

### PluginOrOpenCloud

Restricts access to APIs callable only from Studio plugin or Open Cloud
Luau execution sessions.


**Value:** 30

### Assistant

Restricts access to APIs that may only be called from Studio Assistant
execution contexts.


**Value:** 31

### RemoteCommand

Restricts access to APIs that are executable only from Studio's
`RemoteCommandService` in Team Create sessions.


**Value:** 32

### AssetRead

Guards access to APIs that read or query asset metadata from the Roblox
catalog.


**Value:** 33

### AssetManagement

Guards access to asset management APIs such as
[ContentProvider:PreloadAsync()](../classes/ContentProvider.md) and encryption-key registration.


**Value:** 34

### DynamicGeneration

Guards access to procedural and AI-driven content generation APIs such as
[EditableMesh](../classes/EditableMesh.md) and [AvatarCreationService](../classes/AvatarCreationService.md).


**Value:** 35

### PlatformAvatarEditing

Guards access to platform-level avatar editing APIs provided by
[AvatarEditorService](../classes/AvatarEditorService.md).


**Value:** 36

### AssetCreateUpdate

Guards access to APIs that create or update published Roblox assets.


**Value:** 37

### Capture

Guards access to [CaptureService](../classes/CaptureService.md) APIs that take screenshots and
record video.


**Value:** 38

### SensitiveInput

Guards access to sensitive user input APIs such as those that can read raw
keyboard or mouse data beyond normal game input.


**Value:** 39

### Monetization

Guards access to in-experience purchase and monetization APIs such as
[MarketplaceService](../classes/MarketplaceService.md).


**Value:** 40

### LoadOwnedAsset

Allows a script to load assets that are owned by the experience's creator
using [InsertService](../classes/InsertService.md) or `LuaGlobals.require()`.


**Value:** 41

### Social

Guards access to social APIs such as [SocialService](../classes/SocialService.md),
[FriendPages](../classes/FriendPages.md), and [ExperienceInviteOptions](../classes/ExperienceInviteOptions.md).


**Value:** 42

### ServerCommunication

Guards access to server-to-server messaging APIs such as
[MessagingService](../classes/MessagingService.md).


**Value:** 43

### Logging

Guards access to [LogService](../classes/LogService.md) and logging-related APIs.


**Value:** 44

### PromptExternalPurchase

Guards access to APIs that initiate external (non-Roblox) purchase
prompts.


**Value:** 45

### Groups

Guards access to group-related APIs such as [GroupService](../classes/GroupService.md).


**Value:** 46

### Teleport

Guards access to teleportation APIs such as [TeleportService](../classes/TeleportService.md),
[TeleportOptions](../classes/TeleportOptions.md), and [TeleportAsyncResult](../classes/TeleportAsyncResult.md).


**Value:** 47

### Consequences

Guards access to moderation and player-consequence APIs such as
[Players:BanAsync()](../classes/Players.md) and [ModerationService](../classes/ModerationService.md).


**Value:** 48

### Material

Guards access to [MaterialService](../classes/MaterialService.md), [MaterialVariant](../classes/MaterialVariant.md), and
custom material APIs.


**Value:** 49

### AvatarBehavior

Guards access to APIs that control avatar locomotion and behavior at
runtime.


**Value:** 50

### AvatarAppearance

Guards access to APIs that read or modify avatar appearance, such as
[HumanoidDescription](../classes/HumanoidDescription.md).


**Value:** 51

### LoadUnownedAsset

Allows a script to `LuaGlobals.require()` asset IDs or call
[InsertService:LoadAsset()](../classes/InsertService.md) for assets not owned by the creator.


**Value:** 52

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
