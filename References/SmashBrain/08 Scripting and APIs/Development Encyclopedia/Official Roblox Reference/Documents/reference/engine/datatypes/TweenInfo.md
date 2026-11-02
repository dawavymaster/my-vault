---
title: TweenInfo — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/TweenInfo.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/TweenInfo.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TweenInfo

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/TweenInfo.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores parameters for [Tweens](../classes/Tween.md).


The [TweenInfo](TweenInfo.md) data type stores parameters for
[TweenService:Create()](../classes/TweenService.md) to specify the behavior of the tween. The
properties of a [TweenInfo](TweenInfo.md) cannot be written to after its creation.


## Constructors

### TweenInfo.new

Creates a new [TweenInfo](TweenInfo.md) from the provided parameters.


Creates a new [TweenInfo](TweenInfo.md) from the provided parameters.


**Parameters**

- time (`number`): Duration for the tween, in seconds.


- easingStyle (`EasingStyle`): Easing style for the tween.


- easingDirection (`EasingDirection`): The direction in which the tween executes.


- repeatCount (`number`): Number of times the tween should repeat. `-1` repeats indefinitely.


- reverses (`bool`): Whether the tween should reverse to the starting values once it
reaches its targets.


- delayTime (`number`): Time of delay until the tween begins, in seconds.


## Properties

### TweenInfo.EasingDirection

The direction in which the tween executes.


The direction in which the tween executes.


**Type:** EasingDirection

### TweenInfo.Time

Duration of the tween, in seconds.


Duration of the tween, in seconds.


**Type:** number

### TweenInfo.DelayTime

Time of delay until the tween begins, in seconds.


Time of delay until the tween begins, in seconds.


**Type:** number

### TweenInfo.RepeatCount

Number of times the tween repeats.


Number of times the tween repeats. `-1` indicates indefinite repetition.


**Type:** number

### TweenInfo.EasingStyle

The style in which the tween executes.


The style in which the tween executes.


**Type:** EasingStyle

### TweenInfo.Reverses

Whether or not the tween interpolates in reverse tween once the initial
tween completes.


Whether or not the tween interpolates in reverse tween once the initial
tween completes.


**Type:** bool

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)
