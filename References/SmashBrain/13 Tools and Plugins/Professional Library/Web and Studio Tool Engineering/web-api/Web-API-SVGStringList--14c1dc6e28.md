---
title: MDN — SVGStringList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 777d86aa538976290daf946b3ac1dd2e17bde433afdd8dca2193c499d265be99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — SVGStringList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGStringList: insertItemBefore() method](Web-API-SVGStringList-insertItemBefore--262c387e89.md) · [SVGStringList: replaceItem() method](Web-API-SVGStringList-replaceItem--3d3b6dd713.md) · [Property accessors](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstringlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstringlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGStringList`

## Reference text

The **`SVGStringList`** interface defines a list of strings.

An `SVGStringList` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

An `SVGStringList` object is indexable and can be accessed like an array using [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). Reading an index is equivalent to calling [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/getItem). Assigning to an index is equivalent to calling [replaceItem()](Web-API-SVGStringList-replaceItem--3d3b6dd713.md), including the exceptions it throws.

## Instance properties

- [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/length) *[read-only]*
  - : The number of items in the list.
- [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/numberOfItems) *[read-only]*
  - : The number of items in the list.

## Instance methods

- [appendItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/appendItem)
  - : Inserts a new item at the end of the list.
- [clear()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/clear)
  - : Clears all existing items from the list, with the result being an empty list.
- [initialize()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/initialize)
  - : Clears all existing items from the list and re-initializes the list to hold the single item specified by the parameter.
- [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/getItem)
  - : Returns the specified item from the list.
- [insertItemBefore()](Web-API-SVGStringList-insertItemBefore--262c387e89.md)
  - : Inserts a new item into the list at the specified position.
- [removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/removeItem)
  - : Removes an existing item from the list.
- [replaceItem()](Web-API-SVGStringList-replaceItem--3d3b6dd713.md)
  - : Replaces an existing item in the list with a new item.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList)
