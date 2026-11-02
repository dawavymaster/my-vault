---
title: 'MDN — IntersectionObserverEntry: intersectionRatio property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRatio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 704d4002fb4069e0cfefdce4b10b604bd54352219fb1ef405e36cedb0c45c804
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — IntersectionObserverEntry: intersectionRatio property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) · [Timing element visibility with the Intersection Observer API](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRatio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/intersectionratio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserverentry/intersectionratio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserverEntry.intersectionRatio`

## Reference text

The **`intersectionRatio`** read-only property of the [IntersectionObserverEntry](Web-API-IntersectionObserverEntry--66b72c7b58.md) interface tells you how much of the target element is currently visible within the root's intersection ratio, as a value between 0.0 and 1.0.

## Value

A number between 0.0 and 1.0 which indicates how much of the target element is actually visible within the root's intersection rectangle.
More precisely, this value is the ratio of the area of the intersection rectangle ([intersectionRect](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRect)) to the area of the target's bounds rectangle ([boundingClientRect](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/boundingClientRect)).

If the area of the target's bounds rectangle is zero, the returned value is 1 if [isIntersecting](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/isIntersecting) is `true` or 0 if not.

## Examples

In this simple example, an intersection callback sets each target element's [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) to the intersection ratio of that element with the root.

```js
function intersectionCallback(entries) {
  entries.forEach((entry) => {
    entry.target.style.opacity = entry.intersectionRatio;
  });
}
```

To see a more concrete example, take a look at [Handling intersection changes](Web-API-Intersection_Observer_API-Timing_element_visibility--4fd5055876.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRatio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserverEntry/intersectionRatio)
