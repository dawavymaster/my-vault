---
title: MDN — NamedNodeMap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1dbc441da130e44a2d4f64f37f88e642e3c1cb388653fa5e311a28ffc589872f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — NamedNodeMap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Node](Web-API-Node--b814dc1657.md) · [NodeList](Web-API-NodeList--2c2c092e66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/namednodemap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/namednodemap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NamedNodeMap`

## Reference text

The **`NamedNodeMap`** interface represents a collection of [Attr](Web-API-Attr--cccf5b5864.md) objects. Objects inside a `NamedNodeMap` are not in any particular order, unlike [NodeList](Web-API-NodeList--2c2c092e66.md), although they may be accessed by an index as in an array.

A `NamedNodeMap` object is _live_ and will thus be auto-updated if changes are made to its contents internally or elsewhere.

> [!NOTE]
> Although called `NamedNodeMap`, this interface doesn't deal with [Node](Web-API-Node--b814dc1657.md) objects but with [Attr](Web-API-Attr--cccf5b5864.md) objects, which are a specialized class of [Node](Web-API-Node--b814dc1657.md) objects.

## Instance properties

_This interface doesn't inherit any property._

- [NamedNodeMap.length](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/length) *[read-only]*
  - : Returns the number of objects in the map.

## Instance methods

_This interface doesn't inherit any method._

- [NamedNodeMap.getNamedItem()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/getNamedItem)
  - : Returns an [Attr](Web-API-Attr--cccf5b5864.md), corresponding to the given name.
- [NamedNodeMap.setNamedItem()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/setNamedItem)
  - : Replaces, or adds, the [Attr](Web-API-Attr--cccf5b5864.md) identified in the map by the given name.
- [NamedNodeMap.removeNamedItem()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/removeNamedItem)
  - : Removes the [Attr](Web-API-Attr--cccf5b5864.md) identified by the given map.
- [NamedNodeMap.item()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/item)
  - : Returns the [Attr](Web-API-Attr--cccf5b5864.md) at the given index, or `null` if the index is higher or equal to the number of nodes.
- [NamedNodeMap.getNamedItemNS()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/getNamedItemNS)
  - : Returns an [Attr](Web-API-Attr--cccf5b5864.md) identified by a namespace and related local name.
- [NamedNodeMap.setNamedItemNS()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/setNamedItemNS)
  - : Replaces, or adds, the [Attr](Web-API-Attr--cccf5b5864.md) identified in the map by the given namespace and related local name.
- [NamedNodeMap.removeNamedItemNS()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/removeNamedItemNS)
  - : Removes the [Attr](Web-API-Attr--cccf5b5864.md) identified by the given namespace and related local name.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap)

## See also

- [Element.attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes)
