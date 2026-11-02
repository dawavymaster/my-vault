---
title: MDN — PaymentRequestEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5ffa0007595653c9ad491478a4e96647e49364cd044188ad0df06cb60894c4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 308
upstream_status:
- experimental
---

# MDN — PaymentRequestEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [PaymentRequest: show() method](Web-API-PaymentRequest-show--10288ff0d5.md) · [PaymentRequestEvent: PaymentRequestEvent() constructor](Web-API-PaymentRequestEvent-PaymentRequestEvent--ea9162bc58.md) · [PaymentRequestEvent: changePaymentMethod() method](Web-API-PaymentRequestEvent-changePaymentMethod--c011e80a74.md) · [PaymentRequestEvent: modifiers property](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md) · [PaymentRequestEvent: respondWith() method](Web-API-PaymentRequestEvent-respondWith--90003510c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PaymentRequestEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent)*[worker availability: see upstream page]*

The **`PaymentRequestEvent`** interface of the [Web-based Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Web-based%20Payment%20Handler%20API) is the object passed to a payment handler when a [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) is made.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent)

## Constructor

- [PaymentRequestEvent()](Web-API-PaymentRequestEvent-PaymentRequestEvent--ea9162bc58.md) *[experimental]*
  - : Creates a new `PaymentRequestEvent` object instance.

## Instance properties

- [methodData](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/methodData) *[read-only]* *[experimental]*
  - : Returns an array of objects containing payment method identifiers for the payment methods that the website accepts and any associated payment method specific data.
- [modifiers](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md) *[read-only]* *[experimental]*
  - : Returns an array of objects containing changes to payment details.
- [paymentRequestId](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/paymentRequestId) *[read-only]* *[experimental]*
  - : Returns the ID of the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object.
- [paymentRequestOrigin](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/paymentRequestOrigin) *[read-only]* *[experimental]*
  - : Returns the origin where the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object was initialized.
- [topOrigin](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/topOrigin) *[read-only]* *[experimental]*
  - : Returns the top-level origin where the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object was initialized.
- [total](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/total) *[read-only]* *[experimental]*
  - : Returns the total amount being requested for payment.

## Instance methods

- [changePaymentMethod()](Web-API-PaymentRequestEvent-changePaymentMethod--c011e80a74.md) *[experimental]*
  - : Gets an updated total, given payment method details.
- [openWindow()](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/openWindow) *[experimental]*
  - : Opens the specified URL in a new window, if and only if the given URL is on the same origin as the calling page. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a reference to a [WindowClient](Web-API-WindowClient--51b69e8d52.md).
- [respondWith()](Web-API-PaymentRequestEvent-respondWith--90003510c1.md) *[experimental]*
  - : Prevents the default event handling and allows you to provide a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a [PaymentResponse](Web-API-PaymentResponse--7148191c10.md) object yourself.

## Examples

When the [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method is invoked, a [paymentrequest](Web-API-ServiceWorkerGlobalScope-paymentrequest_event--96f17ad9b2.md) event is fired on the service worker of the payment app. This event is listened for inside the payment app's service worker to begin the next stage of the payment process.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent)

## See also

- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
