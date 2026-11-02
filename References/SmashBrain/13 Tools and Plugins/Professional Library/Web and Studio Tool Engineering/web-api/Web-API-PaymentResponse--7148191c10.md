---
title: MDN — PaymentResponse
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42815ec09fb31c9e2e2ecf2ecf17bba38a0d7be27020067ca66a672681821c11
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 453
---

# MDN — PaymentResponse

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [PaymentRequest: PaymentRequest() constructor](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) · [PaymentRequest: show() method](Web-API-PaymentRequest-show--10288ff0d5.md) · [PaymentResponse: complete() method](Web-API-PaymentResponse-complete--a3e1d6514c.md) · [PaymentResponse: payerdetailchange event](Web-API-PaymentResponse-payerdetailchange_event--5d7d186283.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentresponse/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentresponse/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PaymentResponse`

## Reference text

*[secure context required]*

The **`PaymentResponse`** interface of the [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) is returned after a user selects a payment method and approves a payment request.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse)

## Instance properties

- [PaymentResponse.details](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/details) *[read-only]*
  - : Returns a JSON-serializable object that provides a payment method specific message used by the merchant to process the transaction and determine successful fund transfer. The contents of the object depend on the payment method being used. Developers need to consult whomever controls the URL for the expected shape of the details object.
- [PaymentResponse.methodName](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/methodName) *[read-only]*
  - : Returns the payment method identifier for the payment method that the user selected, for example, Visa, Mastercard, PayPal, etc.
- [PaymentResponse.payerEmail](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/payerEmail) *[read-only]*
  - : Returns the email address supplied by the user. This option is only present when the `requestPayerEmail` option is set to `true` in the `options` parameter of the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.
- [PaymentResponse.payerName](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/payerName) *[read-only]*
  - : Returns the name supplied by the user. This option is only present when the `requestPayerName` option is set to true in the `options` parameter of the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.
- [PaymentResponse.payerPhone](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/payerPhone) *[read-only]*
  - : Returns the phone number supplied by the user. This option is only present when the `requestPayerPhone` option is set to `true` in the `options` parameter of the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.
- [PaymentResponse.requestId](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/requestId) *[read-only]*
  - : Returns the identifier of the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) that produced the current response. This is the same value supplied in the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor by `details.id`.
- [PaymentResponse.shippingAddress](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/shippingAddress) *[read-only]*
  - : Returns the shipping Address supplied by the user. This option is only present when the `requestShipping` option is set to `true` in the `options` parameter of the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.
- [PaymentResponse.shippingOption](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/shippingOption) *[read-only]*
  - : Returns the ID attribute of the shipping option selected by the user. This option is only present when the `requestShipping` option is set to `true` in the `options` parameter of the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.

## Instance methods

- [PaymentResponse.retry()](Web-API-PaymentResponse-retry--a5e137cefb.md)
  - : If something is wrong with the payment response's data (and there is a recoverable error), this method allows a merchant to request that the user retry the payment. The method takes an object as argument, which is used to signal to the user exactly what is wrong with the payment response so they can try to correct any issues.
- [PaymentResponse.complete()](Web-API-PaymentResponse-complete--a3e1d6514c.md)
  - : Notifies the user agent that the user interaction is over. This causes any remaining user interface to be closed. This method should only be called after the Promise returned by the [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method.
- [PaymentResponse.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/toJSON)
  - : Returns a JSON-serializable plain object representing the `PaymentResponse` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Events

Listen to this event using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`payerdetailchange`](Web-API-PaymentResponse-payerdetailchange_event--5d7d186283.md)
  - : Fired during a retry when the user makes changes to their personal information while filling out a payment request form. Allows the developer to revalidate any requested user data (e.g., the phone number or the email address) if it changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse)
