---
title: MDN — ETag header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 41113bc7a56d057f41eedeb349287b1813b77d322d82e52a99b6abebf8bdc87b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 517
---

# MDN — ETag header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP caching](Web-HTTP-Guides-Caching--c7a858d8c2.md) · [HTTP conditional requests](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) · [Accept-Ranges header](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) · [If-Match header](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) · [If-None-Match header](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) · [POST request method](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/etag/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/etag/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.ETag`

## Reference text

The HTTP **`ETag`** (entity tag) [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is an identifier for a specific version of a resource.
It lets [caches](Web-HTTP-Guides-Caching--c7a858d8c2.md) be more efficient and save bandwidth, as a web server does not need to resend a full response if the content has not changed.
Additionally, ETags help to prevent simultaneous updates of a resource from overwriting each other (["mid-air collisions"](#avoiding_mid-air_collisions)).

If the resource at a given URL changes, a new `ETag` value _must_ be generated.
A comparison of them can determine whether two representations of a resource are the same.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header), [Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
ETag: W/"<etag_value>"
ETag: "<etag_value>"
```

## Directives

- `W/` *[optional]*
  - : `W/` (case-sensitive) indicates that a [weak validator](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) is used.
    Weak ETags are easy to generate, but are far less useful for comparisons.
    Strong validators are ideal for comparisons but can be very difficult to generate efficiently.
    Weak `ETag` values of two representations of the same resources might be semantically equivalent, but not byte-for-byte identical.
    This means weak ETags prevent caching when [byte range requests](Web-HTTP-Reference-Headers-Accept-Ranges--d9a5c4de4f.md) are used, but strong ETags mean range requests can still be cached.
- `<etag_value>`
  - : Entity tag that uniquely represents the requested resource. It is a string of [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters placed between double quotes, like `"675af34563dc-tr34"`.
    The method by which `ETag` values are generated is not specified.
    Typically, the ETag value is a hash of the content, a hash of the last modification timestamp, or just a revision number.
    For example, a wiki engine can use a hexadecimal hash of the documentation article content.

## Examples

```http
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
ETag: W/"0815"
```

### Avoiding mid-air collisions

With the help of the `ETag` and the [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) headers, you can detect mid-air edit collisions (conflicts).

For example, when editing a wiki, the current wiki content may be hashed and put into an `ETag` header in the response:

```http
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
```

When saving changes to a wiki page (posting data), the [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request
will contain the [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md) header containing the `ETag`
values to check freshness against.

```http
If-Match: "33a64df551425fcc55e4d42a148795d9f25f89d4"
```

If the hashes don't match, it means that the document has been edited in-between and a
[412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) error is thrown.

### Caching of unchanged resources

Another typical use of the `ETag` header is to cache resources that are unchanged.
If a user visits a given URL again (that has an `ETag` set), and it is _stale_ (too old to be considered usable), the client will send the value of its `ETag` along in an [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) header field:

```http
If-None-Match: "33a64df551425fcc55e4d42a148795d9f25f89d4"
```

The server compares the client's `ETag` (sent with `If-None-Match`) with the `ETag` for its current version of the resource, and if both values match (that is, the resource has not changed), the server sends back a [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md) status, without a body, which tells the client that the cached version of the response is still good to use (_fresh_).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag)

## See also

- [If-Match](Web-HTTP-Reference-Headers-If-Match--73ff191317.md), [If-None-Match](Web-HTTP-Reference-Headers-If-None-Match--0a7b7a9297.md) headers
- [304 Not Modified](Web-HTTP-Reference-Status-304--20b448d92b.md), [412 Precondition Failed](Web-HTTP-Reference-Status-412--28782c6902.md) response status codes
- [W3C Note: Editing the Web – Detecting the Lost Update Problem Using Unreserved Checkout](https://www.w3.org/1999/04/Editing/)
