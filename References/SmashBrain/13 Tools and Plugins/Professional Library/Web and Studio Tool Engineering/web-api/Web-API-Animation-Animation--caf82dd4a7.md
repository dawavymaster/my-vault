---
title: 'MDN — Animation: Animation() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/Animation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7df54e613a67c81a4de34d67913ef5fdea5cd35dee528f67ba210b4c8e8e8040
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — Animation: Animation() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [Using the Web Animations API](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/Animation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/animation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/animation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Animation.Animation`

## Reference text

The **`Animation()`** constructor of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) returns a new `Animation` object instance.

## Syntax

```js-nolint
new Animation()
new Animation(effect)
new Animation(effect, timeline)
```

### Parameters

- `effect` *[optional]*
  - : The target effect, as an object based on the [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect) interface, to assign to the animation. Although in the future other effects such as `SequenceEffect`s or `GroupEffect`s might be possible, the only kind of effect currently available is [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md). This can be `null` (which is the default) to indicate that there should be no effect applied.
- `timeline` *[optional]*
  - : Specifies the `timeline` with which to associate the animation, as an object of a type based on the [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline) interface. The default value is [Document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Document/timeline), but this can be set to `null` as well.

## Examples

In the [Follow the White Rabbit example](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md), we can use the `Animation()` constructor to create an `Animation` for the `rabbitDownKeyframes` using the document's `timeline`:

```js
const whiteRabbit = document.getElementById("rabbit");

const rabbitDownKeyframes = new KeyframeEffect(
  whiteRabbit,
  [{ transform: "translateY(0%)" }, { transform: "translateY(100%)" }],
  { duration: 3000, fill: "forwards" },
);

const rabbitDownAnimation = new Animation(rabbitDownKeyframes);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/Animation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/Animation)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md)
