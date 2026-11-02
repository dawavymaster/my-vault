---
title: MDN — PaymentRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ce80edbb7d58140d55fde5367343b2be4d748f50e95b8ca52b6c689c369631c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — PaymentRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest: PaymentRequest() constructor](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) · [PaymentRequest: canMakePayment() method](Web-API-PaymentRequest-canMakePayment--3fc5e3a249.md) · [PaymentRequest: getSecurePaymentConfirmationCapabilities() static method](Web-API-PaymentRequest-getSecurePaymentConfirmationCapabilities_s--bba652f581.md) · [PaymentRequest: paymentmethodchange event](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md) · [PaymentRequest: securePaymentConfirmationAvailability() static method](Web-API-PaymentRequest-securePaymentConfirmationAvailability_stat--5797464d56.md) · [PaymentRequest: show() method](Web-API-PaymentRequest-show--10288ff0d5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PaymentRequest`

## Reference text

*[secure context required]*

The [Payment Request API's](Web-API-Payment_Request_API--129b808d4e.md) **`PaymentRequest`** interface is the primary access point into the API, and lets web content and apps accept payments from the end user on behalf of the operator of the site or the publisher of the app.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest)

## Constructor

- [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md)
  - : Creates a new `PaymentRequest` object.

## Instance properties

- [PaymentRequest.id](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/id) *[read-only]*
  - : A unique identifier for a particular `PaymentRequest`, which can be set via `details.id`. When none is set, it defaults to a UUID.
- [PaymentRequest.shippingAddress](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingAddress) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : If requested via payment options, returns the shipping address chosen by the user for the purposes of calculating shipping. This property is only populated if the constructor is called with the `requestShipping` flag set to true. Additionally, in some browsers, the parts of the address will be redacted for privacy until the user indicates they are ready to complete the transaction (i.e., they hit "Pay").
- [PaymentRequest.shippingOption](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingOption) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns the identifier of the selected shipping option. This property is only populated if the constructor is called with the `requestShipping` flag set to true.
- [PaymentRequest.shippingType](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingType) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns the type of shipping used to fulfill the transaction. This will be one of `shipping`, `delivery`, `pickup`, or `null` if a value was not provided in the constructor.

## Static methods

- [PaymentRequest.getSecurePaymentConfirmationCapabilities()](Web-API-PaymentRequest-getSecurePaymentConfirmationCapabilities_s--bba652f581.md) *[experimental]*
  - : Returns an object indicating which capabilities of the [Secure payment confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) feature are supported by the current browser.
- [PaymentRequest.securePaymentConfirmationAvailability()](Web-API-PaymentRequest-securePaymentConfirmationAvailability_stat--5797464d56.md) *[experimental]*
  - : Indicates whether the Secure payment confirmation feature is available in the current browser.

## Instance methods

- [PaymentRequest.canMakePayment()](Web-API-PaymentRequest-canMakePayment--3fc5e3a249.md)
  - : Indicates whether the `PaymentRequest` object can make a payment before calling `show()`.
- [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md)
  - : Causes the user agent to begin the user interaction for the payment request.
- [PaymentRequest.abort()](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/abort)
  - : Causes the user agent to end the payment request and to remove any user interface that might be shown.

## Events

- [merchantvalidation](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/merchantvalidation_event) *[deprecated]* [Upstream template: non-standard_inline]
  - : With some payment handlers (e.g., Apple Pay), this event handler is called to handle the [merchantvalidation](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/merchantvalidation_event) event, which is dispatched when the user agent requires that the merchant validate that the merchant or vendor requesting payment is legitimate.
- [paymentmethodchange](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md)
  - : With some payment handlers (e.g., Apple Pay), dispatched whenever the user changes payment instrument, like switching from a credit card to a debit card.
- [shippingaddresschange](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingaddresschange_event)*[deprecated]* [Upstream template: Non-standard_Inline]
  - : Dispatched whenever the user changes their shipping address.
- [shippingoptionchange](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/shippingoptionchange_event) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Dispatched whenever the user changes a shipping option.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest)
