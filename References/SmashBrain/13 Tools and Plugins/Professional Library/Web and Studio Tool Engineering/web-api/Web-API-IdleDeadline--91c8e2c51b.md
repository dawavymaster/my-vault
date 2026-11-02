---
title: MDN — IdleDeadline
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb1c64a633d53c5f7c89aeb42b668d0e309db88d17a085073de27dff62d47dea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — IdleDeadline

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [IdleDeadline: didTimeout property](Web-API-IdleDeadline-didTimeout--4c34afd9a6.md) · [IdleDeadline: timeRemaining() method](Web-API-IdleDeadline-timeRemaining--de483aea79.md) · [Window: requestIdleCallback() method](Web-API-Window-requestIdleCallback--b055af3f32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.IdleDeadline`

## Reference text

The `IdleDeadline` interface is used as the data type of the input parameter to idle callbacks established by calling [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md). It offers a method, [timeRemaining()](Web-API-IdleDeadline-timeRemaining--de483aea79.md), which lets you determine how much longer the user agent estimates it will remain idle and a property, [didTimeout](Web-API-IdleDeadline-didTimeout--4c34afd9a6.md), which lets you determine if your callback is executing because its timeout duration expired.

To learn more about how request callbacks work, see [Collaborative Scheduling of Background Tasks](Web-API-Background_Tasks_API--26ba2d1355.md).

## Instance properties

- [IdleDeadline.didTimeout](Web-API-IdleDeadline-didTimeout--4c34afd9a6.md) *[read-only]*
  - : A Boolean whose value is `true` if the callback is being executed because the timeout specified when the idle callback was installed has expired.

## Instance methods

- [IdleDeadline.timeRemaining()](Web-API-IdleDeadline-timeRemaining--de483aea79.md)
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md), which is a floating-point value providing an estimate of the number of milliseconds remaining in the current idle period. If the idle period is over, the value is 0. Your callback can call this repeatedly to see if there's enough time left to do more work before returning.

## Example

See our [complete example](Web-API-Background_Tasks_API--26ba2d1355.md) in the article [Cooperative Scheduling of Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline)

## See also

- [Cooperative Scheduling of Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md)
- [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md)
- [Window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelIdleCallback)
