---
title: MDN — Transient activation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Transient_activation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 954af892d6db125c600a9a86112d610ac9641db8c28fcd0bb9a22b10ae839335
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — Transient activation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: open() method](../web-api/Web-API-Window-open--d2ca9b46c1.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Transient_activation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/transient_activation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/transient_activation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Transient activation** (or "transient user activation") is a window state that indicates a user has recently directly and meaningfully interacted with the window.

The state is enabled following any user interaction, when the window has focus, that results in the browser generating one or more of the following:

- A `mousedown` or `pointerdown` event for a mouse.
- A `pointerup` event for any other kind of pointer.
- A `touchend` event.
- A `keydown` event, other than for the escape or browser shortcut keys.

The window is not user-activated by events that aren't necessarily caused by intentional interaction with the window, such as mouse move events or `wheel` events.

Transient activation expires after a timeout (if not renewed by further interaction), and may also be consumed/deactivated after using some gated features (such as [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md)).

Transient activation is commonly used as a mechanism for ensuring that a web API can only function if triggered by user interaction.
For example, scripts cannot arbitrarily launch a popup that requires _transient activation_ ⁠— it must be triggered from a UI element's event handler.
See [Features gated by user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) for information about APIs that require _transient activation_.

The [UserActivation.isActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/isActive) property can be used to programmatically check the current window's transient activation state.

## See also

- [Comparison between transient and sticky activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) in _Features gated by user activation_
- Related glossary terms:
  - [Sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/Sticky%20activation)
- [UserActivation.isActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/isActive)
- [HTML Living Standard > Transient activation](https://html.spec.whatwg.org/multipage/interaction.html#transient-activation)
