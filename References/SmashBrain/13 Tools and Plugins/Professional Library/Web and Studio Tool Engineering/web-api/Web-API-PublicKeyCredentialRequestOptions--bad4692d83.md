---
title: MDN — PublicKeyCredentialRequestOptions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredentialRequestOptions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 474ba2774f6faf003c5e59ea20cfe637c8da1f36bd753d74d20d5a360f18ffcb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 818
---

# MDN — PublicKeyCredentialRequestOptions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAttestationResponse: getTransports() method](Web-API-AuthenticatorAttestationResponse-getTransports--b967ec337d.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: response property](Web-API-PublicKeyCredential-response--14338d1d89.md) · [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md) · [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredentialRequestOptions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredentialrequestoptions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredentialrequestoptions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CredentialsContainer.get.publicKey_option`
- spec-urls: `https://w3c.github.io/webauthn/#dictdef-publickeycredentialrequestoptions`

## Reference text

*[secure context required]*

The **`PublicKeyCredentialRequestOptions`** dictionary represents the object passed to [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) as the value of the `publicKey` option.

It is used to request a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) provided by an [authenticator](https://developer.mozilla.org/en-US/docs/Glossary/authenticator) that supports the [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md).

## Instance properties

- `allowCredentials` *[optional]*
  - : An array of objects used to restrict the list of acceptable credentials. An empty array indicates that any credential is acceptable.

    Each object in the array will contain the following properties:
    - `id`
      - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) representing the ID of the public key credential to retrieve. This value is mirrored by the [rawId](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/rawId) property of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object returned by a successful `get()` call.

    - `transports` *[optional]*
      - : An array of strings providing hints as to the methods the client could use to communicate with the relevant authenticator of the public key credential to retrieve. Possible transports are: `"ble"`, `"hybrid"`, `"internal"`, `"nfc"`, and `"usb"`.

        > [!NOTE]
        > This value is mirrored by the return value of the [PublicKeyCredential.response.getTransports()](Web-API-AuthenticatorAttestationResponse-getTransports--b967ec337d.md) method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object returned by the `create()` call that originally created the credential.
        > At that point, it should be stored by the app for later use.

    - `type`
      - : A string defining the type of the public key credential to retrieve. This can currently take a single value, `"public-key"`, but more values may be added in the future. This value is mirrored by the [type](https://developer.mozilla.org/en-US/docs/Web/API/Credential/type) property of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object returned by a successful `get()` call.

    This value defaults to an empty array.

- `challenge`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) originating from the relying party's server and used as a [cryptographic challenge](https://en.wikipedia.org/wiki/Challenge%E2%80%93response_authentication). This value will be signed by the authenticator and the signature will be sent back as part of the [AuthenticatorAssertionResponse.signature](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/signature) (available in the [response](Web-API-PublicKeyCredential-response--14338d1d89.md) property of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object returned by a successful `get()` call).

- `extensions` *[optional]*
  - : An object containing properties representing the input values for any requested extensions. These extensions are used to specific additional processing by the client or authenticator during the authentication process. Examples include dealing with legacy FIDO API credentials, and evaluating outputs from a pseudo-random function (PRF) associated with a credential.

    Extensions are optional and different browsers may recognize different extensions. Processing extensions is always optional for the client: if a browser does not recognize a given extension, it will just ignore it. For information on using extensions, and which ones are supported by which browsers, see [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md).

- `hints` *[optional]* *[experimental]*
  - : An array of strings providing hints as to what UI the browser should provide for the user to authenticate with an existing public key credential.

    The strings can be any of the following:
    - `"security-key"`
      - : The UI should recommend requesting the credential from a separate physical security key (such as a YubiKey).
    - `"client-device"`
      - : The UI should recommend requesting the credential from an authenticator available on the same device they are using to access the RP client.
    - `"hybrid"`
      - : The UI should recommend requesting the credential from a general-purpose authenticator, such as a smartphone-based authenticator app. This favors using a cross-device approach to handling authentication, relying on a combination of laptop and smartphone, for example.

    When multiple strings are included in the array, their order denotes the order of preference, from high to low. Supporting browsers that respect the hints should use the first one that they understand.

    Specified `hints` may contradict hints provided in the [`transports`](#transports) option. When the provided `hints` contradict this option, the `hints` take precedence. `hints` may also be ignored by the browser under specific circumstances, for example if a hinted authenticator type is not usable on the user's device.

    For some specific code and UI examples, see [Introducing hints, Related Origin Requests and JSON serialization for WebAuthn in Chrome](https://developer.chrome.com/blog/passkeys-updates-chrome-129#hints).

- `rpId` *[optional]*
  - : A string that specifies the relying party's identifier (for example `"login.example.org"`). For security purposes:
    - The browser verifies that `rpId` matches the relying party's origin or is a domain suffix of the relying party's origin (for example, `example.org`).
    - The authenticator verifies that `rpId` matches the `rpId` of the credential used for the authentication ceremony.

    This value defaults to the current origin's domain.

- `timeout` *[optional]*
  - : A numerical hint, in milliseconds, indicating the time the relying party is willing to wait for the retrieval operation to complete. This hint may be overridden by the browser.

- `userVerification` *[optional]*
  - : A string specifying the relying party's requirements for user verification of the authentication process. This verification is initiated by the authenticator, which will request the user to provide an available factor (for example a PIN or a biometric input of some kind).

    The value can be one of the following:
    - `"required"`
      - : The relying party requires user verification, and the operation will fail if it does not occur.
    - `"preferred"`
      - : The relying party prefers user verification if possible, but the operation will not fail if it does not occur.
    - `"discouraged"`
      - : The relying party does not want user verification, in the interests of making user interaction as smooth as possible.

    This value defaults to `"preferred"`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredentialRequestOptions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredentialRequestOptions)
