---
title: MDN — Local network access
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Local_network_access
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b76287668dee088186edec76b8c23caf3c2aee9089c3332ce6a34a19f0dae1af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1285
---

# MDN — Local network access

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Permissions: query() method](../web-api/Web-API-Permissions-query--fa5bf04421.md) · [Request: Request() constructor](../web-api/Web-API-Request-Request--407a86aee6.md) · [Request: targetAddressSpace property](../web-api/Web-API-Request-targetAddressSpace--2a7b1643f3.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [WebRTC API](../web-api/Web-API-WebRTC_API--69874c4967.md) · [WebSocket API (WebSockets)](../web-api/Web-API-WebSockets_API--04504fba31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Local_network_access) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/local_network_access/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/local_network_access/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [**Local network access**](https://wicg.github.io/local-network-access/) technology places restrictions on the ability of websites to make requests to the user's local network, mitigating the risk of attacks such as cross-site request forgeries. This article explains how local network access works, and what web developers need to do to interact with it.

## Background

There are a number of scenarios in which a site might want to make a request to a local network. For example:

- A website accessing a local device to retrieve diagnostic information when troubleshooting it.
- A website accessing a local device to provide configuration details during a setup procedure.
- A website connecting to a local site (such as an intranet) to provide authentication information, or as part of test environment.

Allowing local network access comes with risks — attackers can use such requests to initiate certain classes of [cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md) attacks against local network devices such as routers and printers.

A common attack typically involves an attacker's site attempting to access a user's router and change their DNS settings. If successful, DNS queries can be resolved by a DNS server of the attacker's choice, meaning that the attacker can send users to different sites to what they intended such as phishing or clickjacking sites, potentially compromising their credentials.

The attacker could also replace the router's firmware and host malicious sites on it, or steal ad traffic and redirect it to other sites. This kind of attack is made easier by the fact that many users don't change their local device's default management passwords.

Local network access mitigates these risks, controlling local network access via a set of permission prompts and [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directives.

## Address spaces

Local network access defines three different **address spaces**, which all network addresses are categorized under:

- Local
  - : A local address is only accessible on the local network; its target will differ on different networks. For example, `192.168.0.1`.
- Loopback
  - : A loopback address is only accessible on the local device; its target will differ on every device. For example, `127.0.0.1`, which is generally known as `localhost`.
- Public
  - : A public address is available from anywhere on the internet; its target is the same for all devices globally. For example, `104.18.27.120` (the IP address of `example.com`).

Depending on which address space a request URL is categorized in, the browser will handle its permissions differently.

## What request types are affected?

Local network access restrictions apply to:

- Subresource requests
- [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) requests
- Navigating subframes
- [Service Workers](../web-api/Web-API-Service_Worker_API--dd1581f80f.md), including requests made via [WindowClient.navigate()](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/navigate) when the navigated [WindowClient](../web-api/Web-API-WindowClient--51b69e8d52.md) is a subframe
- [WebSockets](../web-api/Web-API-WebSockets_API--04504fba31.md)
- [WebTransport](../web-api/Web-API-WebTransport_API--07da2848ab.md)
- [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md)

## Local network access permissions

In browsers that support the local network access specification, loopback and local requests are gated behind specific permissions — `local-network` and `loopback-network`, respectively. This means that when a website makes a request to a local IP or loopback address, or a local website (for example, an intranet) makes a request to a loopback address, the user will be shown a permission dialog asking them to allow or deny the request.

You can check on the permission status using the [Permissions.query()](../web-api/Web-API-Permissions-query--fa5bf04421.md) method, for example to check whether a local request will succeed and advise the user accordingly:

```js
navigator.permissions.query({ name: "local-network" }).then((result) => {
  if (result !== "granted") {
    adviseUserOnRemediation();
  }
});
```

```js
navigator.permissions.query({ name: "loopback-network" }).then((result) => {
  if (result !== "granted") {
    adviseUserOnRemediation();
  }
});
```

The permissions are restricted to secure contexts. On non-secure contexts, all requests will fail.

## Relaxing mixed content

If granted, the permissions additionally relax [mixed content](Web-Security-Defenses-Mixed_content--f806bcc768.md) blocking for local network requests. This is needed because many local devices are not able to obtain publicly trusted TLS certificates for various reasons. For example, it allows public websites to access local testing servers or devices running on HTTP.

To explicitly tell supporting browsers to skip mixed content checks, set the [Request.targetAddressSpace](../web-api/Web-API-Request-targetAddressSpace--2a7b1643f3.md) property to `local` or `loopback` on new requests (via the [Request()](../web-api/Web-API-Request-Request--407a86aee6.md) constructor or directly in the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) method).

For example:

```js
const req = new Request("http://localhost:8888", {
  method: "get",
  mode: "cors",
  targetAddressSpace: "loopback",
});

console.log(req.targetAddressSpace);
// loopback
```

Setting `targetAddressSpace: "loopback"` is required in cases where a URL is a public domain address, but ends up resolving to a local network address, such as `http://internal.example.com`. If this is omitted, a request from an HTTPS site to access the HTTP resource will fail mixed content checks.

Some addresses, such as private IP literals (for example, `192.168.0.1`) and `.local` addresses (such as `http://router.local`), have mixed content checks relaxed in cases where local network access permissions are granted, so don't need the `targetAddressSpace` property to be set. However, if local network access permissions are not granted, mixed content checks still apply, regardless of whether `targetAddressSpace` is set or not.

## Local network access permissions policies

You can control access to local and loopback addresses at the document level using the [local-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) and [loopback-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directives.

The default allowlist for these directives is `self`, which means that requests will be allowed in the current document and embedded browsing contexts in the same origin only. To allow local or loopback requests at the document level for a particular origin, use these directives in a `Permissions-Policy` HTTP header:

```http
Permissions-Policy: local-network=("https://example.com")

Permissions-Policy: loopback-network=("https://example.com")
```

Or in an `<iframe>` [`allow`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute for an embedded document:

```html
<iframe src="https://example.com" allow="local-network"></iframe>

<iframe src="https://example.com" allow="loopback-network"></iframe>
```

When a local network request is made from the embedded document, it will be treated as though the embedding document had requested the local network access permission, and any permission decision by the user will be tied to the embedding document's origin. If the document inside the `<iframe>` navigates to other documents that also make local network requests, then you must specify all their origins in the permission policy.

For example, if `https://example.com` navigated the `<iframe>` to `https://example2.com`, and both `https://example.com` and `https://example2.com` made local network access requests, you would need to explicitly delegate the permission to both origins as follows:

```html
<iframe
  src="https://example.com"
  allow="local-network https://example.com https://example2.com"></iframe>
```

You could also specify `allow="local-network *"` to allow any origin loaded in the `<iframe>` to make local network requests. This can be useful in cases where an `<iframe>` makes arbitrary redirects to another origin (such as for SSO) before redirecting back to `localhost`.

## The `local-network-access` alias

The local network access technology was originally specified with the [local-network-access](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network-acces--bc5fa639a9.md) permission, which was used to control network requests to both local and loopback addresses together. This was updated to the more granular [local-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) and [loopback-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) permissions, which you should use going forward.

However, the `local-network-access` permission continues to be supported for backwards-compatibility [where already implemented](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network-acces--bc5fa639a9.md), as an alias of `local-network` and `loopback-network`.

### Permission status for `local-network-access`

When querying the permission status of `local-network-access`, for example:

```js
navigator.permissions.query({ name: "local-network-access" }).then((result) => {
  // ...
});
```

The returned result is a combination of the state of the two more recent permissions. If only one of `local-network` or `loopback-network` has a non-`prompt` state, that value will be returned. If either permission was previously `denied`, then the `local-network-access` permission will also return `denied`. The following table summarizes all possible permission results:

| `local-network` permission | `loopback-network` permission | `local-network-access` permission |
| -------------------------- | ----------------------------- | --------------------------------- |
| `allowed`                  | `allowed`                     | `allowed`                         |
| `allowed`                  | `prompt`                      | `allowed`                         |
| `allowed`                  | `denied`                      | `denied`                          |
| `prompt`                   | `allowed`                     | `allowed`                         |
| `prompt`                   | `prompt`                      | `prompt`                          |
| `prompt`                   | `denied`                      | `denied`                          |
| `denied`                   | `allowed`                     | `denied`                          |
| `denied`                   | `prompt`                      | `denied`                          |
| `denied`                   | `denied`                      | `denied`                          |

### Permission policy for `local-network-access`

Setting a permissions policy for `local-network-access` is equivalent to setting a permissions policy for both `local-network` and `loopback-network` simultaneously.

For example, the `allow` attribute shown here:

```html
<iframe src="https://example.com" allow="local-network-access"></iframe>
```

is equivalent to:

```html
<iframe
  src="https://example.com"
  allow="local-network; loopback-network"></iframe>
```

If you need to allow all forms of the permissions policy in an `<iframe>` for backwards-compatibility purposes, you can specify either

```html
<iframe
  src="https://example.com"
  allow="local-network-access; local-network; loopback-network"></iframe>
```

or

```html
<iframe
  src="https://example.com"
  allow="local-network-access *; local-network *; loopback-network *"></iframe>
```

## See also

- [Cross-site request forgery (CSRF)](Web-Security-Attacks-CSRF--1e41b0dd19.md) attack
- [local-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) and [loopback-network](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directives
- [Request.targetAddressSpace](../web-api/Web-API-Request-targetAddressSpace--2a7b1643f3.md)
