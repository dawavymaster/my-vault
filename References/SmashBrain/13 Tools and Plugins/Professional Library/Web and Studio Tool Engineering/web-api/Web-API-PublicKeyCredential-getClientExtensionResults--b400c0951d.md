---
title: 'MDN — PublicKeyCredential: getClientExtensionResults() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientExtensionResults
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d50017495d7632ec4e6a0b93827325098312a09522874dc10d240a38e8fa1df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — PublicKeyCredential: getClientExtensionResults() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [Authenticator data](Web-API-Web_Authentication_API-Authenticator_data--34975a4abb.md) · [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientExtensionResults) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/getclientextensionresults/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/getclientextensionresults/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PublicKeyCredential.getClientExtensionResults`

## Reference text

*[secure context required]*

The **`getClientExtensionResults()`** method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface returns an object mapping the identifiers of extensions requested during credential creation or authentication, and their results after processing by the user agent.

During the creation or fetching of a `PublicKeyCredential` (via [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) and [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) respectively), it is possible to request "custom" processing by the client for different extensions, specified in the `publicKey` option's `extensions` property. You can find more information about requesting the different extensions in [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md).

> [!NOTE]
> `getClientExtensionResults()` only returns the results from extensions processed by the user agent (client). The results from extensions processed by the authenticator can be found in the [authenticator data](Web-API-Web_Authentication_API-Authenticator_data--34975a4abb.md) available in [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData).

## Syntax

```js-nolint
getClientExtensionResults()
```

### Parameters

None.

### Return value

An object with each entry being an extensions' identifier string as the key, and the output from the processing of the extension by the client as the value.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.

## Examples

```js
const publicKey = {
  // Here are the extension "inputs"
  extensions: {
    appid: "https://accounts.example.com",
  },
  allowCredentials: {
    id: "fgrt46jfgd...",
    transports: ["usb", "nfc"],
    type: "public-key",
  },
  challenge: new Uint8Array(16) /* from the server */,
};

navigator.credentials
  .get({ publicKey })
  .then((publicKeyCred) => {
    const myResults = publicKeyCred.getClientExtensionResults();
    // myResults will contain the output of processing the "appid" extension
  })
  .catch((err) => {
    console.error(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientExtensionResults)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientExtensionResults)

> [!NOTE]
> Extensions are optional and different browsers may recognize different extensions. Processing extensions is always optional for the client: if a browser does not recognize a given extension, it will just ignore it. For information on which extensions are supported by which browsers, see [Web Authentication extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md).

## See also

- [The list of the currently defined extensions](https://w3c.github.io/webauthn/#sctn-defined-extensions)
- [AuthenticatorAssertionResponse.authenticatorData](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorAssertionResponse/authenticatorData) which contains the
  result of the authenticator's extensions processing
