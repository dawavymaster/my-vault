---
title: 'MDN — PublicKeyCredential: signalCurrentUserDetails() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalCurrentUserDetails_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e9c46bafa2ab8edde9ef8cb8c419d927a019f49a6ca20c1e3c24b5a731bbf5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 459
---

# MDN — PublicKeyCredential: signalCurrentUserDetails() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: signalAllAcceptedCredentials() static method](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md) · [PublicKeyCredential: signalUnknownCredential() static method](Web-API-PublicKeyCredential-signalUnknownCredential_static--90dc672d36.md) · [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) · [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalCurrentUserDetails_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/signalcurrentuserdetails_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/signalcurrentuserdetails_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PublicKeyCredential.signalCurrentUserDetails_static`

## Reference text

*[secure context required]*

The **`signalCurrentUserDetails()`** static method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface signals to the authenticator that a particular user has updated their user name and/or display name on the [relying party](https://en.wikipedia.org/wiki/Relying_party) (RP) server.

This allows the authenticator to update user account details, to make sure they stay in sync with those held by the RP. It should only be used when the current user is authenticated — after sign in, or when they change the metadata associated with their credentials on the RP web app.

## Syntax

```js-nolint
signalCurrentUserDetails(options)
```

### Parameters

- `options`
  - : An object representing the updated user information, which contains the following properties:
    - `displayName`
      - : A string representing the updated user [`displayName`](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md).
    - `name`
      - : A string representing the updated user [`name`](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md).
    - `rpId`
      - : A string representing the [`id` of the RP](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) that sent the signal.
    - `userId`
      - : A base64url-encoded string representing the [`id` of the user](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) the credentials relate to.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

The promise rejects with the following exceptions:

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `credentialId` is not a valid base64url-encoded string.

## Description

It is possible for the information stored in a user's authenticator about a [discoverable credential](Web-API-Web_Authentication_API--e5a825c82d.md) (for example, a [passkey](../web-security/Web-Security-Authentication-Passkeys--6819691f01.md)) to go out sync with the server. This can occur when the user updates their user name or display name on the RP web app without updating the authenticator.

The next time they try to sign in with a discoverable credential, the credential will still be presented to them with the old user name/display name in the relevant UI, which can result in a confusing user experience.

To avoid this issue, `signalCurrentUserDetails()` should be called on the RP web app each time a user updates their user account details or signs in, to tell the authenticator that the user information has been updated. It is up to the authenticator how to handle this information, but the expectation is that it will synchronize its user information with the provided update.

## Examples

### Signaling the current user details

In this example, we invoke the `signalCurrentUserDetail()` method, passing it the details of a credential the user has just edited on the RP. As a result, the authenticator should update its own copy of the credential so that it stays in sync with the RP.

```js
if (PublicKeyCredential.signalCurrentUserDetails) {
  await PublicKeyCredential.signalCurrentUserDetails({
    rpId: "example.com",
    userId: "M2YPl-KGnA8", // base64url-encoded user ID
    name: "a.new.email.address@example.com", // username
    displayName: "Maria Sanchez",
  });
} else {
  // Encourage the user to update their details in the authenticator
}
```

For further code examples, see [Keep passkeys consistent with credentials on your server with the Signal API](https://developer.chrome.com/docs/identity/webauthn-signal-api) on developer.chrome.com (2024).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalCurrentUserDetails_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalCurrentUserDetails_static)

## See also

- [PublicKeyCredential.signalAllAcceptedCredentials()](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md)
- [PublicKeyCredential.signalUnknownCredential()](Web-API-PublicKeyCredential-signalUnknownCredential_static--90dc672d36.md)
- [Keep passkeys consistent with credentials on your server with the Signal API](https://developer.chrome.com/docs/identity/webauthn-signal-api) on developer.chrome.com (2024)
