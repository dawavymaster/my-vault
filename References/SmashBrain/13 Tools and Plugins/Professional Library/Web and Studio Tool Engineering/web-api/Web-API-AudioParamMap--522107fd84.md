---
title: MDN — AudioParamMap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioParamMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7fff29b19f441016888e3efeb636c8b91333896ba37a5e215fc96320093d0f06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — AudioParamMap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioParam](Web-API-AudioParam--969f837bc1.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) · [Map.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-forEach--35fd6a8e60.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioParamMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparammap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioparammap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioParamMap`

## Reference text

The **`AudioParamMap`** interface of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) represents an iterable and read-only set of multiple audio parameters.

An `AudioParamMap` instance is a read-only [`Map`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is the name string for a parameter, and the corresponding value is an [AudioParam](Web-API-AudioParam--969f837bc1.md) containing the value of that parameter.

## Instance properties

The following methods are available to all read-only [`Map`-like objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) (the below links are to the [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) global object reference page).

- [size](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/size)
  - : Returns the number of entries in the map.

## Instance methods

The following methods are available to all read-only [`Map`-like objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) (the below links are to the [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) global object reference page).

- [entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/entries)
  - : Returns a new [iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that yields entries in `[key, value]` pairs in the map in insertion order.
- [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-forEach--35fd6a8e60.md)
  - : Calls a provided [callback function](https://developer.mozilla.org/en-US/docs/Glossary/callback%20function) once for each value and key present in the map, in insertion order.
- [get()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/get)
  - : Returns the [AudioParam](Web-API-AudioParam--969f837bc1.md) value associated with the string key, or `undefined` if there is none.
- [has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/has)
  - : Returns a [boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether a key is present in the map or not.
- [keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/keys)
  - : Returns a new iterator object that yields the string keys in the map in insertion order.
- [values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/values)
  - : Returns a new iterator object that yields the [AudioParam](Web-API-AudioParam--969f837bc1.md) values in the map in insertion order.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParamMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioParamMap)
