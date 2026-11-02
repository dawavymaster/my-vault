---
title: MDN — SVGNumberList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f789c1e88bcab0b8193cf390acf13c39783f262eb957ded5535b95d3c33bdcd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — SVGNumberList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGNumberList: insertItemBefore() method](Web-API-SVGNumberList-insertItemBefore--86c34a86cc.md) · [SVGNumberList: replaceItem() method](Web-API-SVGNumberList-replaceItem--da472e662f.md) · [Property accessors](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgnumberlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgnumberlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGNumberList`

## Reference text

The **`SVGNumberList`** interface defines a list of numbers.

An `SVGNumberList` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

An `SVGNumberList` object is indexable and can be accessed like an array using [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). Reading an index is equivalent to calling [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/getItem). Assigning to an index is equivalent to calling [replaceItem()](Web-API-SVGNumberList-replaceItem--da472e662f.md), including the exceptions it throws.

## Instance properties

- [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/length) *[read-only]*
  - : The number of items in the list.
- [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/numberOfItems) *[read-only]*
  - : The number of items in the list.

## Instance methods

- [appendItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/appendItem)
  - : Inserts a new item at the end of the list.
- [clear()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/clear)
  - : Clears all existing items from the list, with the result being an empty list.
- [initialize()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/initialize)
  - : Clears all existing items from the list and re-initializes the list to hold the single item specified by the parameter.
- [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/getItem)
  - : Returns the specified item from the list.
- [insertItemBefore()](Web-API-SVGNumberList-insertItemBefore--86c34a86cc.md)
  - : Inserts a new item into the list at the specified position.
- [removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList/removeItem)
  - : Removes an existing item from the list.
- [replaceItem()](Web-API-SVGNumberList-replaceItem--da472e662f.md)
  - : Replaces an existing item in the list with a new item.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumberList)
