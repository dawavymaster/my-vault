---
title: MDN — 502 Bad Gateway
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/502
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18e80eb8530c0c5990f758efcebd23c63b16c6d37acae10443e82989af0d33a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — 502 Bad Gateway

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [500 Internal Server Error](Web-HTTP-Reference-Status-500--442dc34299.md) · [504 Gateway Timeout](Web-HTTP-Reference-Status-504--acc3ef3bf0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/502) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/502/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/502/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#status.502`

## Reference text

The HTTP **`502 Bad Gateway`** [server error response](Web-HTTP-Reference-Status--c471266999.md) status code indicates that a server was acting as a gateway or [proxy](https://developer.mozilla.org/en-US/docs/Glossary/Proxy_server) and that it received an invalid response from the upstream server.

This response is similar to a [500 Internal Server Error](Web-HTTP-Reference-Status-500--442dc34299.md) response in the sense that it is a generic "catch-all" for server errors.
The difference is that it is specific to the point in the request chain that the error has occurred.
If the origin server sends a valid HTTP error response to the gateway, the response should be passed on to the client instead of a `502` to make the failure reason transparent.
If the proxy or gateway did not receive any HTTP response from the origin, it instead sends a [504 Gateway Timeout](Web-HTTP-Reference-Status-504--acc3ef3bf0.md) to the client.

There are many causes of `502` errors, and fixing such problems probably requires investigation by server owners or administrators.
Exceptions are client networking errors, particularly if the service works for other visitors, and if clients use VPNs or other custom networking setups.
In such cases, clients should check network settings, firewall setup, proxy settings, DNS configuration, etc.

## Status

```http
502 Bad Gateway
```

## Examples

### 502 gateway error response

The following request tries to fetch a webpage, but receives a `502` response in return.
The response body contains a page describing the server state with a link to a support page for visitors.

```http
GET /highlights HTTP/1.1
Host: example.com
User-Agent: curl/8.6.0
Accept: */*
```

```http
HTTP/1.1 502 Bad Gateway
Content-Type: text/html;
Content-Length: 123

<!doctype html>
<html lang="en">
<head>
  <title>502 Bad Gateway</title>
</head>
<body>
  <h1>Bad Gateway</h1>
  <p>The server was unable to complete your request. Please try again later.</p>
  <p>If this problem persists, please <a href="https://example.com/support">contact support</a>.</p>
</body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/502)

## See also

- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [504 Gateway Timeout](Web-HTTP-Reference-Status-504--acc3ef3bf0.md)
