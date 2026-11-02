---
title: MDN — TouchList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TouchList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e503abb20e4a1efaecdd5d573311fc29acf61b512a6e245f9356390a8c84057f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 213
---

# MDN — TouchList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Touch](Web-API-Touch--46f490316e.md) · [TouchEvent: targetTouches property](Web-API-TouchEvent-targetTouches--540ae7c2b7.md) · [Touch events](Web-API-Touch_events--71ec322369.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TouchList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/touchlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TouchList`

## Reference text

The **`TouchList`** interface represents a list of contact points on a touch surface. For example, if the user has three fingers on the touch surface (such as a screen or trackpad), the corresponding `TouchList` object would have one [Touch](Web-API-Touch--46f490316e.md) object for each finger, for a total of three entries.

This interface was an [attempt to create an unmodifiable list](https://stackoverflow.com/questions/74630989/why-use-domstringlist-rather-than-an-array/74641156#74641156) and only continues to be supported to not break code that's already using it. Modern APIs represent list structures using types based on JavaScript [arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), thus making many array methods available, and at the same time imposing additional semantics on their usage (such as making their items read-only).

These historical reasons do not mean that you as a developer should avoid `TouchList`. You don't create `TouchList` objects yourself, but you get them from APIs such as [TouchEvent.targetTouches](Web-API-TouchEvent-targetTouches--540ae7c2b7.md), and these APIs are not deprecated. However, be careful of the semantic differences from a real array.

## Instance properties

- [TouchList.length](https://developer.mozilla.org/en-US/docs/Web/API/TouchList/length) *[read-only]*
  - : The number of [Touch](Web-API-Touch--46f490316e.md) objects in the `TouchList`.

## Instance methods

- [TouchList.item()](https://developer.mozilla.org/en-US/docs/Web/API/TouchList/item)
  - : Returns the [Touch](Web-API-Touch--46f490316e.md) object at the specified index in the list.

## Example

See the [example on the main Touch events article](Web-API-Touch_events--71ec322369.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TouchList)

## See also

- [Touch events](Web-API-Touch_events--71ec322369.md)
- [Document.createTouchList()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTouchList)
