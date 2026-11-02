---
title: 'MDN — PaymentRequest: securePaymentConfirmationAvailability() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/securePaymentConfirmationAvailability_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6c7af8fafdae0bfac7a066bc8b3d8917c05a481a79c7091c11965ba370eb268
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
upstream_status:
- experimental
---

# MDN — PaymentRequest: securePaymentConfirmationAvailability() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [Using Secure Payment Confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/securePaymentConfirmationAvailability_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/securepaymentconfirmationavailability_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequest/securepaymentconfirmationavailability_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PaymentRequest.securePaymentConfirmationAvailability_static`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/securePaymentConfirmationAvailability_static)

The **`securePaymentConfirmationAvailability()`** static method of the [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) interface indicates whether the [Secure payment confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) (SPC) feature is available.

## Syntax

```js-nolint
securePaymentConfirmationAvailability()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an enumerated value indicating whether SPC is available, and if not, a reason for non-availability.

Possible values are:

- `available`
  - : SPC is available in the calling frame. This doesn't guarantee that an [SPC-compatible credential](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) is available to authenticate against.
- `unavailable-unknown-reason`
  - : SPC is not available in the calling frame, for an unknown reason. The browser may return this result instead of a more specific reason, in order to protect user privacy.
- `unavailable-feature-not-enabled`
  - : SPC is not available in the calling frame because it is not enabled.
- `unavailable-no-permission-policy`
  - : SPC is not available in the calling frame, because it is blocked by a [`payment`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/payment) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- `unavailable-no-user-verifying-platform-authenticator`
  - : SPC is not available in the calling frame, because there is no user-verifying platform authenticator available ([PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable()](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/isUserVerifyingPlatformAuthenticatorAvailable) can also be used to discern this information).

## Examples

```js
async function spcSupport() {
  const support = await PaymentRequest.securePaymentConfirmationAvailability();
  if (support === "available") {
    // Commence SPC payment flow
  } else {
    // Fallback to traditional flows
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/securePaymentConfirmationAvailability_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequest/securePaymentConfirmationAvailability_static)

## See also

- [Using Secure Payment Confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md)
