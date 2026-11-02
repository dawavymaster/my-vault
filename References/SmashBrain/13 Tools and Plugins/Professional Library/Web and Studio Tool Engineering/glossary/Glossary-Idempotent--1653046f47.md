---
title: MDN — Idempotent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Idempotent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18676069423eb9248d57fe2e076e2ae0c38356019c958400b52ade608caa8d5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — Idempotent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Safe (HTTP Methods)](Glossary-Safe-HTTP--2a462c8c22.md) · [CONNECT request method](../web-http/Web-HTTP-Reference-Methods-CONNECT--980780a3a1.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [OPTIONS request method](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/idempotent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/idempotent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An HTTP method is **idempotent** if the intended effect on the server of making a single request is the same as the effect of making several identical requests.

The HTTP specification defines several HTTP methods and their semantics, which includes whether they are idempotent or not. All [safe](Glossary-Safe-HTTP--2a462c8c22.md) methods are idempotent, as well as [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) and [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md). The [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) and [PATCH](../web-http/Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md) methods are not guaranteed to be idempotent.

A client can safely retry a request that uses an idempotent method, for example, in cases where there is doubt as to whether the request reached the server. If multiple identical requests happen to reach the server, as long as the method is idempotent, no harm is done.

The HTTP specification only defines idempotency in terms of the _intended_ effect of the client on the server. For example, a `POST` request intends to send data to the server, whereas a `DELETE` request intends to delete a resource on the server. In practice, it falls to the server to make sure the routes it exposes adhere to these semantics.

> [!NOTE]
> While servers are very much encouraged to adhere to the semantics laid out by the HTTP specification, the spec does not mandate it. Nothing is preventing a server in the wild from exposing a non-idempotent endpoint under an idempotent HTTP method, although clients may be surprised.

Also, bear in mind:

- A request with an idempotent method does not necessarily mean that the request has _no_ side effects on the server, only that the client intended none: For example, the server may log the time each request is received.
- The response returned by each request may differ: for example, the first call of a [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) will likely return a [200](../web-http/Web-HTTP-Reference-Status-200--6a89325454.md), while successive ones will likely return a [404](../web-http/Web-HTTP-Reference-Status-404--dad6c1ad7e.md).

## Examples

`GET /pageX HTTP/1.1` is idempotent, because it is a safe (read-only) method. Successive calls may return different data to the client, if the data on the server was updated in the meantime.

`POST /add_row HTTP/1.1` is not idempotent; if it is called several times, it adds several rows:

```http
POST /add_row HTTP/1.1
POST /add_row HTTP/1.1   -> Adds a 2nd row
POST /add_row HTTP/1.1   -> Adds a 3rd row
```

`DELETE /idX/delete HTTP/1.1` is idempotent, even if the returned status code may change between requests:

```http
DELETE /idX/delete HTTP/1.1   -> Returns 200 if idX exists
DELETE /idX/delete HTTP/1.1   -> Returns 404 as it just got deleted
DELETE /idX/delete HTTP/1.1   -> Returns 404
```

## See also

- Definition of [idempotent](https://httpwg.org/specs/rfc9110.html#idempotent.methods) in the HTTP specification.
- Description of common idempotent methods: [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md), [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md), [OPTIONS](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md), [TRACE](../web-http/Web-HTTP-Reference-Methods-TRACE--b02d1d34f0.md)
- Description of common non-idempotent methods: [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), [PATCH](../web-http/Web-HTTP-Reference-Methods-PATCH--09b6a8201b.md), [CONNECT](../web-http/Web-HTTP-Reference-Methods-CONNECT--980780a3a1.md)
