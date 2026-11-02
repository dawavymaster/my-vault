---
title: BasePart:BindToCollisionSummaries — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BasePart/methods/BasePart:BindToCollisionSummaries
owner: BasePart
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BasePart.yaml
source_sha256: f5d0f480c5d10d86fd1a197ce1594cc54e5f6308679975e1a28235704c4f4e1e
member_sha256: e7fc8d870fe2381d3ac86bc46d3d9bc5368a77611b7c99ec17669355e08d2041
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BasePart:BindToCollisionSummaries — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basepart) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
BasePart:BindToCollisionSummaries(callback: Function) -> RBXScriptConnection
```

Subscribes to detailed per-frame contact data for the collisions this part
is involved in.

Subscribes `callback` to the contact data that the physics engine
generates for this part while detecting collisions. Once per frame, after
the simulation has stepped, `callback` receives an array of summaries
describing every contact patch this part was involved in during that
frame. Each summary reports where the contact occurred, which direction it
faced, and how fast the two parts were moving relative to each other at
that point.

This method is a separate mechanism from [BasePart.Touched](Touched%20-%20event.md).

Throws an error if `callback` is `nil`, or if the part is not a descendant
of [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md).

#### Summary Fields

Each entry in the array passed to `callback` is a table with the following
keys:

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
    <th>Summary</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>Time</code></td>
    <td><code>number</code></td>
    <td>Simulation time, in seconds, of the physics substep that produced this summary.</td>
  </tr>
  <tr>
    <td><code>Part0</code></td>
    <td><code>Class.BasePart</code></td>
    <td>The subscribed part.</td>
  </tr>
  <tr>
    <td><code>Part1</code></td>
    <td><code>Class.BasePart</code></td>
    <td>The other part in the pair, which may be <code>Class.Terrain</code>.</td>
  </tr>
  <tr>
    <td><code>Point</code></td>
    <td><code>Datatype.Vector3</code></td>
    <td>Contact point in world space, averaged across the points in the patch.</td>
  </tr>
  <tr>
    <td><code>Normal</code></td>
    <td><code>Datatype.Vector3</code></td>
    <td>Unit contact normal for the patch, oriented relative to the subscribed part.</td>
  </tr>
  <tr>
    <td><code>RelativeVelocity</code></td>
    <td><code>Datatype.Vector3</code></td>
    <td>Velocity of <code>Part1</code> relative to <code>Part0</code> at the contact point.</td>
  </tr>
  <tr>
    <td><code>Area</code></td>
    <td><code>number</code></td>
    <td>Estimated area of the contact patch, in square studs. <code>0</code> for a patch of fewer than three points, such as an edge or corner contact.</td>
  </tr>
</tbody>
</table>

`Normal` is oriented relative to the subscribed part rather than to
whichever part the engine happened to list first, so if both parts of a
pair are subscribed, each subscription receives its own summary with
itself as `Part0` and the normal flipped to match.

`RelativeVelocity` is the velocity of `Part1` relative to `Part0`, so the
magnitude of its projection onto `Normal` is the speed at which the two
parts are approaching or separating head-on, and the component tangential
to `Normal` describes sliding and glancing contact.

#### Reporting Behavior

- Contact recording is enabled only while at least one subscription exists
  anywhere in the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md), and the cost of it scales with the
  number of subscribed parts rather than with the total number of
  collisions in the scene.
- Contacts between multiple sleeping parts do not produce summaries.
- Contacts from Parts with [BasePart.CanCollide](CanCollide%20-%20property.md) set to `false` do
  not produce summaries.
- Physics may run several substeps per frame, so a pair that stays in
  contact across several of them produces up to one summary per patch per
  substep, all delivered in the same invocation of `callback`. Use `Time`
  to order them.
- Non-convex collision geometry produces one summary per pair of touching
  convex hulls, and contact with [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) is split further by
  contact normal, so either can yield several summaries for the same pair
  within one substep.
- Nothing is replicated. Each client generates summaries for the
  collisions it owns. See
  [network ownership](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/physics/network-ownership.md).
- Destroying the part disconnects its subscriptions.

### Parameters

**callback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Invoked with an array of summary tables, at most once per frame, if
the part was involved in a collision.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) that ends the subscription when
disconnected.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePart.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BasePart#BindToCollisionSummaries) · [Exact member record](../../../Records/Members/bab9650608c7acd59b65.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
