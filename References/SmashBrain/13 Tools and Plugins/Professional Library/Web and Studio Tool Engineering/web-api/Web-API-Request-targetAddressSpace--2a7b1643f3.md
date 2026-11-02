---
title: 'MDN — Request: targetAddressSpace property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/targetAddressSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4439af41afcf5cdfc6b2aed6872ddf623d67006415082bf11013e3e790fc5650
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 426
upstream_status:
- experimental
---

# MDN — Request: targetAddressSpace property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [Permissions-Policy: local-network directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) · [Permissions-Policy: loopback-network directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) · [Cross-site request forgery (CSRF)](../web-security/Web-Security-Attacks-CSRF--1e41b0dd19.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/targetAddressSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/targetaddressspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/targetaddressspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.targetAddressSpace`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Request/targetAddressSpace)

The **`targetAddressSpace`** read-only property of the [Request](Web-API-Request--770242b0f7.md) interface returns the request's target address space, which indicates whether it is intended to be a loopback, local, or public request.

## Value

An enumerated value, which can be one of:

- `local`
  - : The request is to a local address, which is only accessible on the local network; its target will differ on different networks. For example, `192.168.0.1`.
- `loopback`
  - : The request is to a loopback address, which is only accessible on the local device; its target will differ on every device. For example, `127.0.0.1`, which is generally known as `localhost`.
- `public`
  - : The request is to an address available from anywhere on the internet; its target is the same for all devices globally. For example, `104.18.27.120` (the IP address of `example.com`)
- `unknown`
  - : No `targetAddressSpace` was set on the request.

## Description

In browsers that support the [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md) specification, loopback and local requests are gated behind specific permissions — `local-network` and `loopback-network`, respectively. Requiring user permissions for such requests mitigates the risk of [cross-site request forgery (CSRF)](../web-security/Web-Security-Attacks-CSRF--1e41b0dd19.md) attacks against local network devices such as routers and printers, and reduces the ability of sites to use these requests to fingerprint the user's local network.

These permissions are restricted to secure contexts. If granted, the permissions additionally relax [mixed content](../web-security/Web-Security-Defenses-Mixed_content--f806bcc768.md) blocking for local network requests. This is needed because many local devices are not able to obtain publicly trusted TLS certificates for various reasons. For example, it allows public websites to access local testing servers or devices running on HTTP.

The `targetAddressSpace` property, when set to `local` or `loopback` on new requests (via the [Request()](Web-API-Request-Request--407a86aee6.md) constructor or directly in the [fetch()](Web-API-Window-fetch--920006feb5.md) method), explicitly tells supporting browsers to skip mixed content checks. This is needed in cases where a URL is a public domain address, but ends up resolving to a local network address, such as `http://internal.example.com`.

Some addresses, such as private IP literals (for example, `192.168.0.1`) and `.local` addresses (such as `http://router.local`), have mixed content checks relaxed in cases where local network access permissions are granted, so don't need the `targetAddressSpace` property to be set. However, if local network access permissions are not granted, mixed content checks still apply, regardless of whether `targetAddressSpace` is set or not.

## Examples

### Basic usage

```js
const req = new Request("http://localhost:8888", {
  method: "get",
  mode: "cors",
  targetAddressSpace: "loopback",
});

console.log(req.targetAddressSpace);
// loopback

fetch(req);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/targetAddressSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/targetAddressSpace)

## See also

- [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
- [local-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) permissions policy
- [loopback-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) permissions policy
