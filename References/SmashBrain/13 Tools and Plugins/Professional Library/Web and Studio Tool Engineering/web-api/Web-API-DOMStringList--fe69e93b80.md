---
title: MDN — DOMStringList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 85f29936a108aa02f681d42e8120232d22399984fa054d21cb08ce6d75c3c5ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — DOMStringList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [Location](Web-API-Location--bc5c94c778.md) · [Location: ancestorOrigins property](Web-API-Location-ancestorOrigins--bb39671a4d.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domstringlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domstringlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMStringList`

## Reference text

*[worker availability: see upstream page]*

The **`DOMStringList`** interface is a legacy type returned by some APIs and represents a non-modifiable list of strings (`DOMString`).

This interface was an [attempt to create an unmodifiable list](https://stackoverflow.com/questions/74630989/why-use-domstringlist-rather-than-an-array/74641156#74641156) and only continues to be supported to not break code that's already using it. Modern APIs represent list structures using types based on JavaScript [arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), thus making many array methods available, and at the same time imposing additional semantics on their usage (such as making their items read-only).

These historical reasons do not mean that you as a developer should avoid `DOMStringList`. You don't create `DOMStringList` objects yourself, but you get them from APIs such as `Location.ancestorOrigins`, and these APIs are not deprecated. However, be careful of the semantic differences from a real array.

This interface is used in [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md) and in the [Location](Web-API-Location--bc5c94c778.md) API:

- [IDBDatabase.objectStoreNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBDatabase/objectStoreNames)
- [IDBObjectStore.indexNames](https://developer.mozilla.org/en-US/docs/Web/API/IDBObjectStore/indexNames)
- [Location.ancestorOrigins](Web-API-Location-ancestorOrigins--bb39671a4d.md)

## Instance properties

- [DOMStringList.length](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList/length) *[read-only]*
  - : Returns the size of the list.

## Instance methods

- [DOMStringList.item()](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList/item)
  - : Returns a string from the list with the given index.
- [DOMStringList.contains()](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList/contains)
  - : Returns a boolean indicating whether the given string is in the list.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMStringList)
