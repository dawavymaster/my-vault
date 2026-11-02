---
title: 'MDN — Observable: reduce() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11ff2734f3aacac533a591c2b803922a09690acaa13551f53d00e30f51507162
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 454
upstream_status:
- experimental
---

# MDN — Observable: reduce() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: flatMap() method](Web-API-Observable-flatMap--ec56c1a436.md) · [Observable: map() method](Web-API-Observable-map--d26e86c32e.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/reduce/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/reduce/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.reduce`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce)

The **`reduce()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a promise that fulfills with a single value obtained by combining the source observable's values using a reducer function.

## Syntax

```js-nolint
reduce(reducer)
reduce(reducer, initialValue)
reduce(reducer, initialValue, options)
```

### Parameters

- `reducer`
  - : A function that combines source values into an accumulator. Its return value becomes the `accumulator` argument on the next call. The function is called with the following arguments:
    - `accumulator`
      - : The value returned by the previous call to `reducer`. On the first call, it is `initialValue` if supplied, or the first source value otherwise.
    - `value`
      - : The current value being processed. On the first call, it is the first source value if `initialValue` is supplied, or the second source value otherwise.
    - `index`
      - : The index of the current value being processed. On the first call, it is `0` if `initialValue` is supplied, or `1` otherwise.
- `initialValue` *[optional]*
  - : The initial value of the accumulator. If omitted, the first source value is used, and the reducer starts with the second source value. Supplying `undefined` explicitly counts as providing an initial value.
- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to cancel the operation. Aborting the signal unsubscribes from the source and rejects the promise with the signal's [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason). If the signal is already aborted, the promise rejects without subscribing to the source.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the final accumulator when the source completes. If the source completes without emitting any values, the promise resolves to `initialValue` if supplied, or rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) otherwise.

If the source errors or `reducer` throws an exception, the promise rejects with that error. If the operation is aborted, the promise rejects with the abort reason.

## Description

Like other promise-returning operators, this method subscribes to the source immediately when called. It does not require a separate call to [subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

If `initialValue` is supplied, `reducer` is called for each source value, starting at index `0`. Otherwise, the first source value initializes the accumulator, and `reducer` starts with the second value at index `1`. If the source emits only one value and no initial value is supplied, the promise resolves to that value without calling `reducer`.

The return value of `reducer` is passed to the next call as-is, without awaiting it. If the final accumulator is a promise, the returned promise adopts its eventual state. If the source never completes, the promise remains pending unless the operation errors or is aborted.

If `reducer` throws an exception, the operation unsubscribes from the source.

## Examples

### Using reduce()

This example counts the first five button clicks with an accumulator, then displays the total when the stream completes. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-reduce
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-reduce
const btn = document.querySelector("button");
const output = document.querySelector("p");

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .take(5)
    .reduce((count) => count + 1, 0)
    .then((result) => {
      restart.disabled = false;
      output.textContent = `Total clicks: ${result}`;
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/reduce)

## See also

- [Observable.map()](Web-API-Observable-map--d26e86c32e.md)
- [Observable.flatMap()](Web-API-Observable-flatMap--ec56c1a436.md)
- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
