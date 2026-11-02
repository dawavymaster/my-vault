---
title: MDN — FederatedCredentialInit
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredentialInit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b52639d3ccfff23bccec3b8bedce4c55620db2434d87341ae1bf7f0162ef3e2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — FederatedCredentialInit

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredentialInit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/federatedcredentialinit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/federatedcredentialinit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webappsec-credential-management/#dom-federatedcredential-federatedcredential`

## Reference text

The **`FederatedCredentialInit`** dictionary represents the object passed to [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md) as the value of the `federated` option: that is, when creating a [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) object representing a credential associated with a federated identify provider.

> [!NOTE]
> The [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) supersedes the [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) interface in favor of the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) interface.
>
> The `FederatedCredentialInit` dictionary is not used when working with the `IdentityCredential` interface.

## Instance properties

- `iconURL` *[optional]*
  - : A string representing the URL of an icon or avatar to be associated with the credential.
- `id`
  - : A string representing a unique ID for the credential.
- `name` *[optional]*
  - : A string representing the credential username.
- `origin`
  - : A string representing the credential's origin. [FederatedCredential](Web-API-FederatedCredential--640bbe6300.md) objects are origin-bound, which means that they will only be usable on the specified origin they were intended to be used on.
- `protocol` *[optional]*
  - : A string representing the protocol of the credentials' federated identity provider (for example, `"openidconnect"`).
- `provider`
  - : A string representing the credentials' federated identity provider (for example `"https://www.facebook.com"` or `"https://accounts.google.com"`).

## Examples

### Creating a federated identity credential

```js
const credInit = {
  id: "1234",
  name: "Serpentina",
  origin: "https://example.org",
  protocol: "openidconnect",
  provider: "https://provider.example.org",
};

const makeCredential = document.querySelector("#make-credential");

makeCredential.addEventListener("click", async () => {
  const cred = await navigator.credentials.create({
    federated: credInit,
  });
  console.log(cred.name);
  console.log(cred.provider);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FederatedCredentialInit)
