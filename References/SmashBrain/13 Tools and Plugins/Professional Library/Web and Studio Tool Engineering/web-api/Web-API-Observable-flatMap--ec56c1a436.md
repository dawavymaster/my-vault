---
title: 'MDN — Observable: flatMap() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 742437b0941bda9df370268ea521766289fc2d88c68139c8191c35a20caaa9b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 353
upstream_status:
- experimental
---

# MDN — Observable: flatMap() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: from() static method](Web-API-Observable-from_static--bea3625da9.md) · [Observable: switchMap() method](Web-API-Observable-switchMap--ef79b66b68.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/flatmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/flatmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.flatMap`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap)

The **`flatMap()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that maps each value of the source observable to an inner observable and emits the inner observables' values sequentially.

## Syntax

```js-nolint
flatMap(mapper)
```

### Parameters

- `mapper`
  - : A function to execute for each value emitted by the source observable. It must return a value that can be converted to an observable by [Observable.from()](Web-API-Observable-from_static--bea3625da9.md): an [Observable](Web-API-Observable--ff7cdb98e5.md), a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), an iterable object, or an async iterable object. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it calls `mapper` for each source value, converts the return value to an observable, and emits that inner observable's values. It waits for the current inner observable to complete before calling `mapper` for the next source value. The returned observable completes after the source and all inner observables have completed.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

Source values that arrive while an inner observable is active are queued. If that inner observable never completes, later source values remain queued and their mapper calls do not run. To unsubscribe from the current inner observable when a new source value arrives, use [switchMap()](Web-API-Observable-switchMap--ef79b66b68.md) instead.

If `mapper` throws an exception or its return value cannot be converted to an observable, the returned observable errors. Errors from the source or an inner observable are also forwarded. In each case, the returned observable unsubscribes from its source and any active inner observable.

## Examples

### Using flatMap()

This example displays mouse coordinates while dragging from a `<div>` element. Each mouse press starts an inner stream of mouse movements that ends when the mouse button is released. `flatMap()` forwards those movements and waits for the current inner stream to complete before processing another mouse press.

```html hidden live-sample___basic-flatMap
<div>Press here and drag.</div>
<p>Waiting for a drag</p>
```

```css hidden live-sample___basic-flatMap
div {
  height: 120px;
  background-color: lavender;
  user-select: none;
}
```

```js live-sample___basic-flatMap
const target = document.querySelector("div");
const output = document.querySelector("p");

target
  .when("mousedown")
  .flatMap(() => document.when("mousemove").takeUntil(document.when("mouseup")))
  .subscribe((event) => {
    output.textContent = `${event.clientX},${event.clientY}`;
  });
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap)

For a more complete example, see [Canvas drawing](Web-API-Observable_API-Using_observables--65559d82df.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/flatMap)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
