---
title: 'MDN — BufferedChangeEvent: BufferedChangeEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BufferedChangeEvent/BufferedChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 716818c0c5ace4d1c35667063b85b09a2c92cf46ba9023f91f630ceb5f283254
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
upstream_status:
- experimental
---

# MDN — BufferedChangeEvent: BufferedChangeEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md) · [TimeRanges](Web-API-TimeRanges--cc32094c79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BufferedChangeEvent/BufferedChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bufferedchangeevent/bufferedchangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bufferedchangeevent/bufferedchangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.BufferedChangeEvent.BufferedChangeEvent`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BufferedChangeEvent/BufferedChangeEvent)

The **`BufferedChangeEvent()`** constructor of the [BufferedChangeEvent](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md) interface creates a new `BufferedChangeEvent` object instance.

## Syntax

```js-nolint
new BufferedChangeEvent(type, options)
```

### Parameters

- `type`
  - : A string representing the type of event. In the case of `BufferedChangeEvent` this is always `bufferedchange`.
- `options` *[optional]*
  - : An object that, _in addition to the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, has the following properties:

    > [!NOTE]
    > Although the spec marks `options` as optional, Safari (currently the only implementation) throws a `TypeError` if the argument is omitted entirely. Passing an empty object (`{}`) works correctly.
    - `addedRanges` *[optional]*
      - : A [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object representing the time ranges added to the buffer.
    - `removedRanges` *[optional]*
      - : A [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object representing the time ranges removed from the buffer.

### Return value

A new [BufferedChangeEvent](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md) object instance.

## Examples

### Inspecting a bufferedchange event

The `BufferedChangeEvent()` constructor isn't generally called manually. When a [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md)'s `bufferedchange` event fires (meaning its buffered ranges change), the browser will construct a `BufferedChangeEvent` object to use as the event object.

The event's properties describe what changed:

```js
sourceBuffer.addEventListener("bufferedchange", (event) => {
  console.log(event instanceof BufferedChangeEvent); // true
  console.log(event.type); // "bufferedchange"
  console.log(event.addedRanges); // TimeRanges — ranges added to the buffer
  console.log(event.removedRanges); // TimeRanges — ranges removed from the buffer
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BufferedChangeEvent/BufferedChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BufferedChangeEvent/BufferedChangeEvent)

## See also

- [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md)
- [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) event
