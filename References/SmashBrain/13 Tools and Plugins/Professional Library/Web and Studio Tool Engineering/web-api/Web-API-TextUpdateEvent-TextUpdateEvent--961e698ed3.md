---
title: 'MDN — TextUpdateEvent: TextUpdateEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/TextUpdateEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4cc66f8506561b56b320e2525708a0bcebba1ddfb36d32a35ffc47de88ae7e6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
upstream_status:
- experimental
---

# MDN — TextUpdateEvent: TextUpdateEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TextUpdateEvent](Web-API-TextUpdateEvent--422b2d3e86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/TextUpdateEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textupdateevent/textupdateevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textupdateevent/textupdateevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.TextUpdateEvent.TextUpdateEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/TextUpdateEvent)

The **`TextUpdateEvent()`** constructor returns a new [TextUpdateEvent](Web-API-TextUpdateEvent--422b2d3e86.md) object.

## Syntax

```js-nolint
new TextUpdateEvent(type)
new TextUpdateEvent(type, options)
```

### Parameters

- `type`
  - : A string representing the type of the event. Possible values: `"textupdate"`.
- `options` *[optional]*
  - : An optional object with the following properties:
    - `updateRangeStart`
      - : A number representing the offset of the first character within the editable region text that needs to be updated.
    - `updateRangeEnd`
      - : A number representing the offset of the last character within the editable region text that needs to be updated.
    - `text`
      - : A string representing the text that needs to be inserted.
    - `selectionStart`
      - : A number representing the offset of the selection start within the editable region text.
    - `selectionEnd`
      - : A number representing the offset of the selection end within the editable region text.
    - `compositionStart`
      - : A number representing the offset of the start of the composition within the editable region text.
    - `compositionEnd`
      - : A number representing the offset of the end of the composition within the editable region text.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/TextUpdateEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextUpdateEvent/TextUpdateEvent)

## See also

- The [TextUpdateEvent](Web-API-TextUpdateEvent--422b2d3e86.md) interface it belongs to.
