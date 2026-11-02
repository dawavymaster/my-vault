---
title: 'MDN — PaymentRequestEvent: modifiers property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/modifiers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ec8fbc8de6c18b519084ba5df4d38489f07ee94ca93228e29dd92b2f8f0e7aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
upstream_status:
- experimental
---

# MDN — PaymentRequestEvent: modifiers property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/modifiers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/modifiers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/modifiers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PaymentRequestEvent.modifiers`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/modifiers)*[worker availability: see upstream page]*

The **`modifiers`** read-only property of the
[PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) interface returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of `PaymentDetailsModifier` objects containing modifiers for payment details.

## Value

An array of objects containing modifiers for payment details. These objects contain the following properties:

- `supportedMethods`
  - : A payment method identifier. The members of the object only apply to the payment if the user selects this payment method.
- `total`
  - : A `PaymentItem` object containing the following properties:
    - `label`
      - : A string containing a human-readable description of the item, which may be displayed to the user.
    - `amount`
      - : A `PaymentCurrencyAmount` object (see [`total` > Value](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/total#value)).
    - `pending`
      - : A boolean. When set to true it means that the `amount` member is not final. This is commonly used to show items such as shipping or tax amounts that depend upon selection of shipping address or shipping option.
- `additionalDisplayItems`
  - : An array of `PaymentItem` objects providing additional display items to be included in the payment details. This member is commonly used to add a discount or surcharge line item indicating the reason for the different total amount for the selected payment method that the user agent MAY display.
- `data`
  - : An object that provides optional information that might be needed by the supported payment methods. If supplied, it will be JSON-serialized.

## Examples

```js
self.addEventListener("paymentrequest", (e) => {
  console.log(e.modifiers);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/modifiers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/modifiers)

## See also

- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
