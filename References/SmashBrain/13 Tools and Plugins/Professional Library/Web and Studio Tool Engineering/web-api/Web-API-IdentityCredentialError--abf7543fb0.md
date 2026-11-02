---
title: MDN — IdentityCredentialError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: add9a41b2c1da1c3e5139129a8c1b662e6f2a89d61be6408dc4804a903178e69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
upstream_status:
- experimental
---

# MDN — IdentityCredentialError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: get() method](Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredentialerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/identitycredentialerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IdentityCredentialError`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError)

The **`IdentityCredentialError`** interface of the [FedCM API](https://developer.mozilla.org/en-US/docs/Web/API/FedCM%20API) describes an authentication error indicating that the user agent did not receive an identity assertion after the user has requested to use a federated account. This can happen if the client is unauthorized or if the server is temporarily unavailable, for example.

Browsers can use this error type to show the error message in the user interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError)

## Constructor

- [IdentityCredentialError()](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError/IdentityCredentialError) *[experimental]*
  - : Creates a new `IdentityCredentialError` object instance.

## Instance properties

_In addition to the properties below, `IdentityCredentialError` inherits properties from its parent, [DOMException](Web-API-DOMException--e2b088cb9e.md)_.

- [error](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError/error) *[experimental]* *[read-only]*
  - : A string. This can be either one of the values listed in the [OAuth 2.0 specified error list](https://datatracker.ietf.org/doc/html/rfc6749#section-4.1.2.1) or an arbitrary string.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError/url) *[experimental]* *[read-only]*
  - : A URL pointing to human-readable information about the error to display to users, such as how to fix the error or contact customer service.

## Examples

```js
try {
  const cred = await navigator.credentials.get({
    identity: {
      providers: [
        {
          configURL: "https://idp.example/manifest.json",
          clientId: "1234",
        },
      ],
    },
  });
} catch (e) {
  const error = e.error;
  const url = e.url;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdentityCredentialError)

## See also

- [CredentialsContainer.get()](Web-API-CredentialsContainer-get--4a6d3e5087.md)
- [ID assertion error responses](Web-API-FedCM_API-IDP_integration--8aa98439fe.md)
