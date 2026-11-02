---
title: 'MDN — PaymentManager: enableDelegations() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager/enableDelegations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cad64bf52566e4b2cd9ffc0791f0233e672ad391c1ca1a9a31bcd45704d93521
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
upstream_status:
- experimental
---

# MDN — PaymentManager: enableDelegations() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest: PaymentRequest() constructor](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager/enableDelegations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmanager/enabledelegations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmanager/enabledelegations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaymentManager.enableDelegations`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager/enableDelegations)*[secure context required]*

The **`enableDelegations()`** method of the [PaymentManager](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager) interface delegates responsibility for providing various parts of the required payment information to the payment app rather than collecting it from the browser (for example, via autofill).

For example, if the `requestShipping` option is set to `true` in the options object when invoking the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor, a shipping address will be returned.

- If `enableDelegations()` was used to delegate `shippingAddress`, that address will come from the payment app.
- If not, it will come from the browser autofill.

## Syntax

```js-nolint
enableDelegations(delegations)
```

### Parameters

- `delegations` *[optional]*
  - : An array containing one or more enumerated values that specify the payment information you want to delegate to the payment app. Possible values can be:
    - `payerEmail`
      - : The payment app will provide the payer's email whenever it is needed.
    - `payerName`
      - : The payment app will provide the payer's name whenever it is needed.
    - `payerPhone`
      - : The payment app will provide the payer's phone number whenever it is needed.
    - `shippingAddress`
      - : The payment app will provide the shipping address whenever it is needed.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a value of `undefined`.

## Examples

```js
navigator.serviceWorker.register("serviceworker.js").then((registration) => {
  registration.paymentManager.userHint = "Card number should be 16 digits";

  registration.paymentManager
    .enableDelegations(["shippingAddress", "payerName"])
    .then(() => {
      // …
    });

  // …
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager/enableDelegations)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager/enableDelegations)

## See also

- [Web-based Payment Handler API](https://developer.mozilla.org/en-US/docs/Web/API/Web-based%20Payment%20Handler%20API)
- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
