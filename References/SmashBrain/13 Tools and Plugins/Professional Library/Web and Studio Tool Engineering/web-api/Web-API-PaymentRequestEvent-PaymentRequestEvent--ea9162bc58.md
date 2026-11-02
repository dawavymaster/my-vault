---
title: 'MDN — PaymentRequestEvent: PaymentRequestEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/PaymentRequestEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 020f89880e8c79aa85f70a6c135487646311397911fdcf8dd7fab329a3062ab0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
upstream_status:
- experimental
---

# MDN — PaymentRequestEvent: PaymentRequestEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [ServiceWorkerGlobalScope: paymentrequest event](Web-API-ServiceWorkerGlobalScope-paymentrequest_event--96f17ad9b2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/PaymentRequestEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/paymentrequestevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/paymentrequestevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PaymentRequestEvent.PaymentRequestEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/PaymentRequestEvent)*[worker availability: see upstream page]*

The **`PaymentRequestEvent`** constructor creates a new [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) object instance.

## Syntax

```js-nolint
new PaymentRequestEvent(type)
new PaymentRequestEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `paymentrequest`.
- `options` *[optional]*
  - : An object that, in addition of the properties defined in [ExtendableEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent), can have the following properties:
    - `methodData`
      - : An array of `PaymentMethodData` objects (see [`methodData` > Value](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/methodData#value)) containing payment method identifiers for the payment methods
        that the website accepts and any associated payment method-specific data.
    - `modifiers`
      - : An array of objects containing changes to payment details.
    - `paymentRequestId`
      - : The ID of the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object.
    - `paymentRequestOrigin`
      - : The origin where the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object was initialized.
    - `topOrigin`
      - : The top-level origin where the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object was initialized.
    - `total`
      - : The total amount being requested for payment.

### Return value

A new [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) object.

## Examples

A developer would not use this constructor manually. A new `PaymentRequestEvent` object is constructed when a handler is invoked as a result of the [paymentrequest](Web-API-ServiceWorkerGlobalScope-paymentrequest_event--96f17ad9b2.md) event firing.

```js
self.addEventListener("paymentrequest", (e) => {
  // …
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/PaymentRequestEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/PaymentRequestEvent)

## See also

- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
