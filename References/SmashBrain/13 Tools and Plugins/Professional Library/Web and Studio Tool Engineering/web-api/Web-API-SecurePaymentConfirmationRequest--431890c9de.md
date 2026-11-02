---
title: MDN — SecurePaymentConfirmationRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SecurePaymentConfirmationRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dcf9dd54d0838e82c5a5fbac4f7f35b22a2749fe3de6cf5f553df75182ef05f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 493
---

# MDN — SecurePaymentConfirmationRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAttestationResponse: attestationObject property](Web-API-AuthenticatorAttestationResponse-attestationObject--16ff58a655.md) · [PaymentRequest: PaymentRequest() constructor](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) · [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) · [Using Secure Payment Confirmation](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md) · [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) · [Content negotiation](../web-http/Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SecurePaymentConfirmationRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securepaymentconfirmationrequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securepaymentconfirmationrequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/secure-payment-confirmation/#sctn-securepaymentconfirmationrequest-dictionary`

## Reference text

The **`SecurePaymentConfirmationRequest`** dictionary describes input to the [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) when used to authenticate a user during an e-commerce transaction [using SPC with Payment Request API](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md).

An instance of this dictionary must be passed into the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor as the value of the [`data`](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) field corresponding to a [`supportedMethods`](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) value of `"secure-payment-confirmation"`.

## Instance properties

- `challenge`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) provided by the relying party's server and used as a [cryptographic challenge](https://en.wikipedia.org/wiki/Challenge%E2%80%93response_authentication). This value will be signed by the authenticator and the signature will be sent back as part of [AuthenticatorAttestationResponse.attestationObject](Web-API-AuthenticatorAttestationResponse-attestationObject--16ff58a655.md). This helps prevent replay attacks.
- `credentialIds`
  - : A list of [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). These [Credential IDs](https://w3c.github.io/webauthn/#credential-id) represent Web Authentication credentials that have been registered with the relying party for authenticating during a payment with the associated `instrument`.
- `extensions` *[optional]*
  - : Any [WebAuthn extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) that should be used for the passed credential(s). The caller does not need to specify the [`payment` extension](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md); this is added automatically.
- `instrument`
  - : The description of the instrument name and icon to display during registration and to be signed along with the transaction details. This is an object with the following properties:
    - `displayName`
      - : A string containing the payment instrument's name, which will be displayed to the user.
    - `icon`
      - : A string containing the URL of the payment instrument's icon.
    - `iconMustBeShown` *[optional]*
      - : A boolean value indicating whether the icon must be successfully fetched and shown for the request to succeed. Defaults to `true`.
- `locale` *[optional]*
  - : An optional list of well-formed [BCP 47 language tags](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), in descending order of priority, that identify the local preferences of the website. That is, this represents a language priority list [RFC Matching of Language Tags](https://www.rfc-editor.org/rfc/rfcMatching of Language Tags.html), which the user agent can use to perform [language negotiation](../web-http/Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) and locale-affected formatting with the caller.
    > [!NOTE]
    > The locale is distinct from language or direction metadata associated with specific input members, in that it represents the caller's requested localized experience rather than assertion about a specific string value. See [SPC internationalization Considerations](https://w3c.github.io/secure-payment-confirmation/#sctn-i18n-considerations) for more discussion.
- `payeeName` *[optional]*
  - : A string that serves as the display name of the payee that this SPC call is for (e.g., the merchant). Optional, may be provided alongside or instead of `payeeOrigin`.
- `payeeOrigin` *[optional]*
  - : A string that is the origin of the payee that this SPC call is for (e.g., the merchant). Optional, may be provided alongside or instead of `payeeName`.
- `rpId`
  - : A string that specifies the relying party's identifier (for example "login.example.org").
- `showOptOut` *[optional]*
  - : A boolean indicating whether the user should be given a chance to opt-out during the [transaction dialog UX](Web-API-Payment_Request_API-Using_secure_payment_confirmation--40a5ae8bca.md). Defaults to `false`.
- `timeout` *[optional]*
  - : The number of milliseconds before the request to sign the transaction details times out. At most 1 hour.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurePaymentConfirmationRequest)
