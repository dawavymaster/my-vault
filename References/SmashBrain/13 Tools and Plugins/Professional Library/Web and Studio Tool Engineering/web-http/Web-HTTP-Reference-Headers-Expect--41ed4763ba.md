---
title: MDN — Expect header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Expect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02753a0e3dac3d5b2af3b2b8c94597f5e48058a5a70d652fc39d7bce6eb48562
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 274
---

# MDN — Expect header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md) · [417 Expectation Failed](Web-HTTP-Reference-Status-417--0882fc1c37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Expect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/expect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/expect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- spec-urls: `https://www.rfc-editor.org/info/rfc9110/#field.expect`

## Reference text

The HTTP **`Expect`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) indicates that there are expectations that need to be met by the server in order to handle the complete request successfully.

When a request has an `Expect: 100-continue` header, a server sends a [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md) response to indicate that the server is ready or capable of receiving the rest of the request content.
Waiting for a `100` response can be helpful if a client anticipates that an error is likely, for example, when sending state-changing operations without previously verified authentication credentials.

A [417 Expectation Failed](Web-HTTP-Reference-Status-417--0882fc1c37.md) response is returned if the server cannot meet the expectation, or any other status otherwise (e.g., a [4XX](Web-HTTP-Reference-Status--c471266999.md) status for a client error, or a [2XX](Web-HTTP-Reference-Status--c471266999.md) status if the request can be resolved successfully without further processing).

None of the more common browsers send the `Expect` header, but some clients (command-line tools) do so by default.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Expect: 100-continue
```

## Directives

There is only one defined expectation:

- `100-continue`
  - : Informs recipients that the client is about to send a (presumably large) message body in this request and wishes to receive a [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md) interim response.

## Examples

### Large message body

A client sends a request with `Expect` header and waits for the server to respond before sending the message body.

```http
PUT /somewhere/fun HTTP/1.1
Host: origin.example.com
Content-Type: video/h264
Content-Length: 1234567890987
Expect: 100-continue
```

The server checks the headers and generates the response, where a [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md) instructs the client to send the message body:

```http
HTTP/1.1 100 Continue
```

The client completes the request by sending the actual data:

```http
[Video data as content for PUT request]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Expect)

## See also

- [417 Expectation Failed](Web-HTTP-Reference-Status-417--0882fc1c37.md)
- [100 Continue](Web-HTTP-Reference-Status-100--e6fa5924f1.md)
