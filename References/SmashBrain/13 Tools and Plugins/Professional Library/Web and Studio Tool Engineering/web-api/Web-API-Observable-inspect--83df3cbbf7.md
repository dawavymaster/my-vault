---
title: 'MDN — Observable: inspect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b80e6ae6a589f4501147a910796903339a931aad0e6aa3fc7611d03b8f4a185
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 343
upstream_status:
- experimental
---

# MDN — Observable: inspect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/inspect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/inspect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.inspect`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect)

The **`inspect()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface returns a new observable that mirrors the source observable and calls callbacks to inspect its values and subscription lifecycle.

## Syntax

```js-nolint
inspect()
inspect(inspector)
```

### Parameters

- `inspector` *[optional]*
  - : An object containing any of the following callback functions:
    - `next` *[optional]*
      - : A function called with each source value before it is forwarded to observers.
    - `error` *[optional]*
      - : A function called with the source's error before it is forwarded to observers.
    - `complete` *[optional]*
      - : A function called without arguments when the source completes, before completion is forwarded to observers.
    - `subscribe` *[optional]*
      - : A function called without arguments when the returned observable's subscription starts, before it subscribes to the source.
    - `abort` *[optional]*
      - : A function called with the abort reason when all observers unsubscribe from the returned observable. It is not called when the source completes or errors.

    Alternatively, `inspector` can be a function, which is equivalent to passing an object with that function as its `next` callback. All callback return values are ignored.

### Return value

A new [Observable](Web-API-Observable--ff7cdb98e5.md). When subscribed to, it emits the source observable's values and forwards its completion or error, calling the corresponding inspector callbacks before forwarding each notification.

## Description

Like other observable-returning operators, this method is lazy: calling it creates a new observable without subscribing to the source. Processing starts when the returned observable is subscribed to.

If a `subscribe`, `next`, `error`, or `complete` callback throws an exception, the returned observable errors with that exception. A thrown exception from `subscribe` prevents subscription to the source. An exception thrown by `abort` is reported to the global object.

The callbacks run synchronously. Returned promises are not awaited, and their rejections are not handled by `inspect()`.

## Examples

### Using inspect()

This example counts the first three button clicks. The `inspect()` callbacks log the subscription's start, each event before the count is updated, and the final count when the subscription completes. Click Restart after the stream ends to try again.

```html hidden live-sample___basic-inspect
<button>Click me</button>
<p>Click count: 0</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-inspect
const btn = document.querySelector("button");
const para = document.querySelector("p");

let countValue = 0;

function increment() {
  countValue++;
  para.textContent = `Click count: ${countValue}`;
}

const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  countValue = 0;
  para.textContent = "Click count: 0";
  btn
    .when("click")
    .take(3)
    .inspect({
      subscribe() {
        console.log(`Subscription started`);
      },
      next(e) {
        console.log(`Count value before click: ${countValue}`);
        console.log(`Event type: ${e.type}`);
      },
      complete() {
        console.log(`Final count value: ${countValue}`);
      },
    })
    .subscribe({
      next: increment,
      complete() {
        para.textContent = `No more clicks!`;
        restart.disabled = false;
      },
    });
}

restart.when("click").subscribe(start);
start();
```

Open the browser's console and click the button three times to see the logged notifications.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/inspect)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
