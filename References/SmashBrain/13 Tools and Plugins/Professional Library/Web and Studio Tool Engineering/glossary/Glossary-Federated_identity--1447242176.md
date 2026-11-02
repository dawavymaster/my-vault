---
title: MDN — Federated identity
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Federated_identity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eee29f14f28d26b7ae0b001619149615e1086b31b55b13f5fd0279e407f67346
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — Federated identity

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Salt](Glossary-Salt--bfaf5bede7.md) · [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Federated_identity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/federated_identity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/federated_identity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **federated identity** system is one in which an [identity provider (IdP)](https://developer.mozilla.org/en-US/docs/Glossary/identity%20provider) acts as an intermediary between users and [relying parties](https://developer.mozilla.org/en-US/docs/Glossary/relying%20party), enabling a user to use a single set of [credentials](https://developer.mozilla.org/en-US/docs/Glossary/credential) to authenticate with a number of different relying parties.

Traditionally, on the web, a user will sign into a website with a username and a password, and the password is verified by the website against a (properly [hashed](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) and [salted](Glossary-Salt--bfaf5bede7.md)) copy stored on the website's backend.

In this model, if users have multiple accounts with different websites, they have to remember many passwords, and this encourages bad password practices such as using the same password for multiple accounts.

In a federated identity system, an identity provider:

- manages a user's credentials and can authenticate users
- is trusted by multiple websites to make assertions about a user's identity.

A user can then authenticate with the identity provider, which will return a token to the user's browser if authentication is successful. The user's browser will send the token to the website, which can verify that it was issued by the IdP. If the verification succeeds, the website can sign the user in.

Federated identity is often provided as a service by corporations: for example, users who have Google, Microsoft, or Facebook accounts can use them to sign in to many websites. Websites typically have to implement a process for verifying tokens that is specific to an identity provider. However, open standards such as [OpenID](https://en.wikipedia.org/wiki/OpenID), [OAuth](https://en.wikipedia.org/wiki/OAuth), and [SAML](https://en.wikipedia.org/wiki/Security_Assertion_Markup_Language) are widely used in the implementation of federated identity systems.

Although federated identity makes logging into multiple different accounts much easier for users and can greatly improve security, it can have serious implications for a user's privacy. If not carefully designed, a federated identity system can allow identity providers to track users across the web as they sign into multiple different sites. Early federated identity systems on the web were built on technologies such as third-party cookies, which are intrinsically privacy-invasive. As these technologies are being deprecated by browsers, new approaches are needed. The [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md) provides a standardized privacy-preserving mechanism for federated identity on the web.

## See also

- Related glossary terms:
  - [Relying party](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party)
  - [Identity provider](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider)
- [Federated Credential Management (FedCM) API](../web-api/Web-API-FedCM_API--a6e99dbfcf.md)
