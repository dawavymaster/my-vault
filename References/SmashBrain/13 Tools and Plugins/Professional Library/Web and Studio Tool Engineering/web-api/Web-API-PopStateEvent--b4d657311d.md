---
title: MDN — PopStateEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57e7c534b543196a4c01574b7fc2d67838739a55ec49b220d996c0b019fd4ce2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — PopStateEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [Window: popstate event](Web-API-Window-popstate_event--bf56a5c094.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popstateevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popstateevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PopStateEvent`

## Reference text

**`PopStateEvent`** is an interface for the [popstate](Web-API-Window-popstate_event--bf56a5c094.md) event.

A `popstate` event is dispatched to the window every time the active history
entry changes between two history entries for the same document. If the history entry
being activated was created by a call to `history.pushState()` or was
affected by a call to `history.replaceState()`, the `popstate`
event's `state` property contains a copy of the history entry's state object.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent)

## Constructor

- [PopStateEvent()](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/PopStateEvent)
  - : Creates a new `PopStateEvent` object.

## Instance properties

_This interface also inherits the properties of its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [PopStateEvent.state](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/state) *[read-only]*
  - : Returns a copy of the information that was provided to `pushState()` or `replaceState()`.
- [hasUAVisualTransition](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/hasUAVisualTransition) *[read-only]*
  - : Returns `true` if the user agent performed a visual transition for this navigation before dispatching this event, or `false` otherwise.

## Instance methods

_This interface has no methods of its own, but inherits the methods of its parent, [Event](Web-API-Event--dafe6b375e.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent)

## See also

- [`popstate`](Web-API-Window-popstate_event--bf56a5c094.md) event
- [`hashchange`](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event) event
