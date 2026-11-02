---
title: 'MDN — Permissions-Policy: publickey-credentials-create directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-create
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e90d2a61630ffba5ed74d07e426967938cbce3577eb22a868be07c44809fc22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
upstream_status:
- experimental
---

# MDN — Permissions-Policy: publickey-credentials-create directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: create() method](../web-api/Web-API-CredentialsContainer-create--c385dff349.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [PublicKeyCredential](../web-api/Web-API-PublicKeyCredential--b88ec69619.md) · [Web Authentication API](../web-api/Web-API-Web_Authentication_API--e5a825c82d.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-create) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/publickey-credentials-create/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/publickey-credentials-create/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.publickey-credentials-create`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-create)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `publickey-credentials-create` directive controls whether the current document is allowed to use the [Web Authentication API](../web-api/Web-API-Web_Authentication_API--e5a825c82d.md) to create new WebAuthn credentials, i.e., via [navigator.credentials.create({publicKey})](../web-api/Web-API-CredentialsContainer-create--c385dff349.md).

Specifically, where a defined policy blocks use of this feature, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `navigator.credentials.create({publicKey})` will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).
If the method is called cross-origin, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) will also reject with a `NotAllowedError` if the feature is granted by [`allow=` on an iframe](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) and the frame does not also have [Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation).

## Syntax

```http
Permissions-Policy: publickey-credentials-create=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `publickey-credentials-create` is `self`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-create)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-create)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Web Authentication API](../web-api/Web-API-Web_Authentication_API--e5a825c82d.md)
- [PublicKeyCredential](../web-api/Web-API-PublicKeyCredential--b88ec69619.md) interface
