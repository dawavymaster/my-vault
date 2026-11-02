---
title: 'MDN — IdentityCredential: isAutoSelected property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/isAutoSelected
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0eff724185aa10f9b8174d6f3e0e70a56be2656a225162c661edfe339a2a14bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
upstream_status:
- experimental
---

# MDN — IdentityCredential: isAutoSelected property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [Relying party federated sign-in](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) · [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/isAutoSelected) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/isautoselected/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredential/isautoselected/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IdentityCredential.isAutoSelected`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/isAutoSelected)

The **`isAutoSelected`** read-only property of the [IdentityCredential](Web-API-IdentityCredential--25e5b20973.md) interface indicates whether the federated sign-in flow was carried out using [auto-reauthentication](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md) (i.e., without user mediation) or not.

Automatic reauthentication can occur when a [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call is issued with a [`mediation`](Web-API-CredentialsContainer-get--4a6d3e5087.md) option value of `"optional"` or `"silent"`. It is useful for a [relying party](https://developer.mozilla.org/en-US/docs/Glossary/Relying%20party) (RP) to know whether auto reauthentication occurred for analytics/performance evaluation and for UX purposes — automatic sign-in may warrant a different UI flow to non-automatic sign-in.

## Value

A boolean value. `true` indicates that automatic reauthentication was used; `false` indicates that it was not.

## Examples

### Basic federated sign-in and `isAutoSelected` access

RPs can call `navigator.credentials.get()` with the `identity` option to make a request for users to sign in to the RP via an [IdP](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider), using identity federation. Auto-reauthentication behavior is controlled by the [`mediation`](Web-API-CredentialsContainer-get--4a6d3e5087.md) option in the `get()` call:

```js
async function signIn() {
  const identityCredential = await navigator.credentials.get({
    identity: {
      providers: [
        {
          configURL: "https://accounts.idp.example/config.json",
          clientId: "********",
        },
      ],
    },
    mediation: "optional", // this is the default
  });

  // isAutoSelected is true if auto-reauthentication occurred.
  const isAutoSelected = identityCredential.isAutoSelected;
}
```

A successful [navigator.credentials.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md) call that includes an `identity` option fulfills with an `IdentityCredential` instance, which can be used to access the `isAutoSelected` property: this will equal `true` if auto-reauthentication occurred.

Check out [Federated Credential Management API (FedCM)](Web-API-FedCM_API--a6e99dbfcf.md) for more details on how this works. This call will start off the sign-in flow described in [FedCM sign-in flow](Web-API-FedCM_API-RP_sign-in--c96fec8cc8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/isAutoSelected)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredential/isAutoSelected)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview)
