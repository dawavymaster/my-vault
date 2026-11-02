---
title: MDN — Sticky activation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Sticky_activation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1586f14308c488b41a532ecc43373680058e6f60f5d823dc577730936aee980
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — Sticky activation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Sticky_activation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/sticky_activation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/sticky_activation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Sticky activation** (or "sticky user activation") is a window state that indicates a user has meaningfully and directly interacted with the window since page load.
Once active, the state lasts for the duration of the session.

The state is enabled following any user interaction, when the window has focus, that results in the browser generating one or more of the following:

- A `mousedown` or `pointerdown` event for a mouse.
- A `pointerup` event for any other kind of pointer.
- A `touchend` event.
- A `keydown` event, other than for the escape or browser shortcut keys.

The window is not user-activated by events that aren't necessarily caused by intentional interaction with the window, such as mouse move events or `wheel` events.

Sticky activation is used to control access to certain features, blocking them if the user hasn't interacted with the page.
For example, it can be used to ensure that controlled features in cross-origin frames don't run code on page load.
See [Features gated by user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) for more information.

The [UserActivation.hasBeenActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/hasBeenActive) property can be used to programmatically check the current window's sticky activation state.

## See also

- [Comparison between transient and sticky activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) in _Features gated by user activation_
- Related glossary terms:
  - [Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation)
- [UserActivation.hasBeenActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/hasBeenActive)
- [HTML Living Standard > Sticky activation](https://html.spec.whatwg.org/multipage/interaction.html#sticky-activation)
