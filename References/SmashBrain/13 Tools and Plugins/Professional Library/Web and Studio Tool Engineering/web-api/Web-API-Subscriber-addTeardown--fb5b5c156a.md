---
title: 'MDN — Subscriber: addTeardown() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/addTeardown
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e6d57aaf2802db282b683667159e914c5f58170ce7c61d72d2ac4d6c3c53219
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
upstream_status:
- experimental
---

# MDN — Subscriber: addTeardown() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable: Observable() constructor](Web-API-Observable-Observable--64cdfbcad5.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: active property](Web-API-Subscriber-active--d5ce39dafa.md) · [Subscriber: complete() method](Web-API-Subscriber-complete--2ca0abaed1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/addTeardown) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/addteardown/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/addteardown/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Subscriber.addTeardown`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/addTeardown)

The **`addTeardown()`** method of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface registers a callback to clean up resources when the subscription ends. This happens when either [Subscriber.complete()](Web-API-Subscriber-complete--2ca0abaed1.md) or [Subscriber.error()](Web-API-Subscriber-error--cb10ff02f4.md) is called, or when all observers [unsubscribe](Web-API-Observable_API-Using_observables--65559d82df.md).

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

The producer calls this method from the callback supplied to the [Observable()](Web-API-Observable-Observable--64cdfbcad5.md) constructor. Calling `addTeardown()` registers the cleanup function; it does not end the subscription.

## Syntax

```js-nolint
addTeardown(callback)
```

### Parameters

- `callback`
  - : A callback function that takes no arguments and runs when the subscription ends. Its return value is ignored, so a returned promise is not awaited.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Callbacks registered while the subscriber is active run synchronously, in reverse registration order, after [active](Web-API-Subscriber-active--d5ce39dafa.md) becomes `false` and [signal](Web-API-Subscriber-signal--b3706e7dd1.md) is aborted. When the producer calls `complete()` or `error()`, teardown callbacks run before the corresponding observer callbacks.

If the subscriber is already inactive when `addTeardown()` is called, the supplied callback runs immediately. If a teardown callback throws, the exception is reported to the global object and the remaining teardown callbacks still run.

## Examples

### Callback order

This example registers two teardown callbacks before completion and one afterward. The first two run in reverse registration order, before the observer's `complete()` callback; the last runs immediately when it is registered.

```js
const observable = new Observable((subscriber) => {
  subscriber.addTeardown(() => console.log("First registered"));
  subscriber.addTeardown(() => console.log("Second registered"));
  subscriber.complete();
  subscriber.addTeardown(() => console.log("Registered after completion"));
});

observable.subscribe({
  complete() {
    console.log("Complete");
  },
});

// Second registered
// First registered
// Complete
// Registered after completion
```

See the main [Subscriber](Web-API-Subscriber--5439e61487.md) reference page for a basic example, and [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for additional examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/addTeardown)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/addTeardown)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
