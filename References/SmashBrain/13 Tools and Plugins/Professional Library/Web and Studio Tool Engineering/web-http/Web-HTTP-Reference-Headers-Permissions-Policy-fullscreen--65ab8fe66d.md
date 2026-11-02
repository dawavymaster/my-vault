---
title: 'MDN — Permissions-Policy: fullscreen directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/fullscreen
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3ff36eb190aa6a45343a2409cb78200ca81431bd5b0035fa45ecc9cfb313f1fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 271
upstream_status:
- experimental
---

# MDN — Permissions-Policy: fullscreen directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: requestFullscreen() method](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/fullscreen) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/fullscreen/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/fullscreen/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.fullscreen`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/fullscreen)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `fullscreen` directive controls whether the current document is allowed to use [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md).

Specifically, where a defined policy blocks use of this feature, [requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) calls will return a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

> [!NOTE]
> If both this directive (i.e., via the `allow` attribute) and the `allowfullscreen` attribute are present on an `<iframe>` element, this directive takes precedence.

## Syntax

```http
Permissions-Policy: fullscreen=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `fullscreen` is `self`. The top-level browsing context and same-origin iframes are allowed access to the `fullscreen` feature by default.

## Examples

### Basic usage

SecureCorp Inc. wants to disallow `fullscreen` within all cross-origin iframes except those whose origin is `https://example.com`. It can do so by delivering the following HTTP response header to define a Permissions Policy:

```http
Permissions-Policy: fullscreen=(self "https://example.com")
```

SecureCorp Inc. must also include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on each `<iframe>` element where `fullscreen` is to be allowed:

```html
<iframe src="https://example.com/presentation" allow="fullscreen"></iframe>
```

> [!NOTE]
> Specifying the `Permissions-Policy` header in this manner disallows `fullscreen` for other origins, even if they are allowed by the `<iframe>` `allow` attribute.

### Using the default policy

If an allowlist for `fullscreen` is not defined by a `Permissions-Policy` response header, user agents will apply the default allowlist `self`. In this mode, `fullscreen` is automatically allowed in the top-level browsing context and same-origin iframes, but not in cross-origin iframes.

To allow `fullscreen` in a cross-origin iframe, include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on the `<iframe>` element:

```html
<iframe src="https://other.com/videoplayer" allow="fullscreen"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/fullscreen)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/fullscreen)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
