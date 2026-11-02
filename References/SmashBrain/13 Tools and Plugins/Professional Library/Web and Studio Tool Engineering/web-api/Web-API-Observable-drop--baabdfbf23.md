---
title: 'MDN — Observable: drop() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fe854b8a747974169ee775d5c0e1b253c97a1c724cd907f941a2dca779c6352
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
upstream_status:
- experimental
---

# MDN — Observable: drop() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: take() method](Web-API-Observable-take--fa32c44ebf.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/drop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/drop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.drop`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop)

The **`drop()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that skips the given number of values at the start of the source observable.

## Syntax

```js-nolint
drop(amount)
```

### Parameters

- `amount`
  - : The number of values to drop from the start of the source observable. It should be an unsigned integer.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it skips the first `amount` values emitted by the source observable, then emits the remaining values. If the source completes before emitting `amount` values, the returned observable completes without emitting any values.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

If `amount` is `0`, all source values are forwarded. Errors from the source are forwarded even while values are being skipped.

## Examples

### Using drop()

This example ignores the first three button clicks, then displays a count of subsequent clicks.

```html hidden live-sample___basic-drop
<button>Click me</button>
<p>Click count: 0</p>
```

```js live-sample___basic-drop
const btn = document.querySelector("button");
const para = document.querySelector("p");

let countValue = 0;

function increment() {
  countValue++;
  para.textContent = `Click count: ${countValue}`;
}

btn.when("click").drop(3).subscribe(increment);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/drop)

## See also

- [Observable.take()](Web-API-Observable-take--fa32c44ebf.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
