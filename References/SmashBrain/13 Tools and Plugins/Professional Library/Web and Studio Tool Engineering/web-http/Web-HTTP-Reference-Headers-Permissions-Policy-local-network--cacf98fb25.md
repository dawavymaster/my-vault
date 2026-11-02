---
title: 'MDN — Permissions-Policy: local-network directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2bb2f1726fdf9e1b230cf926e9c1d683efc397a865cb51937ccfa2b61781b751
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
upstream_status:
- experimental
---

# MDN — Permissions-Policy: local-network directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Local network access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/local-network/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/local-network/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.local-network`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `local-network` directive controls whether the current document is allowed to make network requests to local addresses.

A local address is only accessible on the local network; its target will differ on different networks. For example, `192.168.0.1`.

Specifically, where a defined policy blocks use of this feature, requests to local addresses will always fail.

See [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md) for more details.

## Syntax

```http
Permissions-Policy: local-network=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `local-network` is `self`. The top-level browsing context and same-origin iframes are allowed access to the `local-network` feature by default.

## Examples

### Basic usage

SecureCorp Inc. wants to disallow `local-network` within all cross-origin iframes except those whose origin is `https://example.com`. It can do so by delivering the following HTTP response header to define a Permissions Policy:

```http
Permissions-Policy: local-network=(self "https://example.com")
```

SecureCorp Inc. must also include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on each `<iframe>` element where `local-network` is to be allowed:

```html
<iframe src="https://example.com/lna" allow="local-network"></iframe>
```

> [!NOTE]
> Specifying the `Permissions-Policy` header in this manner disallows `local-network` for other origins, even if they are allowed by the `<iframe>` `allow` attribute.

### Using the default policy

If an allowlist for `local-network` is not defined by a `Permissions-Policy` response header, user agents will apply the default allowlist `self`. In this mode, `local-network` is automatically allowed in the top-level browsing context and same-origin iframes, but not in cross-origin iframes.

To allow `local-network` in a cross-origin iframe, include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on the `<iframe>` element:

```html
<iframe src="https://other.com/lna" allow="local-network"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network)

## See also

- [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
