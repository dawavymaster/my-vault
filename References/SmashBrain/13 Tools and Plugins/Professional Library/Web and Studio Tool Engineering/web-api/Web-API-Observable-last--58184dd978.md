---
title: 'MDN — Observable: last() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/last
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96841f5dc23c16c2f3cb2b5260fb35f5e4fa2200df251512398e3b4957b15542
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
upstream_status:
- experimental
---

# MDN — Observable: last() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: first() method](Web-API-Observable-first--d376488b8c.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/last) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/last/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/last/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.last`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/last)

The **`last()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a promise that fulfills with the last value emitted by the source observable.

## Syntax

```js-nolint
last()
last(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to cancel the operation. Aborting the signal unsubscribes from the source and rejects the promise with the signal's [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason). If the signal is already aborted, the promise rejects without subscribing to the source.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the last value emitted by the source observable when the source completes. If the source completes without emitting any values, the promise rejects with a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md).

If the source errors, the promise rejects with that error. If the operation is aborted, the promise rejects with the abort reason.

## Description

Like other promise-returning operators, this method subscribes to the source immediately when called. It does not require a separate call to [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

`last()` keeps the most recent value and waits for the source to complete. If the source never completes, the promise remains pending unless the operation errors or is aborted.

If the selected value is a promise, the returned promise adopts its eventual state rather than fulfilling with the promise object itself.

## Examples

### Using last()

This example waits for three button clicks, then displays the coordinates of the last click. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-last
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-last
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .take(3)
    .last()
    .then((result) => {
      restart.disabled = false;
      output.textContent = `${result.clientX},${result.clientY}`;
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/last)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/last)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/last)

## See also

- [Observable.first()](Web-API-Observable-first--d376488b8c.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
