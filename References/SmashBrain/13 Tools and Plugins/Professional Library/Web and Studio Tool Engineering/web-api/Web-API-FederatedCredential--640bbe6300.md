---
title: MDN — FederatedCredential
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 743705168e6aaa9de62fdddce458ff58e3c228e5e0aea6370a2ace5e5dfb5afc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — FederatedCredential

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/federatedcredential/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/federatedcredential/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FederatedCredential`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential)*[secure context required]*

The **`FederatedCredential`** interface of the [Credential Management API](Web-API-Credential_Management_API--5d32e0b588.md) provides information about credentials from a federated identity provider. A federated identity provider is an entity that a website trusts to correctly authenticate a user, and that provides an API for that purpose. [OpenID Connect](https://openid.net/developers/specs/) is an example of a federated identity provider framework.

> [!NOTE]
> The [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) provides a more complete solution for handling identity federation in the browser, and uses the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) type.

In browsers that support it, an instance of this interface may be passed in the `credential` member of the `init` object for global [fetch()](Web-API-Window-fetch--920006feb5.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential)

## Constructor

- [FederatedCredential()](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential/FederatedCredential) *[experimental]*
  - : Creates a new `FederatedCredential` object.

## Instance properties

_Inherits properties from its ancestor, [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential)._

- [FederatedCredential.provider](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential/provider) *[read-only]* *[experimental]*
  - : Returns a string containing a credential's federated identity provider.
- [FederatedCredential.protocol](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential/protocol) *[read-only]* *[experimental]*
  - : Returns a string containing a credential's federated identity protocol.

## Instance methods

None.

## Examples

```js
const cred = new FederatedCredential({
  id,
  name,
  provider: "https://account.google.com",
  iconURL,
});

// Store it
navigator.credentials.store(cred).then(() => {
  // Do something else.
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredential)
