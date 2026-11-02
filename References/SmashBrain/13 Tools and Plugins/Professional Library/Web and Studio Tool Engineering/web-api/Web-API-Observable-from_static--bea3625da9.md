---
title: 'MDN — Observable: from() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d10a0dff5a6066bbd46066228ae1ab44e72671b12c1f0b01588e5b46fe616c18
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
upstream_status:
- experimental
---

# MDN — Observable: from() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: takeUntil() method](Web-API-Observable-takeUntil--a195acca3e.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/from_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/from_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Observable.from_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static)

The **`from()`** static method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns an observable converted from a promise, iterable, or async iterable; existing observables are returned unchanged.

## Syntax

```js-nolint
Observable.from(value)
```

### Parameters

- `value`
  - : An object to convert to an observable: an [Observable](Web-API-Observable--ff7cdb98e5.md), a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), an [iterable object](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), or an [async iterable object](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

### Return value

An [Observable](Web-API-Observable--ff7cdb98e5.md). If `value` is already an observable, it is returned unchanged. Otherwise, a new observable is returned that emits values from `value` when subscribed to.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `value` cannot be converted to an observable. Primitive values, including strings, are not accepted.

## Description

The conversion checks for an existing observable first, then an async iterable, then an iterable, and finally a promise.

- A promise contributes its fulfillment value, followed by completion. A rejection becomes an error.
- An iterable contributes its values synchronously, followed by completion when the iterator is exhausted.
- An async iterable contributes its values as they become available, followed by completion when the iterator is exhausted.

Errors while iterating become errors in the observable.

Calling `from()` does not subscribe to the returned observable. However, converting an existing promise does not defer the work that created it. Unsubscribing also does not cancel that work. If the promise rejects after the subscriber becomes inactive, the error is reported to the global object.

Many methods that take observables, such as [Observable.takeUntil()](Web-API-Observable-takeUntil--a195acca3e.md), implicitly convert the argument to observables, so you can pass promises, iterables, and async iterables as well.

## Examples

### Converting a synchronous iterable

Calling `from()` creates the observable without starting iteration. In this example, subscribing delivers all array values and the completion notification before `subscribe()` returns:

```js
const observable = Observable.from([1, 2, 3]);

console.log("Before subscribing");
observable.subscribe({
  next(value) {
    console.log(value);
  },
  complete() {
    console.log("Complete");
  },
});
console.log("After subscribing");

// Before subscribing
// 1
// 2
// 4
// Complete
// After subscribing
```

### Converting a promise

This example converts a promise for the first button click into an observable. It displays the click's coordinates, then a completion message. Click Restart after the stream ends to try again.

```html hidden live-sample___from-promise
<button>Click me</button>
<p>Waiting for a click</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___from-promise
const btn = document.querySelector("button");
const output = document.querySelector("p");
const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for a click";
  const firstClick = btn.when("click").first();

  Observable.from(firstClick).subscribe({
    next(event) {
      output.textContent = `${event.clientX},${event.clientY}`;
    },
    complete() {
      restart.disabled = false;
      output.textContent += " — Complete.";
    },
  });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static)

### Converting an async iterable

This example logs chunks of text from a fetched file. The decoded [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) is an async iterable; each chunk may contain part of a line or several lines.

```js
const response = await fetch("/data.txt");
if (!response.ok) {
  throw new Error(`Request failed: ${response.status}`);
}

const textStream = response.body.pipeThrough(new TextDecoderStream());

Observable.from(textStream).subscribe({
  next(chunk) {
    console.log(chunk);
  },
  error(error) {
    console.error("Reading failed:", error);
  },
  complete() {
    console.log("Stream complete");
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/from_static)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
