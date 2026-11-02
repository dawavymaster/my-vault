---
title: 'MDN — ServiceWorkerGlobalScope: paymentrequest event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df24eaf5dc4d94fe603eaa2c22712e588865a656c2955916b37cc7c655b23909
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
upstream_status:
- experimental
---

# MDN — ServiceWorkerGlobalScope: paymentrequest event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [PaymentRequest: show() method](Web-API-PaymentRequest-show--10288ff0d5.md) · [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) · [PaymentRequestEvent: respondWith() method](Web-API-PaymentRequestEvent-respondWith--90003510c1.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/paymentrequest_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/paymentrequest_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ServiceWorkerGlobalScope.paymentrequest_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event)*[secure context required]**[worker availability: see upstream page]*

The **`paymentrequest`** event of the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) interface is fired on a payment app when a payment flow has been initiated on the merchant website via the [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("paymentrequest", (event) => { })

onpaymentrequest = (event) => { }
```

## Event type

A [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md). Inherits from [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event)

## Examples

When the [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method is invoked, a `paymentrequest` event is fired on the service worker of the payment app. This event is listened for inside the payment app's service worker to begin the next stage of the payment process.

```js
let paymentRequestEvent;
const resolver = Promise.withResolvers();
let client;

// `self` is the global object in service worker
self.addEventListener("paymentrequest", async (e) => {
  if (paymentRequestEvent) {
    // If there's an ongoing payment transaction, reject it.
    resolver.reject();
  }
  // Preserve the event for future use
  paymentRequestEvent = e;

  // …
});
```

When a `paymentrequest` event is received, the payment app can open a payment handler window by calling [PaymentRequestEvent.openWindow()](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/openWindow). The payment handler window will present the customers with a payment app interface where they can authenticate, choose shipping address and options, and authorize the payment.

When the payment has been handled, [PaymentRequestEvent.respondWith()](Web-API-PaymentRequestEvent-respondWith--90003510c1.md) is used to pass the payment result back to the merchant website.

See [Receive a payment request event from the merchant](https://web.dev/articles/orchestrating-payment-transactions#receive-payment-request-event) for more details of this stage.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/paymentrequest_event)

## See also

- [Web-based Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Web-based%20Payment%20Handler%20API)
- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
