---
title: 'MDN — IdentityCredential: disconnect() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/disconnect_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a98660cc16e6729c68ecafd1145cb021711b77d23bbb0dea7b4d2c5236651c83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 403
upstream_status:
- experimental
---

# MDN — IdentityCredential: disconnect() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) · [IdentityCredentialRequestOptions](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Content-Security-Policy (CSP) header](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/disconnect_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/disconnect_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/disconnect_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.IdentityCredential.disconnect_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/disconnect_static)*[secure context required]*

The **`disconnect()`** static method of the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) interface disconnects a specified federated sign-in account from the [IdP](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) used to obtain the credential.

Afterwards, using that account for federated login requires starting the federated sign-in process again.

## Syntax

```js-nolint
IdentityCredential.disconnect(options)
```

### Parameters

- `options`
  - : An options object, which can contain the following properties:
    - `accountHint`
      - : A string specifying an account hint that the IdP uses to identify the account to disconnect. The hint can be an arbitrary string as long as the [disconnect endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) can identify the account — for example an email address or user ID. This will not necessarily match the account ID provided by the [accounts list endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md).
    - `clientId`
      - : A string specifying the [RP](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party)'s client identifier, as specified in the `providers` [`clientId`](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) property during sign-in.
    - `configURL`
      - : A string specifying the config file URL of the IdP, as specified in the `providers` [`configURL`](Web-API-IdentityCredentialRequestOptions--162f6f61e3.md) property during sign-in.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The IdP's `configURL` is invalid or missing the `disconnect_endpoint`.
    - The document's origin does not match the `configURL`.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The browser is unable to connect to the IdP.
    - The request is disallowed by a [`connect-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-connect-src--cab96589b5.md) [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md).
    - Another `disconnect()` call was previously made that has not yet resolved.
    - The FedCM API has been disabled globally.
    - The IdP's `configURL` is neither secure nor [potentially trustworthy](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the embedding `<iframe>` does not have an [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set to allow the use of `disconnect()` or if the FedCM API is disabled globally by a policy set on the top-level document.

## Examples

### Basic `disconnect()` usage

The RP may disconnect a specified federated sign-in account from the associated IdP by invoking `disconnect()`. This function can be called from a top-level RP frame.

```js
IdentityCredential.disconnect({
  configURL: "https://idp.example.com/config.json",
  clientId: "rp123",
  accountHint: "account456",
});
```

For a `disconnect()` call to work, the IdP must include a [`disconnect_endpoint`](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) in its config file. See [The disconnect endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more details of the underlying HTTP communication.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/disconnect_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/disconnect_static)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview) on developer.chrome.com (2023)
