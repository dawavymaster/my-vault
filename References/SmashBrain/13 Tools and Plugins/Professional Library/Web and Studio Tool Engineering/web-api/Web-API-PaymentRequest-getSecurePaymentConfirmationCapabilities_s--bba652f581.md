---
title: 'MDN — PaymentRequest: getSecurePaymentConfirmationCapabilities() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/getSecurePaymentConfirmationCapabilities_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0a46b6aeb1bcb1a150106c0a9fc893889757bca0ee2cf22ff75170db0949a00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
upstream_status:
- experimental
---

# MDN — PaymentRequest: getSecurePaymentConfirmationCapabilities() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [Using Secure Payment Confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) · [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/getSecurePaymentConfirmationCapabilities_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/getsecurepaymentconfirmationcapabilities_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/getsecurepaymentconfirmationcapabilities_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PaymentRequest.getSecurePaymentConfirmationCapabilities_static`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/getSecurePaymentConfirmationCapabilities_static)

The **`getSecurePaymentConfirmationCapabilities()`** static method of the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) interface returns an object indicating which capabilities of the [Secure payment confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) feature are supported by the current browser.

## Syntax

```js-nolint
PaymentRequest.getSecurePaymentConfirmationCapabilities()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object where the property names are strings representing secure payment confirmation feature names, and the values are booleans representing whether the feature is available (`true`) or not (`false`).

Known features are as follows:

- `browserBoundKeyHardware`
  - : The Secure Payment Confirmation API is capable of using browser bound keys that are stored in hardware secure elements on the device. A browser-bound key is a public-private key pair that signs over the transaction details in addition to the [WebAuthn](Web-API-Web_Authentication_API--e5a825c82d.md) credential and is tied to a single device by the user agent.

> [!NOTE]
> The browser may choose to omit some or all capabilities from the object regardless if it is supported or not, for example to protect user privacy if abuse of the API is suspected.

## Examples

### Basic usage

```js
async function spcFeatures() {
  const features =
    await PaymentRequest.getSecurePaymentConfirmationCapabilities();
  for (const [key, value] of Object.entries(features)) {
    console.log(`${key}: ${value}`);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/getSecurePaymentConfirmationCapabilities_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/getSecurePaymentConfirmationCapabilities_static)

## See also

- [Using Secure Payment Confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md)
