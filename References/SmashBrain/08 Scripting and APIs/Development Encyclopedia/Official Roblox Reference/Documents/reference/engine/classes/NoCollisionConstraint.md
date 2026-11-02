---
title: NoCollisionConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NoCollisionConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NoCollisionConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NoCollisionConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NoCollisionConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An instance used to prevent collisions between two specific parts.


The **NoCollisionConstraint** prevents collisions between two specific parts,
but those parts may still register collisions with the rest of the world.
Compared to
[collision groups](../../../workspace/collisions.md#collision-filtering), it
provides a direct way to disable specific collisions, such as the wheel of a
car scraping against the car's body.

The most common way to create this constraint is by selecting
**No&nbsp;Collision** through Studio's **Create** menu in the toolbar's
**Model** tab.

Unlike most constraints, [NoCollisionConstraint](NoCollisionConstraint.md) does not utilize any
[Attachments](Attachment.md). Note that the tool acts differently based on
how many parts are selected when the tool is activated:

<table>
<thead>
  <tr>
    <td>Option</td>
    <td>Tool Behavior</td>
  </tr>
</thead>
<tbody>
  <tr>
    <td>No parts selected</td>
    <td>The next two parts that are clicked will be linked together. If the same part is clicked twice, no link will be created.</td>
  </tr>
  <tr>
    <td>One part selected</td>
    <td>The next part that is clicked will be linked to the selected part.</td>
  </tr>
  <tr>
    <td>Two parts selected</td>
    <td>Both selected parts will be linked together.</td>
  </tr>
</tbody>
</table>


**Inherits:** [Instance](Instance.md)

**Memory Category:** BaseParts

## Properties

### NoCollisionConstraint.Enabled

Determines whether the two linked [BaseParts](BasePart.md) will collide
with each other.


This property determines whether the two linked parts,
[Part0](NoCollisionConstraint.md) and
[Part1](NoCollisionConstraint.md), will collide with each other.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### NoCollisionConstraint.Part0

The second [BasePart](BasePart.md) that the constraint connects.


The second [BasePart](BasePart.md) that the constraint connects.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Parts

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### NoCollisionConstraint.Part1

The first [BasePart](BasePart.md) that the constraint connects.


The first [BasePart](BasePart.md) that the constraint connects.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Parts

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#nocollisionconstraint) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
