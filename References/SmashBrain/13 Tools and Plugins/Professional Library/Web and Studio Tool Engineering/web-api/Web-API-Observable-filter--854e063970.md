---
title: 'MDN — Observable: filter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02d5ca191566530e8ece321fe1e4343a21c24b652fecc725ba70dd964a56e278
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
upstream_status:
- experimental
---

# MDN — Observable: filter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: every() method](Web-API-Observable-every--9ad5a59bfc.md) · [Observable: forEach() method](Web-API-Observable-forEach--a9f65e4238.md) · [Observable: map() method](Web-API-Observable-map--d26e86c32e.md) · [Observable: reduce() method](Web-API-Observable-reduce--b7cb8f9d06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/filter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/filter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.filter`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter)

The **`filter()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that emits only those values of the source observable for which the provided callback function returns a truthy value.

## Syntax

```js-nolint
filter(predicate)
```

### Parameters

- `predicate`
  - : A function to execute for each value emitted by the source observable. It should return a [truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy) value to have the value emitted by the returned observable, and a [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) value otherwise. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it calls `predicate` for each value emitted by the source observable and emits the value only if `predicate` returns a truthy value. When the source completes, the returned observable also completes.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

If `predicate` throws an exception, the returned observable errors and unsubscribes from the source. Errors from the source are also forwarded.

The `index` counts all source values, including those that are filtered out. The return value of `predicate` is converted to a boolean without awaiting it, so an async function returns a truthy promise object regardless of its eventual result.

## Examples

### Using filter()

This example displays the mouse coordinates only when the pointer moves over either of two `<div>` elements. The filter excludes events whose target is another element.

```html hidden live-sample___basic-filter
<div></div>
<div></div>
<p></p>
```

```css hidden live-sample___basic-filter
div {
  height: 120px;
  background-color: purple;
  margin-bottom: 40px;
}
```

```js live-sample___basic-filter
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/filter)

## See also

- [Observable.forEach()](Web-API-Observable-forEach--a9f65e4238.md)
- [Observable.every()](Web-API-Observable-every--9ad5a59bfc.md)
- [Observable.map()](Web-API-Observable-map--d26e86c32e.md)
- [Observable.some()](Web-API-Observable-some--c910b954ff.md)
- [Observable.reduce()](Web-API-Observable-reduce--b7cb8f9d06.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
