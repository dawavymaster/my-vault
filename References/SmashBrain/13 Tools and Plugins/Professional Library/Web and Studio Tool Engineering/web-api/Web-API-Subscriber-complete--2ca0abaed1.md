---
title: 'MDN — Subscriber: complete() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/complete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ac9783c08d94c1d0731197d1bcba69fa9775f3fb53ef59a0ead007e2ae95fa1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
upstream_status:
- experimental
---

# MDN — Subscriber: complete() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Using observables](Web-API-Observable_API-Using_observables--65559d82df.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: active property](Web-API-Subscriber-active--d5ce39dafa.md) · [Subscriber: addTeardown() method](Web-API-Subscriber-addTeardown--fb5b5c156a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/complete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/complete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/complete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Subscriber.complete`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/complete)

The **`complete()`** method of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface closes the subscription and notifies observers that the stream has completed successfully.

## Syntax

```js-nolint
complete()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Calling this method sets [active](Web-API-Subscriber-active--d5ce39dafa.md) to `false`, aborts [signal](Web-API-Subscriber-signal--b3706e7dd1.md), and runs the registered [teardown callbacks](Web-API-Subscriber-addTeardown--fb5b5c156a.md). It then synchronously invokes each observer's `complete` callback, as supplied in the `observer` object passed to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md). If the subscriber is already inactive, this method does nothing. Calling `complete()` does not stop execution of the producer's code; subsequent calls to [Subscriber.next()](Web-API-Subscriber-next--345d7cc772.md) on this subscriber have no effect.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

[Unsubscribing](Web-API-Observable_API-Using_observables--65559d82df.md) does not invoke an observer's `complete` callback. Use `addTeardown()` for cleanup that must also run when observers unsubscribe or the stream errors.

## Examples

See the main [Subscriber](Web-API-Subscriber--5439e61487.md) reference page for a basic example, and [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for additional examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/complete)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/complete)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
