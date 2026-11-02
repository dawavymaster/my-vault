---
title: 'MDN — IntersectionObserver: thresholds property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/thresholds
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c650472e8467ea244e6ed14dc397d1503e5301adc8c288d81b7652f2226a437b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — IntersectionObserver: thresholds property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: IntersectionObserver() constructor](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) · [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/thresholds) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/thresholds/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/thresholds/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserver.thresholds`

## Reference text

The **`thresholds`** read-only property of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface returns the list of intersection thresholds that was specified when the observer was instantiated with [IntersectionObserver()](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md).

If only one threshold ratio was provided when instantiating the object, this will be an array containing that single value.

See the [Intersection Observer](Web-API-Intersection_Observer_API--1f86403826.md) page to learn how thresholds work.

## Value

An array of intersection thresholds, originally specified using the `threshold` property when instantiating the observer.
If only one observer was specified, without being in an array, this value is a one-entry array containing that threshold.
Regardless of the order your original `threshold` array was in, this one is always sorted in numerically increasing order.

If no `threshold` option was included when `IntersectionObserver()` was used to instantiate the observer, the value of `thresholds` is `[0]`.

> [!NOTE]
> Although the `options` object you can specify in the [IntersectionObserver()](Web-API-IntersectionObserver-IntersectionObserver--c4dd23bb95.md) constructor has a field named `threshold`, this property is called `thresholds`.
> If you accidentally use `thresholds` as the name of the field in your `options`, the `thresholds` array will wind up being `[0.0]`, which is likely not what you expect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/thresholds)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/thresholds)
