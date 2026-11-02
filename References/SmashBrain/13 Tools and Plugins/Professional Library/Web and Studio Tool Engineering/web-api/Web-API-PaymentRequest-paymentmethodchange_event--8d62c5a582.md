---
title: 'MDN — PaymentRequest: paymentmethodchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/paymentmethodchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3b0d1142e8a1a4855daa6be6d7c74b4073fde7eeb3fa57d06aa6d520422a51a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — PaymentRequest: paymentmethodchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) · [PaymentMethodChangeEvent: methodDetails property](Web-API-PaymentMethodChangeEvent-methodDetails--b60e11efe4.md) · [PaymentMethodChangeEvent: methodName property](Web-API-PaymentMethodChangeEvent-methodName--8eb69d2587.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/paymentmethodchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/paymentmethodchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/paymentmethodchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.PaymentRequest.paymentmethodchange_event`

## Reference text

*[secure context required]*

The **`paymentmethodchange`** event is delivered the [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) to a [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) object when the user changes the payment method within a given payment handler.

For example, if the user switches from one credit card to another on their [Apple Pay](https://www.apple.com/apple-pay/) account, a `paymentmethodchange` event is fired to let you know about the change.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("paymentmethodchange", (event) => { })

onpaymentmethodchange = (event) => { }
```

## Event type

A [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/paymentmethodchange_event)

## Examples

Let's take a look at an example. This code creates a new [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md), adds a handler for the `paymentmethodchange` event by calling the request's [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), then calls [show()](Web-API-PaymentRequest-show--10288ff0d5.md) to present the payment interface to the user.

The code assumes the existence of a method `detailsForTransaction()`, which will return an object that can be passed as the [`details`](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) argument to the `PaymentRequest` constructor.

```js
const paymentRequest = new PaymentRequest(
  paymentMethods,
  detailsForTransaction(),
);

paymentRequest.addEventListener("paymentmethodchange", handlePaymentChange);

paymentRequest
  .show()
  .then((response) => response.complete("success"))
  .catch((err) => console.error(`Error handling payment request: ${err}`));
```

The event handler function itself, `handlePaymentChange()`, looks like this:

```js
handlePaymentChange = (event) => {
  const detailsUpdate = {};

  if (event.methodName === "https://apple.com/apple-pay") {
    const serviceFeeInfo = calculateServiceFee(event.methodDetails);
    Object.assign(detailsUpdate, serviceFeeInfo);
  }

  event.updateWith(detailsUpdate);
};
```

This begins by looking at the event's [methodName](Web-API-PaymentMethodChangeEvent-methodName--8eb69d2587.md) property; if that indicates that the user is trying to use Apple Pay, we pass the [methodDetails](Web-API-PaymentMethodChangeEvent-methodDetails--b60e11efe4.md) into a function called `calculateServiceFee()`, which we might create to take the information about the transaction, such as the underlying credit card being used to service the Apple Pay request, and compute and return an object that specifies changes to be applied to the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) in order to add any service fees that the payment method might require.

Before the event handler returns, it calls the event's [updateWith()](Web-API-PaymentRequestUpdateEvent-updateWith--bef332d1f3.md) method to integrate the changes into the request.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/paymentmethodchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/paymentmethodchange_event)

## See also

- [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [merchantvalidation](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/merchantvalidation_event) event
- [shippingaddresschange](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingaddresschange_event) event
- [shippingoptionchange](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingoptionchange_event) event
