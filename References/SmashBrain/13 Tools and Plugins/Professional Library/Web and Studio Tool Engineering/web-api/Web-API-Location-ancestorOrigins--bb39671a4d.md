---
title: 'MDN — Location: ancestorOrigins property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Location/ancestorOrigins
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33efdcd05434a54757ec35523ed803c393f2c91ef02a58e5e46b3fe6e0334912
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Location: ancestorOrigins property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMStringList](Web-API-DOMStringList--fe69e93b80.md) · [Location](Web-API-Location--bc5c94c778.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Location/ancestorOrigins) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/ancestororigins/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/location/ancestororigins/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Location.ancestorOrigins`

## Reference text

The **`ancestorOrigins`** read-only
property of the [Location](Web-API-Location--bc5c94c778.md) interface is a static
[DOMStringList](Web-API-DOMStringList--fe69e93b80.md) containing, in reverse order, the origins of all ancestor
browsing contexts of the document associated with the given [Location](Web-API-Location--bc5c94c778.md)
object.

You can use `location.ancestorOrigins` in the script for a document to
determine, for example, whenever the document is being framed by a site which you don't
expect it to be framed by. You can also use it to vary the behavior of the document
based on what site or list of sites is framing it.

> [!NOTE]
> The [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute of an embedding `<iframe>` affects this list. Setting `referrerpolicy` to `no-referrer`, or to `same-origin` when the framed document is cross-origin, redacts the origin of the document containing the `<iframe>` from the `ancestorOrigins` list of the framed document. The origin is replaced with an opaque origin, which serializes as `"null"`.

## Value

A [DOMStringList](Web-API-DOMStringList--fe69e93b80.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location/ancestorOrigins)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Location/ancestorOrigins)
