---
title: 'MDN — Observable: subscribe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af4f6ea4e2c93edba3a39df505a42bb1701c298b25c2d16027ee43eed0815c2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
upstream_status:
- experimental
---

# MDN — Observable: subscribe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable](Web-API-Observable--ff7cdb98e5.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/subscribe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/observable/subscribe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Observable.subscribe`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe)

The **`subscribe()`** method of the [Observable](Web-API-Observable--ff7cdb98e5.md) interface subscribes to the observable, receiving its values, errors, and completion through observer callbacks.

## Syntax

```js-nolint
subscribe()
subscribe(observer)
subscribe(observer, options)
```

### Parameters

- `observer` *[optional]*
  - : An object containing any of the following callback functions:
    - `next` *[optional]*
      - : A function called with each value emitted by the observable.
    - `error` *[optional]*
      - : A function called with the error when the observable errors. If omitted, the error is reported to the global object.
    - `complete` *[optional]*
      - : A function called without arguments when the observable completes. Unsubscribing does not call this callback.

    Alternatively, `observer` can be a function, which is equivalent to passing an object with that function as its `next` callback. All callback return values are ignored.

- `options` *[optional]*
  - : An options object containing the following properties:
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to unsubscribe this observer. If the signal is already aborted, the observer receives no notifications. See [Unsubscribing from an observable](Web-API-Observable_API-Using_observables--65559d82df.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Calling `subscribe()` starts a subscription immediately. Values may be delivered synchronously, before `subscribe()` returns. Multiple observers share the observable's active [Subscriber](Web-API-Subscriber--5439e61487.md); unsubscribing one observer does not unsubscribe the others.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

The observer's callbacks receive notifications from the producer. They do not define or replace the producer's `Subscriber` methods. An error or completion ends the subscription, so the observer receives no subsequent values.

If an observer callback throws an exception, it is reported to the global object without ending the subscription or calling the observer's `error` callback. Returned promises are not awaited, and their rejections are not handled by `subscribe()`.

## Examples

### Receiving values and completion

This example displays the coordinates of the first three button clicks, then a completion message. The observer's `next` callback handles each value, and its `complete` callback handles the end of the stream. Click Restart to try again after completion.

```html hidden live-sample___basic-subscribe
<button>Click me</button>
<p>Waiting for clicks</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___basic-subscribe
const btn = document.querySelector("button");
const output = document.querySelector("p");
const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Waiting for clicks";
  btn
    .when("click")
    .take(3)
    .subscribe({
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe)

### Unsubscribing

This example displays mouse coordinates until the Stop button is clicked. Aborting removes the observer without calling a completion callback. Click Restart to subscribe again.

```html hidden live-sample___unsubscribe
<button>Stop</button>
<p>Move the mouse</p>
<button id="restart" disabled>Restart</button>
```

```js live-sample___unsubscribe
const btn = document.querySelector("button");
const output = document.querySelector("p");
const restart = document.querySelector("#restart");

function start() {
  restart.disabled = true;
  output.textContent = "Move the mouse";
  const controller = new AbortController();

  document.body.when("mousemove").subscribe(
    (event) => {
      output.textContent = `${event.clientX},${event.clientY}`;
    },
    { signal: controller.signal },
  );

  btn
    .when("click")
    .take(1)
    .subscribe(() => {
      controller.abort();
      output.textContent += " — Stopped";
      restart.disabled = false;
    });
}

restart.when("click").subscribe(start);
start();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Observable/subscribe)

## See also

- [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
