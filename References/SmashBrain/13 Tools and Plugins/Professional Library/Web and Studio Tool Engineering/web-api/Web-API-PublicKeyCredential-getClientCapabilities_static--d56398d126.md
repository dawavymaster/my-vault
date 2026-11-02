---
title: 'MDN — PublicKeyCredential: getClientCapabilities() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23a9c91fc0749ddc777d6b38aeadda22de8c58d17158731d8c1d5ab4e689586e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 923
---

# MDN — PublicKeyCredential: getClientCapabilities() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AuthenticatorAttestationResponse: getTransports() method](Web-API-AuthenticatorAttestationResponse-getTransports--b967ec337d.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) · [PublicKeyCredential: signalAllAcceptedCredentials() static method](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md) · [PublicKeyCredential: signalCurrentUserDetails() static method](Web-API-PublicKeyCredential-signalCurrentUserDetails_static--88eb3d7743.md) · [PublicKeyCredential: signalUnknownCredential() static method](Web-API-PublicKeyCredential-signalUnknownCredential_static--90dc672d36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/getclientcapabilities_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/publickeycredential/getclientcapabilities_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.PublicKeyCredential.getClientCapabilities_static`

## Reference text

*[secure context required]*

The **`getClientCapabilities()`** static method of the [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object that can be used to check whether or not particular WebAuthn client capabilities and [extensions](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) are supported.

A relying party (RP) can use this information to appropriately customize its sign-in and sign-up user interfaces and workflows.

## Syntax

```js-nolint
PublicKeyCredential.getClientCapabilities()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object where the property names are the client capability strings, and the values are boolean values that indicate whether or not the corresponding capability or extension is supported.

The WebAuthn client capability strings are:

- `"conditionalCreate"`
  - : The client is capable of creating [discoverable credentials](Web-API-Web_Authentication_API--e5a825c82d.md).
- `"conditionalGet"`
  - : The client is capable of [conditional mediation](Web-API-Web_Authentication_API--e5a825c82d.md).
    This capability is equivalent to [`isConditionalMediationAvailable()`](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/isConditionalMediationAvailable_static) resolving to `true`.
- `"hybridTransport"`
  - : The client supports usage of the [hybrid](Web-API-AuthenticatorAttestationResponse-getTransports--b967ec337d.md) transport.
    This means that the client can use authenticators that rely on Bluetooth, NFC, or USB.
- `"passkeyPlatformAuthenticator"`
  - : The client allows usage of a passkey authenticator that supports [multi-factor authentication](https://developer.mozilla.org/en-US/docs/Glossary/multi-factor%20authentication) mechanisms such as a PIN or biometric check.
    The authenticator can be part of the same platform (device) as the client, or connected via a hybrid transport such as Bluetooth or USB.
    The credentials are stored on the authenticator.
    See [Passkeys developer guide for relying parties](https://developers.google.com/identity/passkeys/developer-guides).
- `userVerifyingPlatformAuthenticator`
  - : The client has a platform authenticator (part of the same device) that supports [multi-factor authentication](https://developer.mozilla.org/en-US/docs/Glossary/multi-factor%20authentication) mechanisms, such as a PIN or biometric check.
    The credentials may be stored on either the RP or the authenticator.
- `relatedOrigins`
  - : The client supports [Related Origin Requests](https://web.dev/articles/webauthn-related-origin-requests).
    These clients allow a passkey to be used across multiple sites that have the same origin.
- `signalAllAcceptedCredentials`
  - : The client supports the [`PublicKeyCredential.signalAllAcceptedCredentials()`](Web-API-PublicKeyCredential-signalAllAcceptedCredentials_static--0e58c42739.md) static method.
    If not supported, RP workflows will need to prompt the user to manually delete credentials on the authenticator.
- `signalCurrentUserDetails`
  - : The client supports the [`PublicKeyCredential.signalCurrentUserDetails()`](Web-API-PublicKeyCredential-signalCurrentUserDetails_static--88eb3d7743.md) static method.
    If not supported, RP workflows will need to prompt the user to manually update user details on the authenticator.
- `signalUnknownCredential`
  - : The client supports the [`PublicKeyCredential.signalUnknownCredential()`](Web-API-PublicKeyCredential-signalUnknownCredential_static--90dc672d36.md) static method.
    If not supported, RP workflows will need to prompt the user to manually delete credentials from the authenticator.

The [web extension](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) strings are formatted by prefixing the [extension identifier](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) with the prefix `extension:`.
For example, the key `extension:appid` can be used to check if the [`appid` extension](Web-API-Web_Authentication_API-WebAuthn_extensions--cd046bb696.md) is supported.

### Exceptions

The returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) may be rejected with the following values:

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The RP domain is not valid.

## Description

`getClientCapabilities()` allows you to check if a given capability or extension is supported, and use the information to offer an appropriate user experience.

For example, support for the `userVerifyingPlatformAuthenticator` capability indicates that biometrics such as a fingerprint sensor are allowed.
A web application could use this to display a fingerprint icon if the capability is supported, or a password input if it is not.
If biometric login is required, then it could instead provide notification that the site cannot authenticate using this browser or device.
Similarly, `conditionalGet` indicates that the client supports conditional mediation when signing in a user, which means the browser can provide auto-filled discoverable credentials in a login form (for example an autocompleting text field or a drop-down list), along with a sign-in button.

If the value of a given capability is present in the returned object, then `true` indicates that the capability is currently supported, and `false` indicates that it is not.
However, if a key is not present for a particular capability, no assumptions can be made about the availability of the associated feature.

For an extension the assumptions are the same.
Note though, that even if the extension is supported by the client a particular authenticator may not support that extension, so RPs must not assume that this is a guarantee that the authenticator processing steps for that extension will be performed.
If the key is not present for an extension, an RP can't assume that the client processing steps for that extension will be carried out by this client, or that the extension will be forwarded to the authenticator.

## Examples

### Check all capabilities

This example shows how to get the capabilities object and iterate its values.

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```css hidden
#log {
  height: 230px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

First we await `getClientCapabilities()` to get an object containing the capabilities.
We then iterate the object and log the result (logging code not shown):

```js
async function checkClientCapabilities() {
  const capabilities = await PublicKeyCredential.getClientCapabilities();

  if (capabilities) {
    log("Client Capabilities:");

    for (const [key, value] of Object.entries(capabilities)) {
      log(` ${key}: ${value}`);
    }
  }
}
```

Before calling the function we check that it is defined, and log the result.

```js
// Call the function to check capabilities.
if (PublicKeyCredential.getClientCapabilities) {
  checkClientCapabilities();
} else {
  log(
    "PublicKeyCredential.getClientCapabilities() is not supported on this browser.",
  );
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static)

### Test for user verifying platform authenticator

This example checks a single capability, `userVerifyingPlatformAuthenticator`. A real application might use the result to configure the user interface.

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```css hidden
#log {
  height: 40px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The code is similar to the previous example, except that we check a particular returned capability, and we use `try...catch` to catch the case where `getClientCapabilities()` is not supported.

```js
checkIsUserVerifyingPlatformAuthenticatorAvailable();

async function checkIsUserVerifyingPlatformAuthenticatorAvailable() {
  try {
    const capabilities = await PublicKeyCredential.getClientCapabilities();

    if (capabilities.userVerifyingPlatformAuthenticator) {
      log("Biometric login supported");
    } else {
      log("Biometric login not supported. Do password.");
    }
  } catch (error) {
    if (error instanceof TypeError) {
      log(
        "PublicKeyCredential.getClientCapabilities() is not supported on this browser.",
      );
    } else {
      log(`Unexpected error: ${error}`);
    }
  }
}
```

Note that here we log the result of a check.
In a real application we might update the user interface to show appropriate options for verifying the user.

#### Result

The log below displays either a string indicating the method is not supported, or one that indicates whether biometric or password login is supported.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PublicKeyCredential/getClientCapabilities_static)

## See also

- [Web Authentication API](Web-API-Web_Authentication_API--e5a825c82d.md)
