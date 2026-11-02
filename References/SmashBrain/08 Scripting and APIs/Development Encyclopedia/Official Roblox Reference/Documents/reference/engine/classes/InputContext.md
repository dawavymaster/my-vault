---
title: InputContext — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InputContext.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputContext.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputContext

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputContext.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Collection of actions which holds related actions and defines how they
interact with other contexts/actions.


An `InputContext` is a collection of actions which holds related
[InputActions](InputAction.md) and defines how they interact with other
contexts and actions. Nested `InputContext` instances will have no effect and
ordering/priority is managed through [Enabled](InputContext.md),
[Priority](InputContext.md), and [Sink](InputContext.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### InputContext.Enabled

Determines if this `InputContext` is enabled or not.


Determines if this `InputContext` is enabled or not. When `false`, all of
the descendant actions of the context do not receive any signals except
when `Enabled` is toggled from `true` to `false`, in which case a final
"end" signal is triggered if a key is pressed or a two-directional input
is not zero.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### InputContext.Priority

The priority level at which the context should be run.


The priority level at which the context should be run (higher priority
`InputContext` instances run before lower ones).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### InputContext.Sink

Determines whether input bindings of lower priority will be processed.


When `Sink` is set to `true`, inputs will not be processed for connected
[InputAction](InputAction.md) bindings within contexts of lower
[Priority](InputContext.md). Contexts with the same priority
will receive the input.

For example, if multiple contexts contain an [InputAction](InputAction.md) with a
binding to [KeyCode.E](../enums/KeyCode.md) and a higher priority context has `Sink` set
to `true`, the lower priority contexts will not receive the input signal
for [KeyCode.E](../enums/KeyCode.md) and will fire no events for it.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#inputcontext) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
