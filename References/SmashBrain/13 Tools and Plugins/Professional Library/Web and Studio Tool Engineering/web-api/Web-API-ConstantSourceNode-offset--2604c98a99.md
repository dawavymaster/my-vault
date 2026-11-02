---
title: 'MDN — ConstantSourceNode: offset property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode/offset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f87c795dff176c8a2b274cff68dd22f169b565079f4ef0559dbac5cadd00b94e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 325
---

# MDN — ConstantSourceNode: offset property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [AudioParam: value property](Web-API-AudioParam-value--b7e665ae42.md) · [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [GainNode](Web-API-GainNode--2168985175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode/offset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/constantsourcenode/offset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/constantsourcenode/offset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ConstantSourceNode.offset`

## Reference text

The read-only `offset` property of the [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)
interface returns an [AudioParam](Web-API-AudioParam--969f837bc1.md) object indicating the numeric [a-rate](Web-API-AudioParam--969f837bc1.md) value which is always returned
by the source when asked for the next sample.

> [!NOTE]
> While the `AudioParam` named `offset` is read-only, the
> `value` property within is not. So you can change the value of
> `offset` by setting the value of
> `ConstantSourceNode.offset.value`:
>
> ```js
> myConstantSourceNode.offset.value = newValue;
> ```

## Value

An [AudioParam](Web-API-AudioParam--969f837bc1.md) object indicating the [a-rate](Web-API-AudioParam--969f837bc1.md) value returned for every
sample by this node. The default value is 1.0.

To access the `offset` parameter's current value, access the parameter's
`value` property, as shown in the syntax box above.

## Examples

This example shows how to set up a `ConstantSourceNode` so its
`offset` is used as the input to a pair of [GainNode](Web-API-GainNode--2168985175.md)s; this
snippet is derived from the complete example you can find in [Controlling multiple parameters with ConstantSourceNode](Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md).

```js
gainNode2 = context.createGain();
gainNode3 = context.createGain();
gainNode2.gain.value = gainNode3.gain.value = 0.5;

volumeSliderControl.value = gainNode2.gain.value;

constantSource = context.createConstantSource();
constantSource.connect(gainNode2.gain);
constantSource.connect(gainNode3.gain);
```

First, the gain nodes are created and configured, and a slider control's value is set
to match the gain on the two nodes. Then we create a new
[ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md) and make it the source for the two gain nodes'
[GainNode.gain](https://developer.mozilla.org/en-US/docs/Web/API/GainNode/gain) values. Each of those values is also an
[AudioParam](Web-API-AudioParam--969f837bc1.md).

Let's say we have an event handler (for [click](Web-API-Element-click_event--d744aafd10.md) events, in this case) which
needs to respond by altering the value of the two gain nodes. With the linkage above in
place, that can be done using this simple event handler:

```js
function handleClickEvent(event) {
  constantSource.offset.value = volumeSliderControl.value;
}
```

All this function has to do is fetch the current value of the slider control we're
using to control the paired nodes' gains, then store that value into the
`ConstantSourceNode`'s `offset` parameter. That's done by changing
the contents of its [AudioParam.value](Web-API-AudioParam-value--b7e665ae42.md) property. The two gain nodes quickly
adopt the new volume level.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode/offset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ConstantSourceNode/offset)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [ConstantSourceNode](Web-API-ConstantSourceNode--d8197e4152.md)
- [AudioNode](Web-API-AudioNode--a6e726fdda.md)
- [AudioParam](Web-API-AudioParam--969f837bc1.md)
