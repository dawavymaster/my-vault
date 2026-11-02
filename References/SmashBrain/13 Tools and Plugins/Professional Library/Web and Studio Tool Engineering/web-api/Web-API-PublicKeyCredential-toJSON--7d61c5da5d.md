---
title: 'MDN — PublicKeyCredential: toJSON() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 59ddcf0ff02008126cc418b66ff46a4a78e8744c9ddcd2fbbb6f02cbf85bc8a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
---

# MDN — PublicKeyCredential: toJSON() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PublicKeyCredential.toJSON`

## Reference text

*[secure context required]*

The **`toJSON()`** method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface returns a [JSON type representation](https://developer.mozilla.org/en-US/docs/Glossary/JSON%20type%20representation) of a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md).

The properties of the returned object depend on whether the credential is returned by [`navigator.credentials.create()`](Web-API-CredentialsContainer-create--c385dff349.md) when [creating a key pair and registering a user](Web-API-Web_Authentication_API--e5a825c82d.md), or [`navigator.credentials.get()`](Web-API-CredentialsContainer-get--4a6d3e5087.md) when [authenticating a user](Web-API-Web_Authentication_API--e5a825c82d.md).

This method is automatically invoked when web app code calls [`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) to serialize a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) so that it can be sent to relying party server when registering or authenticating a user.
It not intended to be called directly in web app code.

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A [JSON type representation](https://developer.mozilla.org/en-US/docs/Glossary/JSON%20type%20representation) of a [`PublicKeyCredential`](Web-API-PublicKeyCredential--b88ec69619.md) object.

The included properties depend on whether the credential was returned by [`navigator.credentials.create()`](Web-API-CredentialsContainer-create--c385dff349.md) on registration, or [`navigator.credentials.get()`](Web-API-CredentialsContainer-get--4a6d3e5087.md) when authenticating a user.
The values and types of included properties are the same as for [`PublicKeyCredential`](Web-API-PublicKeyCredential--b88ec69619.md), with the exception that [base64url](../glossary/Glossary-Base64--04edb03913.md)-encoded strings are used in place of buffer properties.

The object properties are:

- `id`
  - : The value returned by [PublicKeyCredential.id](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/id).
- `rawId`
  - : A [base64url](../glossary/Glossary-Base64--04edb03913.md)-encoded version of [PublicKeyCredential.rawId](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/rawId).
- `authenticatorAttachment` *[optional]*
  - : The value returned by [PublicKeyCredential.authenticatorAttachment](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/authenticatorAttachment).
- `type`
  - : The string `"public-key"`.
- `clientExtensionResults`
  - : An array containing [base64url](../glossary/Glossary-Base64--04edb03913.md)-encoded versions of the values returned by [PublicKeyCredential.getClientExtensionResults()](Web-API-PublicKeyCredential-getClientExtensionResults--b400c0951d.md).
- `response`
  - : The response property object depends on whether the credentials are returned following a registration or authentication operation.
    - When registering a new user `response` will be a JSON-type representation of [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) where buffer values have been [base64url](../glossary/Glossary-Base64--04edb03913.md) encoded.

    - When authenticating a user the returned value will be a JSON-type representation version of [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) where buffer values have been [base64url](../glossary/Glossary-Base64--04edb03913.md) encoded.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.

## Examples

When registering a new user, a relying party server will supply information about the expected credentials to the web app.
The web app calls [`navigator.credentials.create()`](Web-API-CredentialsContainer-create--c385dff349.md) with the received information (`createCredentialOptions` below), which returns a promise that fulfills with the new credential (a [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md)).

```js
const newCredentialInfo = await navigator.credentials.create({
  createCredentialOptions,
});
```

The web app then serializes the returned credential using `JSON.stringify()` (which in turn calls `toJSON()`) and posts it back to the server.

```js
const registrationURL = "https://example.com/registration";
const apiRegOptsResp = await fetch(registrationURL, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(newCredentialInfo), // Calls newCredentialInfo.toJSON
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/toJSON)

## See also

- [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)
- [PublicKeyCredential.parseCreationOptionsFromJSON()](Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md)
- [PublicKeyCredential.parseRequestOptionsFromJSON()](Web-API-PublicKeyCredential-parseRequestOptionsFromJSON_static--24d11e7853.md)
