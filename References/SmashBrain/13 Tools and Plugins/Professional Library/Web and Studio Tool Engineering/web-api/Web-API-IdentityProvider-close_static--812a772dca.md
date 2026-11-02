---
title: 'MDN — IdentityProvider: close() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/close_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3684dadec91ded26676348e580222b331693a9c80fd62a1d90c12b61ed898a0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — IdentityProvider: close() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/close_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identityprovider/close_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identityprovider/close_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.IdentityProvider.close_static`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/close_static)

The **`close()`** static method of the [IdentityProvider](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider) interface provides a manual signal to the browser that an [IdP](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) sign-in flow is finished.

`close()` needs to be called from the same origin as the specified IdP's sign-in dialog, as defined in the [IdP config](Web-API-FedCM_API-IDP_integration--8aa98439fe.md).

`close()` is used to close the IdP sign-in dialog when sign-in is completely finished and the IdP has finished collecting data from the user. A primary use case for `close()` is closing the IdP sign-in dialog in cases where [the browser and the IdP login status become out of sync](Web-API-FedCM_API-IDP_integration--8aa98439fe.md), and the browser initiates a dynamic sign-in flow to correct the issue.

## Syntax

```js-nolint
IdentityProvider.close()
```

### Parameters

None.

### Return value

`undefined`.

## Examples

### Basic `IdentityProvider.close()` usage

```js
IdentityProvider.close();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/close_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityProvider/close_static)

## See also

- [Federated Credential Management API](https://developer.chrome.com/docs/identity/fedcm/overview) on developer.chrome.com (2023)
