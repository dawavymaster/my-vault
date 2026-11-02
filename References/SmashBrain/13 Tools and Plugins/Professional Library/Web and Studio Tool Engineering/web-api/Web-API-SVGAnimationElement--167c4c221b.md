---
title: MDN — SVGAnimationElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 411bd2b70f88722996cfd9a143a220a114b1debd0d41fdb26e32af86b2e8d6c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
---

# MDN — SVGAnimationElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SVGAnimationElement: getStartTime() method](Web-API-SVGAnimationElement-getStartTime--ef95366b8e.md) · [SVGAnimationElement: repeatEvent event](Web-API-SVGAnimationElement-repeatEvent_event--2242c10cd7.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGAnimationElement`

## Reference text

The **`SVGAnimationElement`** interface is the base interface for all of the animation element interfaces: [SVGAnimateElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateElement), [SVGSetElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSetElement), [SVGAnimateColorElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateColorElement), [SVGAnimateMotionElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateMotionElement) and [SVGAnimateTransformElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateTransformElement).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGAnimationElement.requiredExtensions](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/requiredExtensions) *[read-only]*
  - : An [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md) reflecting the [requiredExtensions](../web-svg/Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md) attribute of the given element.
- [SVGAnimationElement.systemLanguage](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/systemLanguage) *[read-only]*
  - : An [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md) reflecting the [systemLanguage](../web-svg/Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md) attribute of the given element.
- [SVGAnimationElement.targetElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/targetElement) *[read-only]*
  - : An [SVGElement](Web-API-SVGElement--3f498e5b8b.md) representing the element which is being animated. If no target element is being animated (for example, because the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) specifies an unknown element) the value returned is `null`.

## Instance methods

_This interface also inherits methods from its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGAnimationElement.getStartTime()](Web-API-SVGAnimationElement-getStartTime--ef95366b8e.md)
  - : Returns a float representing the begin time, in seconds, for this animation element's current interval, if it exists, regardless of whether the interval has begun yet. If there is no current interval, then a [DOMException](Web-API-DOMException--e2b088cb9e.md) with code `INVALID_STATE_ERR` is thrown.
- [SVGAnimationElement.getCurrentTime()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getCurrentTime)
  - : Returns a float representing the current time in seconds relative to time zero for the given time container.
- [SVGAnimationElement.getSimpleDuration()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getSimpleDuration)
  - : Returns a float representing the number of seconds for the simple duration for this animation. If the simple duration is undefined (e.g., the end time is indefinite), then a [DOMException](Web-API-DOMException--e2b088cb9e.md) with code `NOT_SUPPORTED_ERR` is raised.
- [SVGAnimationElement.beginElement()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/beginElement)
  - : Creates a begin instance time for the current time. The new instance time is added to the begin instance times list. The behavior of this method is equivalent to `beginElementAt(0)`.
- [SVGAnimationElement.beginElementAt()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/beginElementAt)
  - : Creates a begin instance time for the current time plus the specified offset. The new instance time is added to the begin instance times list.
- [SVGAnimationElement.endElement()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endElement)
  - : Creates an end instance time for the current time. The new instance time is added to the end instance times list. The behavior of this method is equivalent to `endElementAt(0)`.
- [SVGAnimationElement.endElementAt()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endElementAt)
  - : Creates an end instance time for the current time plus the specified offset. The new instance time is added to the end instance times list.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `on...` handler property of this interface.

- [`beginEvent`](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/beginEvent_event)
  - : Fired when the element local timeline begins to play.
- [`endEvent`](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endEvent_event)
  - : Fired when at the active end of the animation is reached.
- [`repeatEvent`](Web-API-SVGAnimationElement-repeatEvent_event--2242c10cd7.md)
  - : Fired when the element's local timeline repeats. It will be fired each time the element repeats, after the first iteration.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement)
