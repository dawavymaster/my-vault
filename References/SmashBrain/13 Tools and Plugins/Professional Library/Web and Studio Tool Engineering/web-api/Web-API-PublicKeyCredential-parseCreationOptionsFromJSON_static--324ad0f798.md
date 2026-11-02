---
title: 'MDN — PublicKeyCredential: parseCreationOptionsFromJSON() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseCreationOptionsFromJSON_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a42720ea821441c53f5080b604f77217b5df8119fa7105ea90fd1a3999267dc4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — PublicKeyCredential: parseCreationOptionsFromJSON() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: parseRequestOptionsFromJSON() static method](Web-API-PublicKeyCredential-parseRequestOptionsFromJSON_static--24d11e7853.md) · [PublicKeyCredential: toJSON() method](Web-API-PublicKeyCredential-toJSON--7d61c5da5d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseCreationOptionsFromJSON_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/parsecreationoptionsfromjson_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/parsecreationoptionsfromjson_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PublicKeyCredential.parseCreationOptionsFromJSON_static`

## Reference text

*[secure context required]*

The **`parseCreationOptionsFromJSON()`** static method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface creates a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object from a JSON representation of its properties.

The method is a convenience function for converting credential options information provided by a relying party server to the form that a web app can use to [create a credential](Web-API-Web_Authentication_API--e5a825c82d.md).

## Syntax

```js-nolint
PublicKeyCredential.parseCreationOptionsFromJSON(options)
```

### Parameters

- `options`
  - : An object with the same structure as a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md), but with [base64url](../glossary/Glossary-Base64--04edb03913.md)-encoded strings used in place of buffer properties.

### Return value

A [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object.

### Exceptions

- `EncodingError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown the `options` object cannot be converted into a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.

## Description

The Web Authentication process for [creating a key pair and registering a user](Web-API-Web_Authentication_API--e5a825c82d.md) involves a relying party server sending the web app information needed to create a credential, including details about the user identity, the relying party, and a "challenge".
The web app passes this information to an authenticator to create the credential, by calling [`navigator.credentials.create()`](Web-API-CredentialsContainer-create--c385dff349.md) with a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object as an argument.

The specification does not define how the information needed for creating a credential is sent.
A convenient approach is for the server to encapsulate the information in a [JSON type representation](https://developer.mozilla.org/en-US/docs/Glossary/JSON%20type%20representation) of the [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object that mirrors its structure but encodes buffer properties such as the `challenge` and `user.id` as [base64url](../glossary/Glossary-Base64--04edb03913.md) strings.
This object can be serialized to a [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) string, sent to the web app and deserialized, and then converted to a [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) object using **`parseCreationOptionsFromJSON()`**.

## Examples

When registering a new user, a relying party server will supply information about the expected credentials to the web app.
The code below defines this information in the form described in the [`options` parameter](#options) above (taken from the ["getting an AuthenticatorAttestationResponse"](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse#getting_an_authenticatorattestationresponse) in `AuthenticatorResponse`):

```js
const createCredentialOptionsJSON = {
  challenge:
    "21, 31, 105, " /* 29 more random bytes generated by the server in this string */,
  rp: {
    name: "Example CORP",
    id: "login.example.com",
  },
  user: {
    id: "16",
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
```

Because this object only uses JSON data types, it can be serialized to JSON using [`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) and sent to the web app.

```js
JSON.stringify(createCredentialOptionsJSON);
```

The web app can deserialize the JSON string back to a `createCredentialOptionsJSON` object (not shown).
The **`parseCreationOptionsFromJSON()`** method is used to convert that object to the form that can be used in `navigator.credentials.create()`:

```js
// Convert options to form used by create()
const createCredentialOptions =
  PublicKeyCredential.parseCreationOptionsFromJSON(
    createCredentialOptionsJSON, // JSON-type representation
  );

navigator.credentials
  .create({ publicKey: createCredentialOptions })
  .then((newCredentialInfo) => {
    // Handle the new credential information here.
  })
  .catch((err) => {
    console.error(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseCreationOptionsFromJSON_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/parseCreationOptionsFromJSON_static)

## See also

- [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)
- [PublicKeyCredential.parseRequestOptionsFromJSON()](Web-API-PublicKeyCredential-parseRequestOptionsFromJSON_static--24d11e7853.md)
- [PublicKeyCredential.toJSON()](Web-API-PublicKeyCredential-toJSON--7d61c5da5d.md)
