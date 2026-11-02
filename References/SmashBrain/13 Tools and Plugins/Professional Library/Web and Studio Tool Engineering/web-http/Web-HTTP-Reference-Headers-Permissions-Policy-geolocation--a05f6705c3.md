---
title: 'MDN — Permissions-Policy: geolocation directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/geolocation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 413bda47fd6afcac7cc019a0660101fcb2a03d3605ef8b3a39decc4f6b90f0a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
upstream_status:
- experimental
---

# MDN — Permissions-Policy: geolocation directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) · [Geolocation: getCurrentPosition() method](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](../web-api/Web-API-Geolocation-watchPosition--63c89573e8.md) · [GeolocationPositionError](../web-api/Web-API-GeolocationPositionError--02a6257f14.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/geolocation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/geolocation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/geolocation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.geolocation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/geolocation)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
`geolocation` directive controls whether the current document is allowed to
use the [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) Interface.

Specifically, where a defined policy blocks use of this feature, calls to
[getCurrentPosition()](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) and
[watchPosition()](../web-api/Web-API-Geolocation-watchPosition--63c89573e8.md) will cause those functions'
callbacks to be invoked with a [GeolocationPositionError](../web-api/Web-API-GeolocationPositionError--02a6257f14.md) code of
`PERMISSION_DENIED`.

## Syntax

```http
Permissions-Policy: geolocation=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `geolocation` is `self`. The top-level browsing context and same-origin iframes are allowed access to the `geolocation` feature by default.

## Examples

### Basic usage

SecureCorp Inc. wants to disallow `geolocation` within all cross-origin iframes except those whose origin is `https://example.com`. It can do so by delivering the following HTTP response header to define a Permissions Policy:

```http
Permissions-Policy: geolocation=(self "https://example.com")
```

SecureCorp Inc. must also include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on each `<iframe>` element where `geolocation` is to be allowed:

```html
<iframe src="https://example.com/map" allow="geolocation"></iframe>
```

> [!NOTE]
> Specifying the `Permissions-Policy` header in this manner disallows `geolocation` for other origins, even if they are allowed by the `<iframe>` `allow` attribute.

### Using the default policy

If an allowlist for `geolocation` is not defined by a `Permissions-Policy` response header, user agents will apply the default allowlist `self`. In this mode, `geolocation` is automatically allowed in the top-level browsing context and same-origin iframes, but not in cross-origin iframes.

To allow `geolocation` in a cross-origin iframe, include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on the `<iframe>` element:

```html
<iframe src="https://other.com/store-locator" allow="geolocation"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/geolocation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/geolocation)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
