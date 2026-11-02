---
title: MDN — IdentityCredential
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5dc9239947891acfd9239afc5a924e471ad148f7f9cfbaa9c7340096ca86d050
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
upstream_status:
- experimental
---

# MDN — IdentityCredential

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential: configURL property](Web-API-IdentityCredential-configURL--35550876ed.md) · [IdentityCredential: disconnect() static method](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IdentityCredential`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential)*[secure context required]*

The **`IdentityCredential`** interface of the [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) represents a user identity credential arising from a successful federated sign-in.

A successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call that includes an `identity` option fulfills with an `IdentityCredential` instance.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential)

## Instance properties

_Inherits properties from its ancestor, [Credential](https://developer.mozilla.org/en-US/docs/Web/API/Credential)._

- [IdentityCredential.configURL](Web-API-IdentityCredential-configURL--35550876ed.md) *[read-only]* *[experimental]*
  - : A string specifying the [config file](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) URL of the [IdP](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) used for sign-in.
- [IdentityCredential.isAutoSelected](Web-API-IdentityCredential-isAutoSelected--eceb55ff3e.md) *[read-only]* *[experimental]*
  - : A boolean value that indicates whether the federated sign-in was carried out using [auto-reauthentication](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) (i.e., without user mediation) or not.
- [IdentityCredential.token](Web-API-IdentityCredential-token--9e12c630bf.md) *[read-only]* *[experimental]*
  - : Returns the token used to validate the associated sign-in.

## Static methods

- [IdentityCredential.disconnect()](Web-API-IdentityCredential-disconnect_static--06a6999e2b.md) *[experimental]*
  - : Disconnects the federated sign-in account used to obtain the credential.

## Examples

### Basic federated sign-in

[Relying parties](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) (RPs) can call `navigator.credentials.get()` with the `identity` option to make a request for users to sign in to the RP via an identity provider (IdP), using identity federation. A typical request would look like this:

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
}
```

If successful, this call will fulfill with an `IdentityCredential` instance. From this, you could return the [IdentityCredential.token](Web-API-IdentityCredential-token--9e12c630bf.md) value, for example:

```js
console.log(identityCredential.token);
```

Check out [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) for more details on how this works. This call will start off the sign-in flow described in [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview)
