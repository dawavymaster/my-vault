---
title: 'MDN — PublicKeyCredential: signalUnknownCredential() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalUnknownCredential_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8542ab2d3fe36d6ccf544dd36d7151a9fb0f1a83da08e2aed1f61caca3701dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 616
---

# MDN — PublicKeyCredential: signalUnknownCredential() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: signalAllAcceptedCredentials() static method](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md) · [PublicKeyCredential: signalCurrentUserDetails() static method](Web-API-PublicKeyCredential-signalCurrentUserDetails_static--88eb3d7743.md) · [PublicKeyCredentialCreationOptions](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalUnknownCredential_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/signalunknowncredential_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/signalunknowncredential_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PublicKeyCredential.signalUnknownCredential_static`

## Reference text

*[secure context required]*

The **`signalUnknownCredential()`** static method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface signals to the authenticator that a [credential ID](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) was not recognized by the [relying party](https://en.wikipedia.org/wiki/Relying_party) (RP) server.

This allows the authenticator to remove credentials that are not allowed by the RP, such as those for deleted accounts, or accounts that were created and stored on the authenticator but not properly updated on the server. Generally the method is called after sign in fails because the account details were not available to the RP. It can be used even when the current user is not authenticated because it does not expose sensitive information.

## Syntax

```js-nolint
signalUnknownCredential(options)
```

### Parameters

- `options`
  - : An object representing the unrecognized credential, which contains the following properties:
    - `credentialId`
      - : A base64url-encoded string representing the [`id` of the credential](Web-API-PublicKeyCredentialRequestOptions--bad4692d83.md) that was unrecognized.
    - `rpId`
      - : A string representing the [`id` of the RP](Web-API-PublicKeyCredentialCreationOptions--03a2c1afce.md) that sent the signal.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

The promise rejects with the following exceptions:

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `credentialId` is not a valid base64url-encoded string.

## Description

It is possible for the information stored in a user's authenticator about a [discoverable credential](Web-API-Web_Authentication_API--e5a825c82d.md) (for example, a [passkey](../web-security/Web-Security-Authentication-Passkeys--6819691f01.md)) to go out sync with the server. This usually occurs when the user deletes a credential from the RP web app without updating the authenticator.

When a user attempts to log in using discoverable credentials, they are presented with a set of credentials from the authenticator to choose from, and the selected credential is returned to the RP web app to log in with. If the user selects a credential that has been deleted from the RP server, it won't be recognized, and the login will fail. This is a confusing experience for users, who expect to only be offered credentials that should succeed.

To mitigate this issue, `signalUnknownCredential()` should be called on the RP web app each time a discoverable credential-based sign-in fails, to inform the authenticator that the credential ID was not recognized.

It is up to the authenticator how to handle this information, but the expectation is that it will delete the relevant credential so that there is no mismatch in the data stored on the authenticator and relying party.

In addition, `signalUnknownCredential()` might also be called if a web app is able to create a discoverable credential on the authenticator but is, for any reason, unable to upload the credential information to the server.

`signalUnknownCredential()` can be called even when the current user is not authenticated because it does not expose sensitive information.

## Examples

### Signaling an unknown credential

In this example, a login attempt is made using discoverable credentials via a [`get()`](Web-API-CredentialsContainer-get--4a6d3e5087.md) call. The credential is returned successfully, and the credential ID and payload are stored in constants.

The payload is sent to the RP server via a [`fetch()`](Web-API-Window-fetch--920006feb5.md) request to log the user in, but the request fails with a [404](../web-http/Web-HTTP-Reference-Status-404--dad6c1ad7e.md) response because the RP doesn't recognize that user (for example because that credential was previously deleted from the RP).

As a result of this, we invoke the `signalUnknownCredential()` method, passing it the `rpId` and credential ID, to inform the authenticator that the credential is unknown to the RP. The authenticator should then delete the credential so it does not cause the same problem again.

```js
const credential = await navigator.credentials.get({
  challenge: new Uint8Array([139, 66, 181, 87, 7, 203 /* … */]),
  rpId: "example.com",
  allowCredentials: [],
  // Empty allowCredentials list means only discoverable
  // credentials are presented to the user
});

// Retrieve base64url-encoded credential ID,
// such as "vI0qOggiE3OT01ZRWBYz5l4MEgU0c7PmAA"
const credID = credential.id;
// Retrieve payload to send to the RP server
const payload = credential.toJSON();

const result = await fetch("/login", {
  // fetch() options, will include the payload in the request body
});

// Detect authentication failure due to lack of the credential
if (result.status === 404) {
  if (PublicKeyCredential.signalUnknownCredential) {
    await PublicKeyCredential.signalUnknownCredential({
      rpId: "example.com",
      credentialId: credID,
    });
  } else {
    // Encourage the user to delete the credential from the authenticator
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalUnknownCredential_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/signalUnknownCredential_static)

## See also

- [PublicKeyCredential.signalAllAcceptedCredentials()](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md)
- [PublicKeyCredential.signalCurrentUserDetails()](Web-API-PublicKeyCredential-signalCurrentUserDetails_static--88eb3d7743.md)
- [Keep passkeys consistent with credentials on your server with the Signal API](https://developer.chrome.com/docs/identity/webauthn-signal-api) on developer.chrome.com (2024)
