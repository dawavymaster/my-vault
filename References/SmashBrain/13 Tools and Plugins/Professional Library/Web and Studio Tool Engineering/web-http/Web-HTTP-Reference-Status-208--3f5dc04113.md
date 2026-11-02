---
title: MDN — 208 Already Reported
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/208
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37a7f50ced7411da2bd370b992229e75f8a8e447e1fc66c1df8b8a5d3264682d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — 208 Already Reported

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md) · [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md) · [200 OK](Web-HTTP-Reference-Status-200--6a89325454.md) · [207 Multi-Status](Web-HTTP-Reference-Status-207--405879f971.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/208) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/208/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/status/208/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-status-code`
- spec-urls: `https://www.rfc-editor.org/info/rfc5842/#section-7.1`

## Reference text

The HTTP **`208 Already Reported`** [successful response](Web-HTTP-Reference-Status--c471266999.md) status code is used in a [207 Multi-Status](Web-HTTP-Reference-Status-207--405879f971.md) response to save space and avoid conflicts.
This response is used exclusively in the context of Web Distributed Authoring and Versioning ([WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV)).

If the same resource is requested several times (for example, as part of a collection) with different paths, only the first one is reported with [200](Web-HTTP-Reference-Status-200--6a89325454.md).
Responses for all other bindings will report with this `208` status code, so no conflicts are created and the response stays shorter.

> [!NOTE]
> The ability to _bind_ a resource to several paths is an extension to the [WebDAV](https://developer.mozilla.org/en-US/docs/Glossary/WebDAV) protocol (it may be received by web applications accessing a WebDAV server).
> Browsers accessing web pages will never encounter this status code.

## Status

```http
208 Already Reported
```

## Examples

### Receiving a `208` in a `207 Multi-Status` response

The following is a sample `207 Multi-Status` response from a WebDAV server, which includes a `208` response.
Notice the `208` in the last `<D:status>` element, which indicates that the resource named `Loop Demo` has been reported earlier in the `207` response.

```http
HTTP/1.1 207 Multi-Status
Content-Type: application/xml; charset="utf-8"
Content-Length: 1241

<?xml version="1.0" encoding="utf-8" ?>
<D:multistatus xmlns:D="DAV:">
  <D:response>
    <D:href>http://www.example.com/Coll/</D:href>
    <D:propstat>
      <D:prop>
        <D:displayname>Loop Demo</D:displayname>
        <D:resource-id>
          <D:href>urn:uuid:f81d4fae-7dec-11d0-a765-00a0c91e6bf8</D:href>
        </D:resource-id>
      </D:prop>
      <D:status>HTTP/1.1 200 OK</D:status>
    </D:propstat>
  </D:response>
  <D:response>
    <D:href>http://www.example.com/Coll/Foo</D:href>
    <D:propstat>
      <D:prop>
        <D:displayname>Bird Inventory</D:displayname>
        <D:resource-id>
          <D:href>urn:uuid:f81d4fae-7dec-11d0-a765-00a0c91e6bf9</D:href>
        </D:resource-id>
      </D:prop>
      <D:status>HTTP/1.1 200 OK</D:status>
    </D:propstat>
  </D:response>
  <D:response>
    <D:href>http://www.example.com/Coll/Bar</D:href>
    <D:propstat>
      <D:prop>
        <D:displayname>Loop Demo</D:displayname>
        <D:resource-id>
          <D:href>urn:uuid:f81d4fae-7dec-11d0-a765-00a0c91e6bf8</D:href>
        </D:resource-id>
      </D:prop>
      <D:status>HTTP/1.1 208 Already Reported</D:status>
    </D:propstat>
  </D:response>
</D:multistatus>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/208)

## See also

- [200](Web-HTTP-Reference-Status-200--6a89325454.md)
- [508 Loop Detected](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/508)
- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
