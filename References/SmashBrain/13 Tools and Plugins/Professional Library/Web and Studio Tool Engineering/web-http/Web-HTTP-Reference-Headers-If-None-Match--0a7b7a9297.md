---
title: MDN — If-None-Match header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48691500c0b926ea8f05c2e27b882a8b1472c9d5fe8e10cc9711b831417670cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — If-None-Match header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-Modified-Since header](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) · [If-Unmodified-Since header](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) · [GET request method](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-none-match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-none-match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.If-None-Match`

## Reference text

The HTTP **`If-None-Match`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) makes a request [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
The server returns the requested resource in [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) methods with a [200](Web-HTTP-Reference-Status-200--6a89325454.md) status, only if it doesn't have an [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) matching the ones in the `If-None-Match` header.
For other methods, the request will be processed only if the eventually existing resource's [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) doesn't match any of the values listed.

When the condition fails for [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) methods, the server must return a [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md) and any of the following header fields that would have been sent in a 200 response to the same request: `Cache-Control`, `Content-Location`, `Date`, `ETag`, `Expires`, and `Vary`.
For methods that apply server-side changes, the [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) is used when the condition fails.

The comparison with the stored ETag uses the _weak comparison algorithm_, meaning two files are considered identical if the content is equivalent — they don't have to be identical byte-by-byte.
For example, two pages that differ by their creation date in the footer would still be considered identical.

When used in combination with [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), `If-None-Match` has precedence if the server supports it.

There are two common cases for using `If-None-Match` in requests:

- For [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) methods, to update a cached entity that has an associated ETag.
- For other methods, and in particular for [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), `If-None-Match` used with the `*` value can be used to save a file only if it does not already exist, guaranteeing that the upload won't accidentally overwrite another upload and lose the data of the previous `PUT`; this problem is a variation of the [lost update problem](https://www.w3.org/1999/04/Editing/#3.1).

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
If-None-Match: "<etag_value>"
If-None-Match: "<etag_value>", "<etag_value>", …
If-None-Match: *
```

## Directives

- `<etag_value>`
  - : Entity tags uniquely representing the requested resources. They are a string of [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters placed between double quotes (Like `"675af34563dc-tr34"`) and may be prefixed by `W/` to indicate that the weak comparison algorithm should be used (this is useless with `If-None-Match` as it only uses that algorithm).
- `*`
  - : The asterisk is a special value representing any resource. They are only useful when uploading a resource, usually with [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), to check if another resource with the identity has already been uploaded before.

## Examples

```http
If-None-Match: "bfc13a64729c4290ef5b2c2730249c88ca92d82d"

If-None-Match: W/"67ab43", "54ed21", "7892dd"

If-None-Match: *
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match)

## See also

- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) conditional request headers
- [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response status codes
