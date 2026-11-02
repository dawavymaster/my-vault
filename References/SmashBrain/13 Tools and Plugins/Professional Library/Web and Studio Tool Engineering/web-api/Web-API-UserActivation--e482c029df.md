---
title: MDN — UserActivation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/UserActivation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ffe6319faedc0109857db5b0e7cb408c72c44dc942eee6b7061aebb933bc64cc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — UserActivation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/useractivation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/useractivation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.UserActivation`

## Reference text

The **`UserActivation`** interface provides information about whether a user is currently interacting with the page, or has completed an interaction since page load.

This API is only available in the window context and not exposed to workers.

## Instance properties

- [UserActivation.hasBeenActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/hasBeenActive) *[read-only]*
  - : Indicates whether the current window has sticky user activation.
- [UserActivation.isActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/isActive) *[read-only]*
  - : Indicates whether the current window has transient user activation.

## Description

An object of this type is accessed via the [navigator.userActivation](https://developer.mozilla.org/en-US/docs/Web/API/navigator/userActivation) property, and can be used to query information about a window's user activation state.

A user activation either implies that the user is currently interacting with the page, or has completed an interaction since page load.
User activation can be triggered by a button click, pointer touch, or some other user interaction with the page.

There are two kinds of window user activation states:

- [Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation) (user is currently interacting with the page) and
- [Sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/Sticky%20activation) (user has interacted at least once since page load).

See [Features gated by user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) for more information and a list of APIs that require either sticky or transient user activation.

## Examples

### Checking if a user gesture was recently performed

Use [navigator.userActivation](https://developer.mozilla.org/en-US/docs/Web/API/navigator/userActivation) to access the `UserActivation` object, and then [UserActivation.isActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/isActive) to check whether the user is currently interacting with the page ([Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation)).

```js
if (navigator.userActivation.isActive) {
  // proceed to request playing media, for example
}
```

### Checking if a user gesture was ever performed

Use [UserActivation.hasBeenActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/hasBeenActive) to check whether the user has ever interacted with the page ([Sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/Sticky%20activation)).

```js
if (navigator.userActivation.hasBeenActive) {
  // proceed with auto-playing an animation, for example
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation)

## See also

- [navigator.userActivation](https://developer.mozilla.org/en-US/docs/Web/API/navigator/userActivation)
- [Features gated by user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)
