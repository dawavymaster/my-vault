---
title: 'MDN — Subscriber: next() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/next
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aebc5ae9d9595ec5a40c3f75f047daea8e4b7235d0fd14197a2b0e0ba21a3934
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
upstream_status:
- experimental
---

# MDN — Subscriber: next() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Observable: subscribe() method](Web-API-Observable-subscribe--59bd0a4bdd.md) · [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) · [Subscriber](Web-API-Subscriber--5439e61487.md) · [Subscriber: active property](Web-API-Subscriber-active--d5ce39dafa.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/next) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/next/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/subscriber/next/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Subscriber.next`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/next)

The **`next()`** method of the [Subscriber](Web-API-Subscriber--5439e61487.md) interface sends a value to each observer of the subscription, invoking its `next` callback synchronously. These callbacks are supplied to [Observable.subscribe()](Web-API-Observable-subscribe--59bd0a4bdd.md).

## Syntax

```js-nolint
next(value)
```

### Parameters

- `value`
  - : The value to send to observers. This can be any JavaScript value.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

If the subscriber is no longer [active](Web-API-Subscriber-active--d5ce39dafa.md), this method does nothing. An exception thrown by an observer's `next` callback is reported to the global object; it does not call that observer's `error` callback or stop delivery to other observers.

> [!NOTE]
> This shared-subscription behavior may change. A [proposal to give each observer its own `Subscriber`](https://github.com/WICG/observable/issues/217) would make each subscription start a separate execution instead of reusing an active subscription.

## Examples

See the main [Subscriber](Web-API-Subscriber--5439e61487.md) reference page for a basic example, and [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md) for additional examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/next)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Subscriber/next)

## See also

- [Creating custom observables](Web-API-Observable_API-Creating_observables--65b8d160a6.md)
- [Observable explainer](https://github.com/WICG/observable/blob/master/README.md)
