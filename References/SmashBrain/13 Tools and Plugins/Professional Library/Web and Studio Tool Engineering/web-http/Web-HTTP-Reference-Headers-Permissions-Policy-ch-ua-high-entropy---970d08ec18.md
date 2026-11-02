---
title: 'MDN — Permissions-Policy: ch-ua-high-entropy-values directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ch-ua-high-entropy-values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b356b3735ef2207209c8dcb30c4ee7349ba35a3761dba9e6827d80c80360f56e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
upstream_status:
- experimental
---

# MDN — Permissions-Policy: ch-ua-high-entropy-values directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigatorUAData: getHighEntropyValues() method](../web-api/Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) · [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ch-ua-high-entropy-values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/ch-ua-high-entropy-values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/ch-ua-high-entropy-values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.ch-ua-high-entropy-values`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ch-ua-high-entropy-values)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `ch-ua-high-entropy-values` directive controls whether or not the document is permitted to use the [NavigatorUAData.getHighEntropyValues()](../web-api/Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) method to retrieve high-entropy user-agent data.

If the permission is not allowed, the method will only return the `brands`, `mobile`, and `platform` low-entropy data.

## Syntax

```http
Permissions-Policy: ch-ua-high-entropy-values=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `ch-ua-high-entropy-values` is `*`.

## Examples

### Restricting high-entropy data to specific origins

The following policy would only allow the current origin and two other specific origins to retrieve high-entropy data.

```http
Permissions-Policy: ch-ua-high-entropy-values=("self https://a.example.com" "https://b.example.com")
```

You could then embed one of the two other origins:

```html
<iframe src="https://a.example.com" allow="ch-ua-high-entropy-values"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ch-ua-high-entropy-values)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ch-ua-high-entropy-values)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [User-Agent Client Hints API](../web-api/Web-API-User-Agent_Client_Hints_API--06922b6d12.md)
