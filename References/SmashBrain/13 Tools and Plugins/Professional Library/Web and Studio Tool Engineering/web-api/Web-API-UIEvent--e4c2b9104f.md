---
title: MDN — UIEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/UIEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08d82f28cff12290c42df4f5bc300895f1fdd8e0d045849fe98546a76bbda81d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — UIEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [Event](Web-API-Event--dafe6b375e.md) · [InputEvent](Web-API-InputEvent--bf02e803f9.md) · [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) · [TouchEvent](Web-API-TouchEvent--a7e0440887.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.UIEvent`

## Reference text

The **`UIEvent`** interface represents simple user interface events. It is part of the [UI Events](Web-API-UI_Events--74a6a16051.md) API, which includes various event types and interfaces related to user interactions.

`UIEvent` derives from [Event](Web-API-Event--dafe6b375e.md). Although the [UIEvent.initUIEvent()](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/initUIEvent) method is kept for backward compatibility, you should create a `UIEvent` object using the [UIEvent()](Web-API-UIEvent-UIEvent--8b0df38df8.md) constructor.

Several interfaces are direct or indirect descendants of this one: [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), [TouchEvent](Web-API-TouchEvent--a7e0440887.md), [FocusEvent](https://developer.mozilla.org/en-US/docs/Web/API/FocusEvent), [KeyboardEvent](Web-API-KeyboardEvent--9dc542522d.md), [WheelEvent](Web-API-WheelEvent--3e0ea6b3b0.md), [InputEvent](Web-API-InputEvent--bf02e803f9.md), and [CompositionEvent](https://developer.mozilla.org/en-US/docs/Web/API/CompositionEvent).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent)

## Constructors

- [UIEvent()](Web-API-UIEvent-UIEvent--8b0df38df8.md)
  - : Creates a `UIEvent` object.

## Instance properties

_This interface also inherits properties of its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [UIEvent.detail](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/detail) *[read-only]*
  - : Returns a `long` with details about the event, depending on the event type.
- [UIEvent.sourceCapabilities](Web-API-UIEvent-sourceCapabilities--89dc88465d.md) *[experimental]* *[read-only]*
  - : Returns an instance of the `InputDeviceCapabilities` interface, which provides information about the physical device responsible for generating a touch event.
- [UIEvent.view](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/view) *[read-only]*
  - : Returns a [WindowProxy](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy) that contains the view that generated the event.
- [UIEvent.which](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/which) *[deprecated]* *[read-only]*
  - : Returns the numeric `keyCode` of the key pressed, or the character code (`charCode`) for an alphanumeric key pressed.

## Instance methods

_This interface also inherits methods of its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [UIEvent.initUIEvent()](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/initUIEvent) *[deprecated]*
  - : Initializes a `UIEvent` object. If the event has already been dispatched, this method does nothing.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent)

## See also

- [UI Events API](Web-API-UI_Events--74a6a16051.md)
- [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [Event](Web-API-Event--dafe6b375e.md)
