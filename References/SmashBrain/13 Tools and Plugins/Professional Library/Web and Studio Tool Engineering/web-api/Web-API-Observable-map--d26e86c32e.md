---
title: 'MDN — Observable: map() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/map
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e4fb799ef9cf5b3059633a2e142d668900b346d95de5e185c016deb5878c54f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
upstream_status:
- experimental
---

# MDN — Observable: map() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: flatMap() method](Web-API-Observable-flatMap--ec56c1a436.md) · [Observable: switchMap() method](Web-API-Observable-switchMap--ef79b66b68.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/map) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/map/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/map/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.map`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/map)

The **`map()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that emits the values of the source observable, each transformed by a mapping function.

## Syntax

```js-nolint
map(mapper)
```

### Parameters

- `mapper`
  - : A function to execute for each value emitted by the source observable. Its return value is emitted by the returned observable. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it calls `mapper` for each value emitted by the source observable and emits the return value. When the source completes, the returned observable also completes.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

If `mapper` throws an exception, the returned observable errors and unsubscribes from the source. Errors from the source are also forwarded.

The return value of `mapper` is emitted as-is. In particular, a returned promise is emitted as a promise object; it is not awaited. To emit values from a returned promise or another observable, use [flatMap()](Web-API-Observable-flatMap--ec56c1a436.md) or [switchMap()](Web-API-Observable-switchMap--ef79b66b68.md).

## Examples

### Using map()

This example displays the mouse coordinates when the pointer moves over either of two `<div>` elements. The mapping function extracts the coordinates from each mouse event into an object with `x` and `y` properties.

```html hidden live-sample___basic-map
<div></div>
<div></div>
<p></p>
```

```css hidden live-sample___basic-map
div {
  height: 120px;
  background-color: purple;
  margin-bottom: 40px;
}
```

```js live-sample___basic-map
const outputElem = document.querySelector("p");

document.body
  .when("mousemove")
  .filter((e) => e.target.matches("div"))
  .map((e) => ({ x: e.clientX, y: e.clientY }))
  .subscribe({ next: reportCoords });

function reportCoords(e) {
  outputElem.textContent = `${e.x},${e.y}`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/map)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/map)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/map)

## See also

- [Observable.flatMap()](Web-API-Observable-flatMap--ec56c1a436.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
