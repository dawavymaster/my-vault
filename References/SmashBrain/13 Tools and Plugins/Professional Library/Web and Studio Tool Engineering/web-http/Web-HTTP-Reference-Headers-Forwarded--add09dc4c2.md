---
title: MDN — Forwarded header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Forwarded
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd4ef5772f2e63949b088f1f58ad937aa1ea3aa757ff311a3d93fac58e094c66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — Forwarded header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Proxy servers and tunneling](Web-HTTP-Guides-Proxy_servers_and_tunneling--977f9021ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Forwarded) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/forwarded/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/forwarded/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://datatracker.ietf.org/doc/html/rfc7239`

## Reference text

The HTTP **`Forwarded`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) contains information that may be added by [reverse proxy servers](Web-HTTP-Guides-Proxy_servers_and_tunneling--977f9021ff.md) (load balancers, CDNs, etc.) that would otherwise be altered or lost when proxy servers are involved in the path of the request.

For example, if a client is connecting to a web server through an HTTP proxy (or load balancer), server logs will only contain the IP address, host address, and protocol of the proxy; this header can be used to identify the IP address, host, and protocol, of the original request.
The header is optional and may be added to, modified, or removed, by any of the proxy servers on the path to the server.

This header is used for debugging, statistics, and generating location-dependent content.
By design, it exposes privacy sensitive information, such as the IP address of the client.
Therefore, the user's privacy must be kept in mind when using this header.

The alternative and de-facto standard versions of this header are the [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For), [X-Forwarded-Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Host) and [X-Forwarded-Proto](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Proto) headers.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Forwarded: by=<identifier>;for=<identifier>;host=<host>;proto=<http|https>
```

Directives are `key=value` pairs, separated by a semicolon.

If there are multiple proxy servers between the client and server, they may each specify their own forwarding information.
This can be done by adding a new `Forwarded` header to the end of the header block, or by appending the information to the end of the last `Forwarded` header in a comma-separated list.

## Directives

- `by` *[optional]*
  - : The interface where the request came in to the proxy server.
    The identifier can be:
    - an obfuscated identifier (such as "hidden" or "secret").
      This should be treated as the default.
    - an IP address (v4 or v6, optionally with a port, and ipv6 quoted and enclosed in square brackets)
    - "unknown" when the preceding entity is not known (and you still want to indicate that forwarding of the request was made)

- `for` *[optional]*
  - : The client that initiated the request and subsequent proxies in a chain of proxies.
    The identifier has the same possible values as the `by` directive.
- `host` *[optional]*
  - : The [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) request header field as received by the proxy.
- `proto` *[optional]*
  - : Indicates which protocol was used to make the request (typically "http" or "https").

## Examples

### Using the `Forwarded` header

```http
Forwarded: for="_mdn"

# case insensitive
Forwarded: For="[2001:db8:cafe::17]:4711"

# separated by semicolon
Forwarded: for=192.0.2.60;proto=http;by=203.0.113.43

# Values from multiple proxy servers can be appended using a comma
Forwarded: for=192.0.2.43, for=198.51.100.17
```

### Transitioning from `X-Forwarded-For` to `Forwarded`

If your application, server, or proxy supports the standardized `Forwarded` header, the [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For) header can be replaced.
Note that an IPv6 address is quoted and enclosed in square brackets in `Forwarded` (unlike in the [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For) header).

```http
X-Forwarded-For: 192.0.2.172
Forwarded: for=192.0.2.172

X-Forwarded-For: 192.0.2.43, 2001:db8:cafe::17
Forwarded: for=192.0.2.43, for="[2001:db8:cafe::17]"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Forwarded)

## See also

- [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For)
- [X-Forwarded-Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Host)
- [X-Forwarded-Proto](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Proto)
- [Via](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via) – provides information about the proxy itself, not about the client connecting to it.
