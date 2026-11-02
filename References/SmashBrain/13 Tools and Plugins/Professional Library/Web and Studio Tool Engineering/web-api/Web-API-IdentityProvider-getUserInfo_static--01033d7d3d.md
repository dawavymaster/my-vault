---
title: 'MDN — IdentityProvider: getUserInfo() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/getUserInfo_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70f9be444b6daa032732bfa36cab156e55283bbd993b1c33030e833ed451839f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 465
upstream_status:
- experimental
---

# MDN — IdentityProvider: getUserInfo() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/getUserInfo_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identityprovider/getuserinfo_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identityprovider/getuserinfo_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.IdentityProvider.getUserInfo_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/getUserInfo_static)*[secure context required]*

The **`getUserInfo()`** static method of the [IdentityProvider](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider) interface returns information about a user that has signed in, which can be used to provide a personalized welcome message and sign-in button. This method has to be called from within an [IdP](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) so that [relying party](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) (RP) scripts cannot access the data. This must occur after a user has been signed in to an RP site.

This pattern is already common on sites that use identity federation for sign-in, but `getUserInfo()` provides a way to achieve it without relying on [third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md).

## Syntax

```js-nolint
IdentityProvider.getUserInfo(config)
```

### Parameters

- `config`
  - : A configuration object, which can contain the following properties:
    - `configURL`
      - : The URL of the [configuration file](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for the identity provider from which you want to get user information.
    - `clientId`
      - : The RP's client identifier issued by the IdP.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with an array of objects, each containing information representing a separate user account. Each object contains the following properties:

- `email`
  - : A string representing the user's email address.
- `name`
  - : A string representing the user's full name.
- `givenName`
  - : A string representing the user's given (nick or abbreviated) name.
- `picture`
  - : A string representing the URL of the user's profile picture.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `configURL` is invalid or if the embedded document's origin does not match the `configURL`.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the browser is unable to connect to the IdP or if `getUserInfo()` is invoked from the top-level document.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the embedding `<iframe>` does not have an [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) set to allow the use of `getUserInfo()` or if the FedCM API is disabled globally by a policy set on the top-level document.

## Description

When `getUserInfo()` is called, the browser will make a request to the specified IdP's [accounts list endpoint](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for the user information only when both the following conditions below are true:

- The user has previously signed in to the RP with the IdP via FedCM on the same browser instance, and the data hasn't been cleared.
- The user is signed in to the IdP on the same browser instance.

`getUserInfo()` must be called from within an embedded `<iframe>`, and the embedded site's origin must match the `configURL` of the IdP. In addition, the embedding HTML must explicitly allow its use via the [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md):

```html
<iframe
  src="https://idp.example/signin"
  allow="identity-credentials-get"></iframe>
```

## Examples

### Basic `IdentityProvider.getUserInfo()` usage

The following example shows how the `IdentityProvider.getUserInfo()` method can be used to return information on a previously-signed in user from a specific IdP.

```js
// Iframe displaying a page from the https://idp.example origin
const userInfo = await IdentityProvider.getUserInfo({
  configURL: "https://idp.example/fedcm.json",
  clientId: "client1234",
});

// IdentityProvider.getUserInfo() returns an array of user information.
if (userInfo.length > 0) {
  // Returning accounts should be first, so the first account received
  // is guaranteed to be a returning account
  const name = userInfo[0].name;
  const givenName = userInfo[0].given_name;
  const displayName = givenName || name;
  const picture = userInfo[0].picture;
  const email = userInfo[0].email;

  // …

  // Render the personalized sign-in button using the information above
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/getUserInfo_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/getUserInfo_static)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview) on developer.chrome.com (2023)
