---
title: MDN — Credential Management API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d1123bb4360cbd351015dc629b5d4ca49393d347f612dae19e63fa1d1df72e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — Credential Management API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Authentication](../glossary/Glossary-Authentication--28dc5328c7.md) · [Credential types](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) · [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credential_management_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/credential_management_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Credential', 'api.CredentialsContainer', 'api.FederatedCredential', 'api.PasswordCredential']`
- spec-urls: `https://w3c.github.io/webappsec-credential-management/`

## Reference text

[MDN DefaultAPISidebar — Credential Management API](https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API)*[secure context required]*

The Credential Management API enables a website to create, store, and retrieve [credentials](https://developer.mozilla.org/en-US/docs/Glossary/credential). A credential is an item which enables a system to make an [authentication](../glossary/Glossary-Authentication--28dc5328c7.md) decision: for example, to decide whether to sign a user into an account. We can think of it as a piece of evidence that a user presents to a website to demonstrate that they really are the person they are claiming to be.

## Concepts and usage

The central interface is the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md), which is accessed through the [navigator.credentials](https://developer.mozilla.org/en-US/docs/Web/API/navigator/credentials) property and provides three main functions:

- [create()](Web-API-CredentialsContainer-create--c385dff349.md): create a new credential.
- [store()](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/store): store a new credential locally.
- [get()](Web-API-CredentialsContainer-get--4a6d3e5087.md): retrieve a credential, which can then be used to log a user in.

The API supports four different types of credential, which are all represented as subclasses of [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential):

| Type                    | Interface                                                                          |
| ----------------------- | ---------------------------------------------------------------------------------- |
| Password                | [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md)                                                  |
| Federated identity      | [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md), [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) (deprecated) |
| One-time password (OTP) | [OTPCredential](https://developer.mozilla.org/en-US/docs/Web/API/OTPCredential)                                                       |
| Web Authentication      | [PublicKeyCredential](Web-API-PublicKeyCredential--b88ec69619.md)                                                 |

The guide page [Credential types](Web-API-Credential_Management_API-Credential_types--ea60eaaa68.md) gives an overview of the different credential types and how they are used.

## Interfaces

- [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential)
  - : Provides information about an entity as a prerequisite to a trust decision.
- [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md)
  - : Exposes methods to request credentials and notify the user agent when interesting events occur such as successful sign in or sign out. This interface is accessible from `navigator.credentials`.
- [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md)
  - : Provides information about credentials from a federated identity provider, which is an entity that a website trusts to correctly authenticate a user, and which provides an API for that purpose. [OpenID Connect](https://openid.net/developers/specs/) is an example of such a framework.
- [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md)
  - : Provides information about a username/password pair.

### Extensions to other interfaces

- [Navigator.credentials](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/credentials) *[read-only]*
  - : Returns the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) interface which exposes methods to request credentials and notify the user agent when interesting events occur such as successful sign in or sign out.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API)

## See also

- [Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Authentication%20API)
- [WebOTP API](https://developer.mozilla.org/en-US/docs/Web/API/WebOTP%20API)
- [Federated Credential Management (FedCM) API](https://developer.mozilla.org/en-US/docs/Web/API/FedCM%20API)
