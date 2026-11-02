---
title: MDN — AuthenticatorAssertionResponse
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c89620dbdd44ad7172215fa20924150954afb38415cb701b758b1f3708515de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
---

# MDN — AuthenticatorAssertionResponse

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAssertionResponse: userHandle property](Web-API-AuthenticatorAssertionResponse-userHandle--5630b6998e.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [AuthenticatorResponse: clientDataJSON property](Web-API-AuthenticatorResponse-clientDataJSON--18d4a646cc.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorassertionresponse/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorassertionresponse/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AuthenticatorAssertionResponse`

## Reference text

*[secure context required]*

The **`AuthenticatorAssertionResponse`** interface of the [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md) contains a [digital signature](https://developer.mozilla.org/en-US/docs/Glossary/Signature/Security) from the private key of a particular WebAuthn credential. The relying party's server can verify this signature to authenticate a user, for example when they sign in.

An `AuthenticatorAssertionResponse` object instance is available in the [response](Web-API-PublicKeyCredential-response--14338d1d89.md) property of a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) object returned by a successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call.

This interface inherits from [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse)

> [!NOTE]
> This interface is restricted to top-level contexts. Use from within an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element will not have any effect.

## Instance properties

_Also inherits properties from its parent, [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse)._

- [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData) *[read-only]*
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing information from the authenticator such as the Relying Party ID Hash (rpIdHash), a signature counter, test of user presence and user verification flags, and any extensions processed by the authenticator.
- [AuthenticatorResponse.clientDataJSON](Web-API-AuthenticatorResponse-clientDataJSON--18d4a646cc.md) *[read-only]*
  - : Contains the JSON-compatible serialization of the data passed from the browser to the authenticator in order to authenticate with this credential — i.e., when [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) is called with a `publicKey` option. This data contains some information from the options passed into the `get()` call, and some information controlled by the browser.
- [AuthenticatorAssertionResponse.signature](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/signature) *[read-only]*
  - : An assertion signature over [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData) and [AuthenticatorResponse.clientDataJSON](Web-API-AuthenticatorResponse-clientDataJSON--18d4a646cc.md). The assertion signature is created with the private key of the key pair that was created during the originating [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) call and verified using the public key of that same key pair.
- [AuthenticatorAssertionResponse.userHandle](Web-API-AuthenticatorAssertionResponse-userHandle--5630b6998e.md) *[read-only]*
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing an opaque user identifier, specified as `user.id` in the options passed to the originating [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) call.

## Instance methods

None.

## Examples

See [Retrieving a public key credential](Web-API-CredentialsContainer-get--4a6d3e5087.md) for a detailed example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse)

## See also

- [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md): the interface for the type of response given when creating a new credential
- [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse): the parent interface
