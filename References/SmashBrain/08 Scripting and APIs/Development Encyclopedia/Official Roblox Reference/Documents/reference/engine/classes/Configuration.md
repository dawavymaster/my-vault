---
title: Configuration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Configuration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Configuration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Configuration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Configuration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container object designed to hold value objects. Makes values used in
[Tools](Tool.md) or any model using [Scripts](Script.md) more accessible.


The `Configuration` object is a container object. It's designed to hold value
objects to make their values more accessible to [Tools](Tool.md) or any
model that uses [Scripts](Script.md).

## How does the Configuration object work?

The `Configuration` object is just a container and does not automatically
offer any additional functionality to a [Folder](Folder.md).

Configurations should hold value objects ([BrickColorValue](BrickColorValue.md),
[NumberValue](NumberValue.md), [IntValue](IntValue.md), [ObjectValue](ObjectValue.md), etc.). These value
objects should be read by the [Script](Script.md) or [LocalScript](LocalScript.md) associated
with the configuration to determine constants such as damage, speed, or color.

For example, a script might include a damage variable:

```lua
local damage = 10
```

With a `Configuration` object, that code becomes:

```lua
local configuration = tool:FindFirstChildWhichIsA("Configuration", true)
damage = configuration:FindFirstChild("Damage").Value -- a NumberValue
```

The `Configuration` object is intended to be placed inside a [BasePart](BasePart.md)
in a [Model](Model.md) or [Tool](Tool.md). You can then edit its values in the Roblox
Studio Properties window rather than having to update the code.

Typically, you would place the script within the same model or tool as the
configuration, so you would have some confidence that the configuration
existed and had certain values. If you fetch the configuration from an outside
script, you should program more defensively, with `if` statements to check
that the configuration and values exist and fallback values in the event that
the `Find()` methods fail.

## Why should I use the Configuration object?

Configurations can be convenient for tools and models that you want to use
across a range of games or distribute in the Creator Store. The object makes
it clear that all variables for the tool or model can be found in this one
place, and other creators can make changes without having to modify your code.

For variables that you only want to use within a single game and that you want
the flexibility to tune without publishing your experience, see
[Experience configs](../../../production/configs.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
