---
title: 'MDN — Permissions-Policy: local-network-access directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network-access
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b8cf0a71a985538069fe37e420964cce463c16d2de1479453dffaa52e96aeb7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
upstream_status:
- experimental
---

# MDN — Permissions-Policy: local-network-access directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Permissions-Policy: local-network directive](Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) · [Permissions-Policy: loopback-network directive](Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) · [Local network access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network-access) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/local-network-access/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/local-network-access/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.local-network-access`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network-access)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `local-network-access` directive controls whether the current document is allowed to make network requests to local and loopback addresses. This policy directive is an alias for the newer [local-network](Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) and [loopback-network](Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) directives.

- A local address is only accessible on the local network; its target will differ on different networks. For example, `192.168.0.1`.
- A loopback address is only accessible on the local host; its target will differ on every device. For example, `127.0.0.1`, which is generally known as `localhost`.

Specifically, where a defined policy blocks use of this feature, requests to local and loopback addresses will always fail. If you want more granular control over local and loopback addresses, you should use the newer directives linked above.

See [Local Network Access > The `local-network-access` alias](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md) for more details.

## Syntax

```http
Permissions-Policy: local-network-access=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `local-network-access` is `self`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network-access)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-network-access)

## See also

- [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
