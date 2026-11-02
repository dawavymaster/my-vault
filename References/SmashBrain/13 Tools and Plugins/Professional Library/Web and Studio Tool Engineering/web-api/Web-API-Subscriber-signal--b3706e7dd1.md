---
title: 'MDN — Subscriber: signal property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/signal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3edce851f4efd7083c4b02e22fdac0e9279d1929385beecf49c5f0b9fcac55dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
upstream_status:
- experimental
---

# MDN — Subscriber: signal property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: addTeardown() method](Web-API-Subscriber-addTeardown--fb5b5c156a.md) · [Subscriber: complete() method](Web-API-Subscriber-complete--2ca0abaed1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/signal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/signal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/signal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Subscriber.signal`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/signal)

The **`signal`** read-only property of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface provides an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that is aborted when the subscription ends. A producer can pass this signal to APIs such as [fetch()](Web-API-Window-fetch--920006feb5.md) to cancel work when it is no longer needed.

## Value

An internally created [AbortSignal](Web-API-AbortSignal--c81bb27051.md). It is aborted when [Subscriber.complete()](Web-API-Subscriber-complete--2ca0abaed1.md) or [Subscriber.error()](Web-API-Subscriber-error--cb10ff02f4.md) is called, or when all observers unsubscribe.

## Description

This is a different object from any signal passed to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md). A signal passed to `subscribe()` controls the observers subscribed with that signal; `subscriber.signal` tracks the shared subscription. When one observer unsubscribes, `subscriber.signal` is not aborted if other observers are still subscribed.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

For cleanup that does not use an API accepting an `AbortSignal`, use [Subscriber.addTeardown()](Web-API-Subscriber-addTeardown--fb5b5c156a.md). Unlike registering an `abort` event listener, `addTeardown()` also runs the callback immediately if the subscriber is already inactive.

## Examples

### Canceling a fetch request

This example wraps a request for `/data.json` in an observable. Passing `subscriber.signal` to `fetch()` associates the request with the subscription's lifetime.

```js
const observable = new Observable((subscriber) => {
  fetch("/data.json", { signal: subscriber.signal })
    .then((response) => {
      if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`);
      }
      return response.json();
    })
    .then((data) => {
      subscriber.next(data);
      subscriber.complete();
    })
    .catch((error) => {
      if (subscriber.active) {
        subscriber.error(error);
      }
    });
});

const controller = new AbortController();
observable.subscribe(
  {
    next(data) {
      console.log(data);
    },
    error(error) {
      console.error(error);
    },
  },
  { signal: controller.signal },
);

// To cancel the subscription and any pending request:
// controller.abort();
```

If `controller.abort()` is called while the request is pending, the only observer unsubscribes, which aborts `subscriber.signal` and cancels the request. The promise rejection handler checks `subscriber.active` so that cancellation does not cause a call to `error()` on an inactive subscriber, which would report an error to the global object.

On success, the producer sends the parsed data and completes the subscription. Request failures are forwarded to the observer's `error` callback while the subscription is active.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/signal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/signal)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
