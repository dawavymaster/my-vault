---
title: 'MDN — IdentityCredential: configURL property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/configURL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b07be188d59479d5cab1cad692d0335e9bc81e4bb1e948c75f352589b6ad041
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
upstream_status:
- experimental
---

# MDN — IdentityCredential: configURL property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/configURL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/configurl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/configurl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IdentityCredential.configURL`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/configURL)*[secure context required]*

The **`configURL`** read-only property of the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) interface returns a string specifying the config file URL of the [identity provider](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) (IdP) used for sign-in.

See [Provide a config file](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more information.

## Value

A string.

## Examples

### Basic federated sign-in and `configURL` access

[Relying parties](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) (RPs) can call `navigator.credentials.get()` with the `identity` option to make a request for users to sign in to the RP via an identity provider (IdP), using identity federation. A request indicating a single provider would look like this:

```js
async function signIn() {
  const identityCredential = await navigator.credentials.get({
    identity: {
      providers: [
        {
          configURL: "https://accounts.idp.example/config.json",
          clientId: "********",
          params: {/* IdP-specific parameters */},
        },
      ],
    },
  });

  console.log(identityCredential.configURL);
}
```

A successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call that includes an `identity` option fulfills with an `IdentityCredential` instance, which can be used to access the `configURL` of the IdP used for sign-in.

Check out [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) for more details on how this works. This call will start off the sign-in flow described in [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/configURL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/configURL)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview)
