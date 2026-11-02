---
title: 'MDN — ServiceWorkerGlobalScope: canmakepayment event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0814d418bbdd016c17653994b4ca4dd4f94233e2c2611ae618e26c73b208e7fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
upstream_status:
- experimental
---

# MDN — ServiceWorkerGlobalScope: canmakepayment event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [PaymentRequest: PaymentRequest() constructor](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/canmakepayment_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/canmakepayment_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.ServiceWorkerGlobalScope.canmakepayment_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event)*[secure context required]**[worker availability: see upstream page]*

The **`canmakepayment`** event of the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) interface is fired on a payment app's service worker to check whether it is ready to handle a payment. Specifically, it is fired when the merchant website calls the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("canmakepayment", (event) => { })

oncanmakepayment = (event) => { }
```

## Event type

A [CanMakePaymentEvent](https://developer.mozilla.org/en-US/docs/Web/API/CanMakePaymentEvent). Inherits from [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event)

## Examples

The `canmakepayment` event is fired on a payment app's service worker to check whether it is ready to handle a payment. Specifically, it is fired when the merchant website calls the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor. The service worker can then use the [CanMakePaymentEvent.respondWith()](https://developer.mozilla.org/en-US/docs/Web/API/CanMakePaymentEvent/respondWith) method to respond appropriately:

```js
self.addEventListener("canmakepayment", (e) => {
  e.respondWith(
    new Promise((resolve, reject) => {
      someAppSpecificLogic()
        .then((result) => {
          resolve(result);
        })
        .catch((error) => {
          reject(error);
        });
    }),
  );
});
```

`respondWith()` returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean value to signal that the service worker is ready to handle a payment request (`true`), or not (`false`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/canmakepayment_event)

## See also

- [Web-based Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Web-based%20Payment%20Handler%20API)
- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
