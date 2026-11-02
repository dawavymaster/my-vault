---
title: 'MDN — PublicKeyCredential: parseRequestOptionsFromJSON() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseRequestOptionsFromJSON_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d5e03780d08df8706efaf1d8dd783d7c287098914095646ccd91bb3bccccd045
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — PublicKeyCredential: parseRequestOptionsFromJSON() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: parseCreationOptionsFromJSON() static method](Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md) · [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseRequestOptionsFromJSON_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/parserequestoptionsfromjson_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/parserequestoptionsfromjson_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PublicKeyCredential.parseRequestOptionsFromJSON_static`

## Reference text

*[secure context required]*

The **`parseRequestOptionsFromJSON()`** static method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface converts a [JSON type representation](https://developer.mozilla.org/en-US/docs/Glossary/JSON%20type%20representation) into a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance.

The method is a convenience function for converting information provided by a relying server to a web app in order to request an existing credential.

## Syntax

```js-nolint
PublicKeyCredential.parseRequestOptionsFromJSON(options)
```

### Parameters

- `options`
  - : An object with the same structure as a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance, but with [base64url](../glossary/Glossary-Base64--04edb03913.md)-encoded strings used in place of buffer properties.

### Return value

A [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance.

### Exceptions

- `EncodingError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any part of the `options` object cannot be converted into a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.

## Description

The Web Authentication process for [authenticating a (registered) user](Web-API-Web_Authentication_API--e5a825c82d.md) involves a relying party server sending the web app information needed to find an existing credential, including details about the user identity, the relying party, a "challenge", and optionally where to look for the credential: for example on a local built-in authenticator, or on an external one over USB, BLE, and so on.
The web app passes this information to an authenticator to find the credential, by calling [`navigator.credentials.get()`](Web-API-CredentialsContainer-get--4a6d3e5087.md) with an argument that contains the server-supplied data as a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance

The specification does not define how the information needed for requesting a credential is sent.
A convenient approach is for the server to encapsulate the information in a [JSON type representation](https://developer.mozilla.org/en-US/docs/Glossary/JSON%20type%20representation) of a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance, that mirrors its structure but encodes buffer properties such as the `challenge` as [base64url](../glossary/Glossary-Base64--04edb03913.md) strings.
This object can be serialized to a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) string, sent to the web app and deserialized, and then converted to a [PublicKeyCredentialRequestOptions](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) instance using **`parseRequestOptionsFromJSON()`**.

## Examples

When authorizing an already registered user, a relying party server will supply the web app with information about the requested credentials, the relying party, and a challenge.
The code below defines this information in the form described in the [`options` parameter](#options) above:

```js
const requestCredentialOptionsJSON = {
  challenge: new Uint8Array([139, 66, 181, 87, 7, 203 /* … */]),
  rpId: "acme.com",
  allowCredentials: [
    {
      type: "public-key",
      id: new Uint8Array([64, 66, 25, 78, 168, 226, 174 /* … */]),
    },
  ],
  userVerification: "required",
};
```

Because this object only uses JSON data types, it can be serialized to JSON using [`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) and sent to the web app.

```js
JSON.stringify(requestCredentialOptionsJSON);
```

The web app can deserialize the JSON string back to a `requestCredentialOptionsJSON` object (not shown).
The **`parseRequestOptionsFromJSON()`** method is used to convert that object to the form that can be used in `navigator.credentials.get()`:

```js
// Convert options to form used by get()
const publicKey = PublicKeyCredential.parseRequestOptionsFromJSON(
  requestCredentialOptionsJSON, // JSON-type representation
);

navigator.credentials
  .get({ publicKey })
  .then((returnedCredentialInfo) => {
    // Handle the returned credential information here.
  })
  .catch((err) => {
    console.error(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseRequestOptionsFromJSON_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseRequestOptionsFromJSON_static)

## See also

- [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)
- [PublicKeyCredential.parseCreationOptionsFromJSON()](Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md)
