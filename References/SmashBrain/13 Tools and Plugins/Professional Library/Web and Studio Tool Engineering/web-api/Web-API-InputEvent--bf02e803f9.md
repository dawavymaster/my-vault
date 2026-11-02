---
title: MDN — InputEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InputEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cdfe0a67389df4ea0eb072e99b978d23d3aebc377daef7c9ed5c894fce9f0cc7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — InputEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) · [Element: beforeinput event](Web-API-Element-beforeinput_event--12027d4ebf.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [Event](Web-API-Event--dafe6b375e.md) · [InputEvent: getTargetRanges() method](Web-API-InputEvent-getTargetRanges--16a1b4586f.md) · [StaticRange](Web-API-StaticRange--bf584c6670.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/inputevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.InputEvent`

## Reference text

The **`InputEvent`** interface represents an event notifying the user of editable content changes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent)

## Constructor

- [InputEvent()](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/InputEvent)
  - : Creates an `InputEvent` object.

## Instance properties

_This interface inherits properties from its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [InputEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/data) *[read-only]*
  - : Returns a string with the inserted characters. This may be an empty string if the change doesn't insert text (for example, when deleting characters).
- [InputEvent.dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/dataTransfer) *[read-only]*
  - : Returns a [DataTransfer](Web-API-DataTransfer--cceb46f6c4.md) object containing information about richtext or plaintext data being added to or removed from editable content.
- [InputEvent.inputType](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/inputType) *[read-only]*
  - : Returns the type of change for editable content such as, for example, inserting, deleting, or formatting text.
- [InputEvent.isComposing](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent/isComposing) *[read-only]*
  - : Returns a [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) value indicating if the event is fired after [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionstart_event) and before [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event).

## Instance methods

_This interface inherits methods from its parents, [UIEvent](Web-API-UIEvent--e4c2b9104f.md) and [Event](Web-API-Event--dafe6b375e.md)._

- [InputEvent.getTargetRanges()](Web-API-InputEvent-getTargetRanges--16a1b4586f.md)
  - : Returns an array of [StaticRange](Web-API-StaticRange--bf584c6670.md) objects that will be affected by a change to the DOM if the input event is not canceled.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InputEvent)

## See also

- [`beforeinput` event](Web-API-Element-beforeinput_event--12027d4ebf.md)
- [`input` event](Web-API-Element-input_event--250b05ab6d.md)
