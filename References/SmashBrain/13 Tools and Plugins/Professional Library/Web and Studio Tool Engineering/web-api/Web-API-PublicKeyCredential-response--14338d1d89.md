---
title: 'MDN — PublicKeyCredential: response property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/response
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38220098cb78c0eb7cd6717c6bc94e11bd2e31bff8ef092d618e7d0b1c917990
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — PublicKeyCredential: response property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [AuthenticatorResponse: clientDataJSON property](Web-API-AuthenticatorResponse-clientDataJSON--18d4a646cc.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/response) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/response/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/response/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PublicKeyCredential.response`

## Reference text

*[secure context required]*

The **`response`** read-only property of the
[PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface is an [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse)
object which is sent from the authenticator to the user agent for the creation/fetching
of credentials. The information contained in this response will be used by the relying
party's server to verify the demand is legitimate.

An `AuthenticatorResponse` is either:

- an [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) (when the
  `PublicKeyCredential` is created via
  [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md))
- an [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) (when the
  `PublicKeyCredential` is obtained via
  [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md)).

In order to validate the _creation_ of credentials, a relying party's server
needs both:

- this response
- the extensions of the client (given by
  [PublicKeyCredential.getClientExtensionResults()](Web-API-PublicKeyCredential-getClientExtensionResults--b400c0951d.md)) to validate the
  demand.

> [!NOTE]
> When validating the fetching of existing credentials, the
> whole `PublicKeyCredential` object and the client extensions are necessary
> for the relying party's server.

> [!NOTE]
> This property may only be used in top-level contexts and will
> not be available in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) for example.

## Value

An [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse) object containing the data a relying party's
script will receive and which should be sent to the relying party's server in order to
validate the demand for creation or fetching. This object contains data from the client
([AuthenticatorResponse/clientDataJSON](Web-API-AuthenticatorResponse-clientDataJSON--18d4a646cc.md)) and from the authenticator.

## Examples

```js
const options = {
  challenge: new Uint8Array(16) /* from the server */,
  rp: {
    name: "Example CORP",
    id: "login.example.com",
  },
  user: {
    id: new Uint8Array(16) /* from the server */,
    name: "canand@example.com",
    displayName: "Carina Anand",
  },
  pubKeyCredParams: [
    {
      type: "public-key",
      alg: -7,
    },
  ],
};

navigator.credentials
  .create({ publicKey: options })
  .then((pubKeyCredential) => {
    const response = pubKeyCredential.response;
    const clientExtResults = pubKeyCredential.getClientExtensionResults();
    // Send response and client extensions to the server so that it can validate
    // and create credentials
  })
  .catch((err) => {
    // Deal with any error
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/response)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/response)
