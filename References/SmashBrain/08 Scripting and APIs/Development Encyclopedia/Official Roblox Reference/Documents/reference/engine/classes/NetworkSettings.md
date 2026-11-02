---
title: NetworkSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NetworkSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Settings related to networked engine behaviors.


`NetworkSettings` is a class that allows you to debug several features with
Roblox's server/client networking. It can be found in Roblox Studio's settings
under the **Network** tab.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### NetworkSettings.EmulatedTotalMemoryInMB

The total device memory, in MiB, that the client emulates when testing
under a simulated device.


Sets the total amount of memory, in MiB, that the client pretends the
device has when testing under a simulated device. Studio's device emulator
writes this property when you select a device to emulate. Values are
clamped to a minimum of `0`, and the property defaults to the machine's
actual total physical memory.


**Type:** int

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Network"]

### NetworkSettings.FreeMemoryMBytes

Describes how much free memory is available, in MiBs.


`FreeMemoryMBytes` is a read-only property that describes how much free
memory is available, in MiBs.


**Type:** float

**Tags:** ["Hidden", "ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Network"]

### NetworkSettings.HttpProxyEnabled

Whether the client routes HTTP traffic through the proxy configured by
[NetworkSettings.HttpProxyURL](NetworkSettings.md).


When `true`, the client routes its HTTP traffic through the proxy server
specified by [HttpProxyURL](NetworkSettings.md). This
property defaults to `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Proxy Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.HttpProxyURL

The address of the proxy server used when
[NetworkSettings.HttpProxyEnabled](NetworkSettings.md) is `true`.


Specifies the address of the proxy server through which the client routes
its HTTP traffic when
[HttpProxyEnabled](NetworkSettings.md) is `true`. This
property defaults to an empty string.


**Type:** string

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Proxy Settings

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.InboundNetworkJitterMs

Adds jitter to playtest connections in the server-to-client direction.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property adds variability (jitter) in milliseconds to the latency added to
packets sent from server to client. This variable latency is in addition
to any latency introduced by
[InboundNetworkMinDelayMs](NetworkSettings.md).
Per-packet delay sampled from delay and jitter is rounded to 1
millisecond. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.InboundNetworkLossPercent

Sets the probability that packets on playtest connections from server to
client are dropped.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property sets a percent probability that packets sent from server to
client are dropped. To maintain a stable test environment, the value is
capped at 0.5%. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.InboundNetworkMinDelayMs

Adds latency to playtest connections in the server-to-client direction.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property adds a minimum latency in milliseconds for packets sent from
server to client. Per-packet delay sampled from delay and jitter is
rounded to 1 millisecond. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.IncomingReplicationLag

Simulates additional network latency in the network receiving path.


This property instructs the engine to simulate additional replication lag
by delaying all incoming messages. Units are seconds.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.OutboundNetworkJitterMs

Adds jitter to playtest connections in the client-to-server direction.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property adds variability (jitter) in milliseconds to the latency added to
packets sent from client to server. This variable latency is in addition
to any latency introduced by
[OutboundNetworkMinDelayMs](NetworkSettings.md).
Per-packet delay sampled from delay and jitter is rounded to 1
millisecond. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.OutboundNetworkLossPercent

Sets the probability that packets on playtest connections from client to
server are dropped.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property sets a percent probability that packets sent from client to
server are dropped. To maintain a stable test environment, the value is
capped at 0.5%. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.OutboundNetworkMinDelayMs

Adds latency to playtest connections in the client-to-server direction.


On [playtest](../../../studio/testing-modes.md#playtesting) connections, this
property adds a minimum latency in milliseconds for packets sent from
client to server. Per-packet delay sampled from delay and jitter is
rounded to 1 millisecond. See
[network simulation](../../../studio/testing-modes.md#network-simulation) for
additional details.


**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.PrintJoinSizeBreakdown

Prints diagnostic information about data sent on connect.


Prints diagnostic information to the **Output** window after connecting.
The data will indicate the largest individual [Instances](Instance.md)
sent, as well as aggregate data about data sent by [Instance](Instance.md) type.
The data sent for initial loading is compressed so the contributions are
approximate.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.PrintPhysicsErrors

Whether debug messages will be printed to the output pertaining to physics
replication errors.


When set to `true`, debug messages will be printed to the **Output**
window pertaining to physics replication errors. The following are debug
outputs that are made available:

- `Physics-in old packet` prints for a part that has been updated ahead of
  the packet's submission time. This happens if the packet is received
  late, and a newer packet has already been processed.

- `Physics-in of unidentified {GUID}` prints for an unfound part that is
  trying to be updated because the provided [Instance](Instance.md) identifier
  was invalid, where `{GUID}` is the unknown [Instance:GetDebugId()](Instance.md)
  identifier that is supposed to be targeting the part. This typically
  happens if a part is removed before the physics update packet is
  received.

- `Physics-in of part not in workspace {GUID}` prints for a request to
  update the physics of a part that is not a descendant of the
  [Workspace](Workspace.md), where `{GUID}` is the [Instance:GetDebugId()](Instance.md)
  identifier of the target part. This happens if the part was just moved
  out of the [Workspace](Workspace.md), and was previously being simulated.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.PrintStreamInstanceQuota

Whether debug information is printed to the output regarding the
replication of instances when [Workspace.StreamingEnabled](Workspace.md) is set to
`true`.


When set to `true`, debug information is printed to the **Output** window
regarding the replication of instances when
[Workspace.StreamingEnabled](Workspace.md) is set to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Diagnostics

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.RandomizeJoinInstanceOrder

Special facility to help catch bugs related to how your experience loads.


Emulates the behavior of a server that has been online a long time by
randomizing the order that instances initially arrive on clients. It is
recommended to keep this setting enabled to help discover potential bugs
while testing in Studio.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Advanced

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.RenderStreamedRegions

Whether regions of space that are being streamed to the client will be
outlined in red.


When set to `true`, regions of space that are being streamed to the client
will be outlined in red. This will only be shown if
[Workspace.StreamingEnabled](Workspace.md) is set to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network"]

### NetworkSettings.ShowActiveAnimationAsset

Whether a label will be shown above each player character's head, showing
the current animation being played.


When set to `true`, a label will be shown above each player character's
head, showing the current animation (if any) being played by the
character's [Humanoid](Humanoid.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Network", "Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#networksettings) — 17 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
