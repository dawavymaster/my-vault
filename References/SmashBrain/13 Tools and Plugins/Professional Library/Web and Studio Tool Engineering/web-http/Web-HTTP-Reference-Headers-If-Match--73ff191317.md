---
title: MDN — If-Match header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13685189feb7df47f9c764c07e6513a6a40aeb6ba976b29bb077f4b5c7e7d493
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — If-Match header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [ETag header](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) · [If-Modified-Since header](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) · [If-Unmodified-Since header](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) · [Range header](Web-HTTP-Reference-Headers-Range--12573fa401.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/if-match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.If-Match`

## Reference text

The HTTP **`If-Match`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) makes a request [conditional](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md).
A server will return resources for [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) methods, or upload resource for [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) and other non-safe methods, only if the resource matches one of the [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) values in the `If-Match` request header.
If the conditional does not match, the [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response is returned instead.

The comparison with the stored [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) uses the _strong comparison algorithm_, meaning two files are considered identical byte-by-byte.
If a listed `ETag` has the `W/` prefix indicating a weak entity tag, this comparison algorithm will never match it.

There are two common use cases:

- For [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) and [HEAD](Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) methods, used in combination with a [Range](Web-HTTP-Reference-Headers-Range--12573fa401.md) header, it can guarantee that the new ranges requested
  come from the same resource as the previous one.
- For other methods, and in particular for [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), `If-Match` can be used to prevent the [lost update problem](https://www.w3.org/1999/04/Editing/#3.1).
  It can check if the modification of a resource that the user wants to upload will not override another change that has been done since the original resource was fetched.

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
If-Match: <etag_value>
If-Match: <etag_value>, <etag_value>, …
```

## Directives

- `<etag_value>`
  - : Entity tags uniquely representing the requested resources.
    They are a string of [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters placed between double quotes (like `"675af34563dc-tr34"`).
    They may be prefixed by `W/` to indicate that they are 'weak', i.e., that they represent the resource semantically but not byte-by-byte.
    However, in an `If-Match` header, weak entity tags will never match.
- `*`
  - : The asterisk is a special value representing any resource.
    Note that this must match as `false` if the origin server does not have a current representation for the target resource.

## Examples

```http
If-Match: "bfc13a64729c4290ef5b2c2730249c88ca92d82d"

If-Match: "67ab43", "54ed21", "7892dd"

If-Match: *
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Match)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Match)

## See also

- [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md)
- [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md), [If-Modified-Since](Web-HTTP-Reference-Headers-If-Modified-Since--82ccaab1f8.md), [If-Unmodified-Since](Web-HTTP-Reference-Headers-If-Unmodified-Since--ec9733c636.md) conditional request headers
- [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md)
