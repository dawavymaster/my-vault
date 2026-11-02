---
title: 'MDN — Permissions-Policy: cross-origin-isolated directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/cross-origin-isolated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5009424c4c28e5d862f36a43f2a5622d40fb0788632ff5f7755524451a7629d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
upstream_status:
- experimental
---

# MDN — Permissions-Policy: cross-origin-isolated directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: now() method](../web-api/Web-API-Performance-now--d52a9670c0.md) · [Window: crossOriginIsolated property](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) · [WorkerGlobalScope: crossOriginIsolated property](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Cross-Origin-Embedder-Policy (COEP) header](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) · [Cross-Origin-Opener-Policy (COOP) header](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/cross-origin-isolated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/cross-origin-isolated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/cross-origin-isolated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.cross-origin-isolated`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/cross-origin-isolated)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `cross-origin-isolated` directive controls whether the current document is allowed to use APIs that require [cross-origin isolation](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).

Specifically, where a defined policy blocks use of this feature, the [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md) properties will always return `false`, and the document will not benefit from reduced restrictions on the use of some APIs that are granted only to cross-origin isolated documents.
This is true regardless of the [Cross-Origin-Embedder-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) and [Cross-Origin-Opener-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) headers, and whether the document would have been cross-origin isolated had the permission been granted.

The APIs that require this permission include the use of [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects and [Performance.now()](../web-api/Web-API-Performance-now--d52a9670c0.md) with unthrottled timers — see [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) for information about other restricted APIs.

The permission can be used to maintain restrictions on access to the sensitive APIs unless they are actually needed by a cross-origin isolated document.
Note that if the feature is not allowed, but it otherwise would have been cross-origin isolated, then in all other respects it is still cross-origin isolated.
For example, it will only share a [browsing context group](https://developer.mozilla.org/en-US/docs/Glossary/Browsing%20context) with documents in the same origin.

## Syntax

```http
Permissions-Policy: cross-origin-isolated=<allowlist>;
```

- `<allowlist>`
  - : A list of one or more origins for which permission is granted to use the feature.
    See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `cross-origin-isolated` is `self`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/cross-origin-isolated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/cross-origin-isolated)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
