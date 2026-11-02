---
title: MDN — ConstantSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e6d09e4f8606d49b2ed200b19ff15a31ac4e3fc10d0feca6b03ee5713043fca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — ConstantSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [AudioScheduledSourceNode: ended event](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md) · [AudioScheduledSourceNode: start() method](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) · [AudioScheduledSourceNode: stop() method](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/constantsourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/constantsourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ConstantSourceNode`

## Reference text

The `ConstantSourceNode` interface—part of the Web Audio API—represents an audio source (based upon [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)) whose output is single unchanging value. This makes it useful for cases in which you need a constant value coming in from an audio source. In addition, it can be used like a constructible [AudioParam](Web-API-AudioParam--969f837bc1.md) by automating the value of its [offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) or by connecting another node to it; see [Controlling multiple parameters with ConstantSourceNode](Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md).

A `ConstantSourceNode` has no inputs and exactly one monaural (one-channel) output. The output's value is always the same as the value of the [offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) parameter.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [ConstantSourceNode()](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode/ConstantSourceNode)
  - : Creates and returns a new `ConstantSourceNode` instance, optionally specifying an object which establishes initial values for the object's properties. As an alternative, you can use the [BaseAudioContext.createConstantSource()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createConstantSource) factory method; see [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Instance properties

_Inherits properties from its parent interface, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md), and adds the following properties:_

- [offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) *[read-only]*
  - : An [AudioParam](Web-API-AudioParam--969f837bc1.md) which specifies the value that this source continuously outputs. The default value is 1.0.

### Events

_Inherits events from its parent interface, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)._

> [!NOTE]
> Some browsers' implementations of these events are part of the [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) interface.

- [ended](Web-API-AudioScheduledSourceNode-ended_event--9062f5a326.md)
  - : Fired whenever the `ConstantSourceNode` data has stopped playing.

## Instance methods

_Inherits methods from its parent interface, [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)._

> [!NOTE]
> Some browsers' implementations of these methods are part of the [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) interface.

- [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md)
  - : Schedules a sound to playback at an exact time.
- [stop()](Web-API-AudioScheduledSourceNode-stop--ab0280fcb4.md)
  - : Schedules a sound to stop playback at an exact time.

## Example

In the article [Controlling multiple parameters with ConstantSourceNode](Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md), a `ConstantSourceNode` is created to allow one slider control to change the gain on two [GainNode](Web-API-GainNode--2168985175.md)s. The three nodes are set up like this:

```js
gainNode2 = context.createGain();
gainNode3 = context.createGain();
gainNode2.gain.value = gainNode3.gain.value = 0.5;
volumeSliderControl.value = gainNode2.gain.value;

constantNode = context.createConstantSource();
constantNode.connect(gainNode2.gain);
constantNode.connect(gainNode3.gain);
constantNode.start();

gainNode2.connect(context.destination);
gainNode3.connect(context.destination);
```

This code starts by creating the gain nodes and setting them and the volume control that will adjust their value all to 0.5. Then the `ConstantSourceNode` is created by calling [AudioContext.createConstantSource()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createConstantSource), and the gain parameters of each of the two gain nodes are connected to the `ConstantSourceNode`. After starting the constant source by calling its [start()](Web-API-AudioScheduledSourceNode-start--4ec8f47eea.md) method. Finally, the two gain nodes are connected to the audio destination (typically speakers or headphones).

Now, whenever the value of [constantNode.offset](Web-API-ConstantSourceNode-offset--2604c98a99.md) changes, the gain on both `gainNode2` and `gainNode3` will change to have that same value.

To see this example in action, as well as to read the rest of the code from which these snippets were derived, see [Controlling multiple parameters with ConstantSourceNode.](Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md)
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
