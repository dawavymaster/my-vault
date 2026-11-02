---
title: MDN — MediaKeyStatusMap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b8b3165a6c38b9ea54b6a95d113b0a6c5b2485b6e6f4a3d6c74fb8ba7e441a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — MediaKeyStatusMap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md) · [MediaKeyStatusMap: get() method](Web-API-MediaKeyStatusMap-get--b99a6c982c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeystatusmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeystatusmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaKeyStatusMap`

## Reference text

*[secure context required]*

The **`MediaKeyStatusMap`** interface of the [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md) is a read-only map of media key statuses by key IDs.

## Instance properties

- [MediaKeyStatusMap.size](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/size) *[read-only]*
  - : Returns the number of key/value pairs in the status map.

## Instance methods

- [MediaKeyStatusMap.entries()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/entries)
  - : Returns a new `Iterator` object containing an array of `[key, value]` for each element in the status map, in insertion order.
- [MediaKeyStatusMap.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/forEach)
  - : Calls `callback` once for each key-value pair in the status map, in insertion order. If `argument` is present it will be passed to the callback.
- [MediaKeyStatusMap.get()](Web-API-MediaKeyStatusMap-get--b99a6c982c.md)
  - : Returns the value associated with the given key, or `undefined` if there is none.
- [MediaKeyStatusMap.has()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/has)
  - : Returns a boolean asserting whether a value has been associated with the given key.
- [MediaKeyStatusMap.keys()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/keys)
  - : Returns a new `Iterator` object containing keys for each element in the status map, in insertion order.
- [MediaKeyStatusMap.values()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap/values)
  - : Returns a new `Iterator` object containing values for each element in the status map, in insertion order.
- `MediaKeyStatusMap[Symbol.iterator]()`
  - : Returns a new `Iterator` object containing an array of `[key, value]` for each element in the status map, in insertion order.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyStatusMap)
