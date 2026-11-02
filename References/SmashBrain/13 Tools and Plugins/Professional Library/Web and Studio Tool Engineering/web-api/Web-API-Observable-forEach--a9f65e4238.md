---
title: 'MDN — Observable: forEach() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7bb0598ef08f64c8a57675a26b400f849dcb7643ade50c6a256a462eae3bcc13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
upstream_status:
- experimental
---

# MDN — Observable: forEach() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: every() method](Web-API-Observable-every--9ad5a59bfc.md) · [Observable: filter() method](Web-API-Observable-filter--854e063970.md) · [Observable: find() method](Web-API-Observable-find--ff8f79d5a8.md) · [Observable: flatMap() method](Web-API-Observable-flatMap--ec56c1a436.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/foreach/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/foreach/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.forEach`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach)

The **`forEach()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a promise that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when the source observable completes, after executing a callback for each emitted value.

## Syntax

```js-nolint
forEach(callback)
forEach(callback, options)
```

### Parameters

- `callback`
  - : A function to execute for each value emitted by the source observable. Its return value is ignored. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to cancel the operation. Aborting the signal unsubscribes from the source and rejects the promise with the signal's [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason). If the signal is already aborted, the promise rejects without subscribing to the source.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when the source observable completes.

If the source errors or `callback` throws an exception, the promise rejects with that error. If the operation is aborted, the promise rejects with the abort reason.

## Description

Like other promise-returning operators, this method subscribes to the source immediately when called. It does not require a separate call to [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

`forEach()` calls `callback` once for each source value. If the source never completes, the promise remains pending unless the operation errors or is aborted.

The return value of `callback` is ignored. Returned promises are not awaited, and their rejections are not handled by `forEach()`. To wait for asynchronous work for each value, use [flatMap()](Web-API-Observable-flatMap--ec56c1a436.md) to return a promise from the mapper.

If `callback` throws an exception, the operation unsubscribes from the source.

## Examples

### Using forEach()

This example displays the coordinates of each of the first three button clicks, then adds a completion message. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-forEach
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-forEach
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .take(3)
    .forEach((event, index) => {
      output.textContent = `Click ${index + 1}: ${event.clientX},${event.clientY}`;
    })
    .then(() => {
      restart.disabled = false;
      output.textContent += " — Count complete.";
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/forEach)

## See also

- [Observable.find()](Web-API-Observable-find--ff8f79d5a8.md)
- [Observable.map()](Web-API-Observable-map--d26e86c32e.md)
- [Observable.filter()](Web-API-Observable-filter--854e063970.md)
- [Observable.every()](Web-API-Observable-every--9ad5a59bfc.md)
- [Observable.some()](Web-API-Observable-some--c910b954ff.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
