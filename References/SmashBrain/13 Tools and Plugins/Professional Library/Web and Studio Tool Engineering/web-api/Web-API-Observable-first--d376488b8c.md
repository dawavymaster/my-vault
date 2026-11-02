---
title: 'MDN — Observable: first() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/first
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2b34b0c008669cced1c8d7b4076ae1b09449d497e15c23c4042a9f6aa8efc11
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
upstream_status:
- experimental
---

# MDN — Observable: first() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: find() method](Web-API-Observable-find--ff8f79d5a8.md) · [Observable: last() method](Web-API-Observable-last--58184dd978.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/first) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/first/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/first/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.first`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/first)

The **`first()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a promise that fulfills with the first value emitted by the source observable.

## Syntax

```js-nolint
first()
first(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to cancel the operation. Aborting the signal unsubscribes from the source and rejects the promise with the signal's [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason). If the signal is already aborted, the promise rejects without subscribing to the source.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the first value emitted by the source observable. If the source completes without emitting any values, the promise rejects with a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md).

If the source errors, the promise rejects with that error. If the operation is aborted, the promise rejects with the abort reason.

## Description

Like other promise-returning operators, this method subscribes to the source immediately when called. It does not require a separate call to [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

As soon as the source emits a value, `first()` unsubscribes from it without waiting for it to complete. If the source never emits a value or completes, the promise remains pending unless the operation errors or is aborted.

If the selected value is a promise, the returned promise adopts its eventual state rather than fulfilling with the promise object itself.

## Examples

### Using first()

This example displays the coordinates of the first button click, then stops listening. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-first
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-first
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .first()
    .then((result) => {
      restart.disabled = false;
      output.textContent = `${result.clientX},${result.clientY}`;
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/first)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/first)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/first)

## See also

- [Observable.last()](Web-API-Observable-last--58184dd978.md)
- [Observable.find()](Web-API-Observable-find--ff8f79d5a8.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
