---
title: MDN — Server header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd092de25615c3ce5dd5fdf85fec14409b7b10b0e49aa6267155a586177a7c62
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — Server header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) · [User-Agent header](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/server/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/server/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Server`

## Reference text

The HTTP **`Server`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) describes the software used by the origin server that handled the request and generated a response.

The benefits of advertising the server type and version via this header are that it helps with analytics and identifying how widespread specific interoperability issues are.
Historically, clients have used the server version information to avoid known limitations, such as inconsistent support for [range requests](Web-HTTP-Guides-Range_requests--e850143ec2.md) in specific software versions.

> [!WARNING]
> The presence of this header in responses, especially when it contains fine-grained implementation details about server software, may make known vulnerabilities easier to detect.

Too much detail in the `Server` header is not advised for response latency and the security reason mentioned above.
It's debatable whether obscuring the information in this header provides much benefit because fingerprinting server software is possible via other means.
In general, a more robust approach to server security is to ensure software is regularly updated or patched against known vulnerabilities instead.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Server: <product>
```

## Directives

- `<product>`
  - : A name of the software or the product that handled the request.
    Usually in a format similar to [User-Agent](Web-HTTP-Reference-Headers-User-Agent--bbcdf139e1.md).

## Examples

```http
Server: Apache/2.4.1 (Unix)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server)

## See also

- [Allow](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Allow)
- [HTTP Observatory](https://developer.mozilla.org/en-US/observatory)
- [Prevent information disclosure via HTTP headers](https://owasp.github.io/www-project-secure-headers/best-practices/#prevent-information-disclosure-via-http-headers) - OWASP Secure Headers Project
