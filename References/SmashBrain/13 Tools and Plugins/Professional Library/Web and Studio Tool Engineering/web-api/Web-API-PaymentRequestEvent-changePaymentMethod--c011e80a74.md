---
title: 'MDN — PaymentRequestEvent: changePaymentMethod() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/changePaymentMethod
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dbef0a41973e03006c75cbe8ffb6c071a026e07866ecf165b788e9e2d039976f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
upstream_status:
- experimental
---

# MDN — PaymentRequestEvent: changePaymentMethod() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) · [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) · [PaymentRequestEvent: modifiers property](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/changePaymentMethod) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/changepaymentmethod/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/changepaymentmethod/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaymentRequestEvent.changePaymentMethod`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/changePaymentMethod)*[worker availability: see upstream page]*

The **`changePaymentMethod()`** method of the [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) interface is used by the payment handler to get an updated total, given such payment method details as the billing address.

When this method is invoked, a [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) is fired.

## Syntax

```js-nolint
changePaymentMethod(methodName)
changePaymentMethod(methodName, methodDetails)
```

### Parameters

- `methodName`
  - : The name of the payment method to be used.
- `methodDetails` *[optional]*
  - : An object containing method-specific details that are being updated.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a `PaymentRequestDetailsUpdate` object. This object contains the following properties:

- `error`
  - : A string that explains why the user-selected payment method cannot be used.
- `total`
  - : An updated total based on the changed payment method. The total can change, for example, because the billing address of the payment method selected by the user changes the applicable sales tax.
- `modifiers`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of `PaymentDetailsModifier` objects, whose properties are described in [PaymentRequestEvent.modifiers](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md).

- `paymentMethodErrors`
  - : An object containing validation errors for the payment method, if any.

## Examples

The following shows a trivial code snippet that could be used in a service worker to send a payment method change notification to the main payment handler window. For a complete test example, see [Payment handler for testing payment method change event](https://rsolomakhin.github.io/pr/apps/pmc/).

```js
function notifyPaymentMethodChanged(e) {
  e.changePaymentMethod("someMethod")
    .then((paymentMethodChangeResponse) => {
      paymentHandlerWindow.postMessage(paymentMethodChangeResponse);
    })
    .catch((error) => {
      sendMessage({ error: error.message });
    });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/changePaymentMethod)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/changePaymentMethod)

## See also

- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
