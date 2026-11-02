---
title: MDN — PublicKeyCredential
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 160e89808e3748f856ade130e7f8382785d5559202bd9fd2855479a2c885519a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 440
---

# MDN — PublicKeyCredential

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) · [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) · [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PublicKeyCredential`

## Reference text

*[secure context required]*

The **`PublicKeyCredential`** interface provides information about a public key / private key pair, which is a credential for logging in to a service using an un-phishable and data-breach resistant asymmetric key pair instead of a password. It inherits from [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential), and is part of the [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md) extension to the [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential)

> [!NOTE]
> This API is restricted to top-level contexts. Use from within an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element will not have any effect.

## Instance properties

- [PublicKeyCredential.authenticatorAttachment](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/authenticatorAttachment) *[read-only]*
  - : A string that indicates the mechanism by which the WebAuthn implementation is attached to the authenticator at the time the associated [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) or [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call completes.

- [PublicKeyCredential.id](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/id) *[read-only]*
  - : Inherited from [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential) and overridden to be the [base64url encoding](../glossary/Glossary-Base64--04edb03913.md) of [PublicKeyCredential.rawId](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/rawId).

- [PublicKeyCredential.rawId](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/rawId) *[read-only]*
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) that holds the globally unique identifier for this `PublicKeyCredential`. This identifier can be used to look up credentials for future calls to [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md).
- [PublicKeyCredential.response](Web-API-PublicKeyCredential-response--14338d1d89.md) *[read-only]*
  - : An instance of an [AuthenticatorResponse](https://developer.mozilla.org/en-US/docs/Web/API/AuthenticatorResponse) object. It is either of type [AuthenticatorAttestationResponse](Web-API-AuthenticatorAttestationResponse--1f88b48cee.md) if the `PublicKeyCredential` was the results of a [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) call, or of type [AuthenticatorAssertionResponse](Web-API-AuthenticatorAssertionResponse--dde83bebc5.md) if the `PublicKeyCredential` was the result of a [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call.
- `PublicKeyCredential.type` *[read-only]*
  - : Inherited from [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential). Always set to `public-key` for `PublicKeyCredential` instances.

## Static methods

- [PublicKeyCredential.getClientCapabilities()](Web-API-PublicKeyCredential-getClientCapabilities_static--d56398d126.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object that can be used to check whether or not particular WebAuthn capabilities and [extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) are supported.
- [PublicKeyCredential.isConditionalMediationAvailable()](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/isConditionalMediationAvailable_static)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to `true` if conditional mediation is available.
- [PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable()](Web-API-PublicKeyCredential-isUserVerifyingPlatformAuthenticatorA--f2288bca78.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to `true` if an authenticator bound to the platform is capable of _verifying_ the user.
- [PublicKeyCredential.parseCreationOptionsFromJSON()](Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md)
  - : Convenience method for deserializing server-sent credential registration data when [registering a user with credentials](Web-API-Web_Authentication_API--e5a825c82d.md).
- [PublicKeyCredential.parseRequestOptionsFromJSON()](Web-API-PublicKeyCredential-parseRequestOptionsFromJSON_static--24d11e7853.md)
  - : Convenience method for deserializing server-sent credential request data when [authenticating a (registered) user](Web-API-Web_Authentication_API--e5a825c82d.md).
- [PublicKeyCredential.signalAllAcceptedCredentials()](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md)
  - : Signals to the authenticator all of the valid [credential IDs](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) that the [relying party](https://en.wikipedia.org/wiki/Relying_party) server still holds for a particular user.
- [PublicKeyCredential.signalCurrentUserDetails()](Web-API-PublicKeyCredential-signalCurrentUserDetails_static--88eb3d7743.md)
  - : Signals to the authenticator that a particular user has updated their user name and/or display name.
- [PublicKeyCredential.signalUnknownCredential()](Web-API-PublicKeyCredential-signalUnknownCredential_static--90dc672d36.md)
  - : Signals to the authenticator that a [credential ID](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) was not recognized by the [relying party](https://en.wikipedia.org/wiki/Relying_party) server, for example because it was deleted.

## Instance methods

- [PublicKeyCredential.getClientExtensionResults()](Web-API-PublicKeyCredential-getClientExtensionResults--b400c0951d.md)
  - : If any extensions were requested, this method will return the results of processing those extensions.
- [PublicKeyCredential.toJSON()](Web-API-PublicKeyCredential-toJSON--7d61c5da5d.md)
  - : Returns a JSON-serializable plain object representing the `PublicKeyCredential` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Creating a new instance of PublicKeyCredential

Here, we use [navigator.credentials.create()](Web-API-CredentialsContainer-create--c385dff349.md) to generate a new credential.

```js
const createCredentialOptions = {
  publicKey: {
    challenge: new Uint8Array([
      21, 31, 105 /* 29 more random bytes generated by the server */,
    ]),
    rp: {
      name: "Example CORP",
      id: "login.example.com",
    },
    user: {
      id: new Uint8Array(16),
      name: "canand@example.com",
      displayName: "Carina Anand",
    },
    pubKeyCredParams: [
      {
        type: "public-key",
        alg: -7,
      },
    ],
  },
};

navigator.credentials
  .create(createCredentialOptions)
  .then((newCredentialInfo) => {
    const response = newCredentialInfo.response;
    const clientExtensionsResults =
      newCredentialInfo.getClientExtensionResults();
  })
  .catch((err) => {
    console.error(err);
  });
```

### Getting an existing instance of PublicKeyCredential

Here, we fetch an existing credential from an authenticator, using [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md).

```js
const requestCredentialOptions = {
  publicKey: {
    challenge: new Uint8Array([/* bytes sent from the server */]),
  },
};

navigator.credentials
  .get(requestCredentialOptions)
  .then((credentialInfoAssertion) => {
    // send assertion response back to the server
    // to proceed with the control of the credential
  })
  .catch((err) => {
    console.error(err);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential)

## See also

- The parent interface [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential)
