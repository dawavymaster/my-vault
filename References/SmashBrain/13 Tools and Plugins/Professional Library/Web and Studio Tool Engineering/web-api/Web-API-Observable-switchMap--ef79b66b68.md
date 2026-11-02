---
title: 'MDN — Observable: switchMap() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95d4127f347d15e1cff289f5a0fbc72dec260036e7f27b07e555b3eb2166571e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 494
upstream_status:
- experimental
---

# MDN — Observable: switchMap() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Observable: flatMap() method](Web-API-Observable-flatMap--ec56c1a436.md) · [Observable: from() static method](Web-API-Observable-from_static--bea3625da9.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/switchmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/switchmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.switchMap`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap)

The **`switchMap()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that maps each value of the source observable to an inner observable and emits values from only the latest inner observable.

## Syntax

```js-nolint
switchMap(mapper)
```

### Parameters

- `mapper`
  - : A function to execute for each value emitted by the source observable. It must return a value that can be converted to an observable by [Observable.from()](Web-API-Observable-from_static--bea3625da9.md): an [Observable](Web-API-Observable--ff7cdb98e5.md), a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), an iterable object, or an async iterable object. The function is called with the following arguments:
    - `value`
      - : The current value being processed.
    - `index`
      - : The index of the current value being processed, starting from `0`.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it calls `mapper` for each source value, converts the return value to an observable, and emits that inner observable's values. It unsubscribes from the current inner observable before calling `mapper` for a new source value. The returned observable completes after the source and the last inner observable have completed.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

Only values from the latest inner observable are forwarded. To process all source values sequentially, waiting for each inner observable to complete, use [flatMap()](Web-API-Observable-flatMap--ec56c1a436.md) instead.

If `mapper` throws an exception or its return value cannot be converted to an observable, the returned observable errors. Errors from the source or the active inner observable are also forwarded. In each case, the returned observable unsubscribes from its source and any active inner observable.

Unsubscribing from an inner observable does not necessarily cancel its underlying work. For example, when the mapper returns a promise from `fetch()`, switching to a new inner observable does not abort the request. See [Canceling asynchronous work](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for a custom observable that supports cancellation.

## Examples

### Toggling a stream

In this example, each button click starts or stops a counter. The custom observable emits a value every 500 milliseconds and registers a teardown callback to clear the interval when its subscription ends.

```html hidden live-sample___toggle-stream
<button>Start count</button>
<p>Count not started</p>
```

```js live-sample___toggle-stream
const btn = document.querySelector("button");
const output = document.querySelector("p");

const counter = new Observable((subscriber) => {
  let n = 1;
  const interval = setInterval(() => subscriber.next(n++), 500);
  subscriber.addTeardown(() => clearInterval(interval));
});

btn
  .when("click")
  .switchMap((event, index) => {
    const start = index % 2 === 0;
    btn.textContent = start ? "Stop count" : "Start count";
    return start ? counter : [];
  })
  .subscribe((value) => {
    output.textContent = value;
  });
```

Switching to an empty array unsubscribes from the counter and clears its interval. The button's click subscription stays active, so the next click starts a new count from `1`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap)

### Eager lookahead search

This example fetches search suggestions as the user types into a search input. It assumes that `/search-items` returns a JSON array of results and that `updateLookahead()` displays those results.

```js
const textbox = document.querySelector('input[type="search"]');

textbox
  .when("input")
  .map(() => textbox.value.trim())
  .filter((query) => query.length > 3)
  .switchMap((query) =>
    fetch(`/search-items?q=${encodeURIComponent(query)}`)
      .then((response) => {
        if (!response.ok) {
          throw new Error(`Search failed: ${response.status}`);
        }
        return response.json();
      })
      .catch((error) => {
        console.error(error);
        return [];
      }),
  )
  .subscribe(updateLookahead);
```

Each query longer than three characters starts a request. `switchMap()` converts the returned promise to an observable and unsubscribes from the previous inner observable. If an earlier request finishes after a newer qualifying query has been entered, its results are ignored. Unsubscribing does not abort the underlying `fetch()` request itself.

The promise's `catch()` handler returns an empty results array on failure, so the outer subscription continues listening for input after a failed search.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/switchMap)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
