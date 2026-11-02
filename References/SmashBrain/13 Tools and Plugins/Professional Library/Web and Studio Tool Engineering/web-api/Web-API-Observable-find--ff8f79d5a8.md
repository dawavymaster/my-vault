---
title: 'MDN — Observable: find() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/find
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 847befcd071fd44f27d663bebb437acea0f9b6d69c23bcbf1b1c633ed3f906da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
upstream_status:
- experimental
---

# MDN — Observable: find() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: every() method](Web-API-Observable-every--9ad5a59bfc.md) · [Observable: some() method](Web-API-Observable-some--c910b954ff.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/find) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/find/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/find/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.find`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/find)

The **`find()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a promise that fulfills with the first value emitted by the source observable that satisfies the provided testing function, or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if the source completes without a match.

## Syntax

```js-nolint
find(predicate)
find(predicate, options)
```

### Parameters

- `predicate`
  - : A function to execute for each value emitted by the source observable. It should return a [truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy) value to indicate the value passes the test, and a [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) value otherwise. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to cancel the operation. Aborting the signal unsubscribes from the source and rejects the promise with the signal's [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason). If the signal is already aborted, the promise rejects without subscribing to the source.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the first value for which `predicate` returns a truthy value. If the source completes without a matching value, the promise fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

If the source errors or `predicate` throws an exception, the promise rejects with that error. If the operation is aborted, the promise rejects with the abort reason.

## Description

Like other promise-returning operators, this method subscribes to the source immediately when called. It does not require a separate call to [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

When `predicate` returns a truthy value, `find()` unsubscribes from the source without waiting for it to complete. If the source never completes and no value passes the test, the promise remains pending unless the operation errors or is aborted.

The return value of `predicate` is converted to a boolean without awaiting it. An async function returns a truthy promise object regardless of its eventual result, so it cannot be used as an asynchronous test.

If `predicate` throws an exception, the operation unsubscribes from the source.

If the selected value is a promise, the returned promise adopts its eventual state rather than fulfilling with the promise object itself.

## Examples

### Using find()

This example finds the first Shift-click among up to three button clicks and displays its coordinates. If no click matches, it displays a message instead. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-find
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-find
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .take(3)
    .find((event) => event.shiftKey)
    .then((result) => {
      restart.disabled = false;
      output.textContent = result
        ? `${result.clientX},${result.clientY}`
        : "No Shift-click found.";
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/find)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/find)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/find)

## See also

- [Observable.every()](Web-API-Observable-every--9ad5a59bfc.md)
- [Observable.some()](Web-API-Observable-some--c910b954ff.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
