---
title: 'MDN — AuthenticatorResponse: clientDataJSON property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse/clientDataJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93bd6a666a2a35666b0a8c5bf9d5cfd50ff90fb4d7e5aebadcf684b992663031
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 324
---

# MDN — AuthenticatorResponse: clientDataJSON property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [Working with JSON](../learn_web_development/Learn_web_development-Core-Scripting-JSON--c6c4036b1b.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse/clientDataJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorresponse/clientdatajson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/authenticatorresponse/clientdatajson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AuthenticatorResponse.clientDataJSON`

## Reference text

*[secure context required]*

The **`clientDataJSON`** property of the [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse) interface stores a [JSON](../learn_web_development/Learn_web_development-Core-Scripting-JSON--c6c4036b1b.md) string in an
[ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), representing the client data that was passed to [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) or [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md). This property is only accessed on one of the child objects of `AuthenticatorResponse`, specifically [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) or [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md).

## Value

An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md).

## Instance properties

After the `clientDataJSON` object is converted from an
`ArrayBuffer` to a JavaScript object, it will have the following properties:

- `challenge`
  - : The [base64url](../glossary/Glossary-Base64--04edb03913.md)
    encoded version of the cryptographic challenge sent from the relying party's server.
    The original value are passed as the `challenge` option in
    [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) or
    [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md).

- `crossOrigin` *[optional]*
  - : A boolean. If set to `true`, it means that the calling context is an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) that is not same origin with its ancestor frames.

- `origin`
  - : The fully qualified origin of the relying party which has been given by the
    client/browser to the authenticator. We should expect the _relying party's
    id_ to be a suffix of this value.

- `tokenBinding` *[optional]* *[deprecated]*
  - : An object describing the state of [the token binding protocol](https://datatracker.ietf.org/doc/html/rfc8471) for the communication with the relying party. It has two properties:
    - `status`: A string which is either `"supported"` which
      indicates the client support token binding but did not negotiate with the relying
      party or `"present"` when token binding was used already
    - `id`: A string which is the [base64url](../glossary/Glossary-Base64--04edb03913.md)
      encoding of the token binding ID which was used for the communication.

    Should this property be absent, it would indicate that the client does not support
    token binding.

    > [!NOTE]
    > `tokenBinding` is deprecated as of Level 3 of the spec, but the field is reserved so that it won't be reused for a different purpose.

- `topOrigin` *[optional]*
  - : Contains the fully qualified top-level origin of the relying party. It is set only if it `crossOrigin` is `true`.

- `type`
  - : A string which is either `"webauthn.get"` when an existing credential is
    retrieved or `"webauthn.create"` when a new credential is created.

## Examples

```js
function arrayBufferToStr(buf) {
  return String.fromCharCode.apply(null, new Uint8Array(buf));
}

// pk is a PublicKeyCredential that is the result of a create() or get() Promise
const clientDataStr = arrayBufferToStr(pk.response.clientDataJSON);
const clientDataObj = JSON.parse(clientDataStr);

console.log(clientDataObj.type); // "webauthn.create" or "webauthn.get"
console.log(clientDataObj.challenge); // base64 encoded String containing the original challenge
console.log(clientDataObj.origin); // the window.origin
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse/clientDataJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse/clientDataJSON)
