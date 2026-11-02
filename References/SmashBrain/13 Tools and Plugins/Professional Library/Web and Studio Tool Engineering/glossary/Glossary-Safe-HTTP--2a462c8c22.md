---
title: MDN — Safe (HTTP Methods)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Safe/HTTP
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ed368e39c34341e2ad5a4a535f755d96755c47a29ccca5fde72cf8de2138bc4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — Safe (HTTP Methods)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Idempotent](Glossary-Idempotent--1653046f47.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [HEAD request method](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md) · [OPTIONS request method](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) · [POST request method](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Safe/HTTP) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/safe/http/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/safe/http/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An HTTP method is **safe** if it doesn't alter the state of the server. In other words, a method is safe if it leads to a read-only operation. Several common HTTP methods are safe: [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md), or [OPTIONS](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md). All safe methods are also [idempotent](Glossary-Idempotent--1653046f47.md), but not all idempotent methods are safe. For example, [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) and [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) are both idempotent but unsafe.

Even if safe methods have a read-only semantic, servers can alter their state: e.g., they can log or keep statistics. What is important here is that by calling a safe method, the client doesn't request any server change itself, and therefore won't create an unnecessary load or burden for the server. Browsers can call safe methods without fearing to cause any harm to the server; this allows them to perform activities like pre-fetching without risk. Web crawlers also rely on calling safe methods.

Safe methods don't need to serve static files only; a server can generate an answer to a safe method on-the-fly, as long as the generating script guarantees safety: it should not trigger external effects, like triggering an order in an e-commerce website.

It is the responsibility of the application on the server to implement the safe semantic correctly, the web server itself, being Apache, Nginx or IIS, can't enforce it by itself. In particular, an application should not allow [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) requests to alter its state.

A call to a safe method, not changing the state of the server:

```http
GET /pageX.html HTTP/1.1
```

A call to a non-safe method, that may change the state of the server:

```http
POST /pageX.html HTTP/1.1
```

A call to an idempotent but non-safe method:

```http
DELETE /idX/delete HTTP/1.1
```

## See also

- Definition of [safe](https://httpwg.org/specs/rfc9110.html#safe.methods) in the HTTP specification.
- Description of common safe methods: [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md), [HEAD](../web-http/Web-HTTP-Reference-Methods-HEAD--3f1e6df4e6.md), [OPTIONS](../web-http/Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md)
- Description of common unsafe methods: [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), [DELETE](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md), [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md)
