---
title: 'MDN — IdentityCredential: token property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/token
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 478c8d07e3a2610da88f7c028dc9914bdf2e2792ae0eca608a5b1827cde83904
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
upstream_status:
- experimental
---

# MDN — IdentityCredential: token property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/token) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/token/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/token/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IdentityCredential.token`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/token)*[secure context required]*

The **`token`** read-only property of the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) interface returns the token used to validate the associated sign-in.

The FedCM API does not define the structure of the `token` object or what the RP should do with it: this depends entirely on the federated identity protocol that the IdP implements.

When an RP chooses to work with a particular IdP, they will provide instructions for how to interpret and use the returned `token` value.

## Value

Any type.

## Examples

### Basic federated sign-in and `token` access

Relying parties (RPs) can call `navigator.credentials.get()` with the `identity` option to make a request for users to sign in to the RP via an identity provider (IdP), using identity federation. A typical request would look like this:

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

  console.log(identityCredential.token);
}
```

A successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call that includes an `identity` option fulfills with an `IdentityCredential` instance, which can be used to access the `token` used to validate the sign-in.

Check out [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) for more details on how this works. This call will start off the sign-in flow described in [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/token)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/token)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview)
