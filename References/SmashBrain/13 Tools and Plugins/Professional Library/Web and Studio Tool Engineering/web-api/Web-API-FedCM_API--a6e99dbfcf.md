---
title: MDN — Federated Credential Management (FedCM) API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f280d13939c6a3f57458ec1343d8059bf8b918560be2db3a35e86a9e8f89d10d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 789
upstream_status:
- experimental
---

# MDN — Federated Credential Management (FedCM) API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) · [IdentityCredential: disconnect() static method](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md) · [IdentityCredentialError](Web-API-IdentityCredentialError--abf7543fb0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fedcm_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fedcm_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.IdentityCredential`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API)[MDN DefaultAPISidebar — FedCM API](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API)

The **Federated Credential Management API** (or _FedCM API_) provides a standard mechanism for [identity providers](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) (IdPs) to make identity federation services available on the web in a privacy-preserving way, without the need for [third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md) and redirects. This includes a JavaScript API that enables the use of federated authentication for activities such as signing in or signing up on a website.

## FedCM concepts

Identity federation is the delegation of user authentication from a website requiring user sign-up or sign-in, such as an e-commerce or social networking site (also known as a [relying party](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) or RP), to a trusted third-party identity provider (IdP) such as Google, Facebook/Meta, GitHub, etc.

RPs can integrate with IdPs, allowing users to sign-in using the accounts they have registered with the IdP. Identity federation via a small set of dedicated IdPs has improved web authentication in terms of security, consumer confidence, and user experience, as compared to each site managing its own sign-in needs with separate usernames and passwords.

The problem is that traditional identity federation relies on [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, redirects, and third-party cookies, which are also used for third-party tracking. Browsers are limiting the usage of these features in an effort to preserve user privacy, but a side effect is that this makes valid, non-tracking uses more difficult to implement, which includes identity federation.

This affects federated sign-in in general, as well as more specific identity federation use cases:

- [OIDC front-channel logout](https://openid.net/specs/openid-connect-frontchannel-1_0.html): This flow requires the IDP to embed several RP `<iframe>`s, which rely on RP cookies.
- Social Widgets: In order to provide social widgets, the IdP third-party cookie must be provided from the RP top-level origin.
- Personalized buttons: The display of personalized sign in information on a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) in the RP origin is implemented as an IdP `<iframe>` that requires third-party cookies.
- Session Refresh without top-level navigation or popups.

FedCM aims to work around this problem, providing a dedicated mechanism for federated identity flows on the web, and enabling supporting browsers to provide special UI elements on RPs, allowing users to choose an IdP account to use for sign-in.

There are two parts to using the FedCM API, which are covered in the linked guides below:

1. [IdP integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) — what an identity provider needs to provide so that an RP can integrate with it.
2. [RP federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) — the FedCM functionality an RP needs to use to sign a user in using their IdP account. A FedCM sign-in request is initiated using the [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) method.

> [!NOTE]
> [Google Sign In](https://developers.google.com/identity/gsi/web/guides/overview) is an example of an IdP that already supports FedCM. [Migrate to FedCM](https://developers.google.com/identity/gsi/web/guides/fedcm-migration) provides instructions for RPs wishing to migrate existing apps using Google Sign In to federated sign-in.

## Permissions Policy integration and `<iframe>` support

The [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get) [Permissions-Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) can be used to control permission to use FedCM.
More specifically, it permits usage of the following methods:

- [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md)
- [IdentityCredential.disconnect()](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md)
- [IdentityProvider.getUserInfo()](Web-API-IdentityProvider-getUserInfo_static--01033d7d3d.md)

Developers can explicitly grant permission for an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) to use FedCM via the `allow` attribute:

```html
<iframe src="3rd-party.example" allow="identity-credentials-get"></iframe>
```

The availability of FedCM within `<iframe>`s enables a couple of use cases:

- Larger sites won't want a third-party sign-in script to gain control over the top-level frame; instead they will want to add that script and invoke FedCM from within an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
- Some `<iframes>` may themselves require federated authentication.

## Interfaces

- [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)
  - : Represents a user identity credential arising from successful federated authentication. A successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call that includes an `identity` option fulfills with an [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) instance.
- [IdentityCredentialError](Web-API-IdentityCredentialError--abf7543fb0.md)
  - : Represents an authentication error indicating that the user agent did not receive an identity assertion after the user has asked to authenticate using a federated credential.
- [IdentityProvider](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider)
  - : Represents an IdP and provides access to related information and functionality.
- [NavigatorLogin](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin)
  - : Defines login functionality for IdPs, including the [Navigator.login.setStatus()](Web-API-NavigatorLogin-setStatus--81f8426e91.md) method for [updating IdP login status](Web-API-FedCM_API-IDP_integration--8aa98439fe.md).

## Extensions to other interfaces

- [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md), the `identity` option.
  - : `identity` is an object containing details of federated IdPs that a relying party (RP) website can use to sign users in. It causes a `get()` call to initiate a request for a user to sign in to an RP with an IdP.
- [Navigator.login](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/login)
  - : Provides access to the browser's [NavigatorLogin](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin) object.

## HTTP headers

- [Set-Login](../web-http/Web-HTTP-Reference-Headers-Set-Login--0358465266.md)
  - : Provides an HTTP mechanism for [updating login status](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) via HTTP.

## Examples

For example code, see:

- [Implement an identity solution with FedCM on the Identity Provider side](https://developer.chrome.com/docs/identity/fedcm/implement/identity-provider) on developer.chrome.com (2025)
- [Implement an identity solution with FedCM on the Relying Party side](https://developer.chrome.com/docs/identity/fedcm/implement/relying-party) on developer.chrome.com (2025)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview)
