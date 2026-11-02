---
title: 'MDN — IdleDeadline: didTimeout property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/didTimeout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d023dec85f8a245fe68e7a03a0a7d02beecddb46990febf1c6a7e1307169f6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — IdleDeadline: didTimeout property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md) · [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) · [IdleDeadline: timeRemaining() method](Web-API-IdleDeadline-timeRemaining--de483aea79.md) · [Window: requestIdleCallback() method](Web-API-Window-requestIdleCallback--b055af3f32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/didTimeout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/didtimeout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/didtimeout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IdleDeadline.didTimeout`

## Reference text

The read-only **`didTimeout`** property on the
**[IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md)** interface is a Boolean value which
indicates whether or not the idle callback is being invoked because the timeout interval
specified when [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md) was called has expired.

If `didTimeout` is `true`, the `IdleDeadline` object's
[timeRemaining()](Web-API-IdleDeadline-timeRemaining--de483aea79.md) method will return
approximately 0.

Idle callbacks support the concept of a timeout in order to ensure that whatever task
they're meant to perform actually happens, even if the user agent never has enough idle
time available. Your callback will typically check the value of `didTimeout`
if it needs to perform an action even if the browser is too busy to grant you the time;
you should react by performing the needed task or, ideally, a minimal amount of work
that can be done to keep things moving along, then schedule a new callback to try again
to get the rest of the work done.

## Value

A Boolean which is `true` if the callback is running due to the callback's
timeout period elapsing or `false` if the callback is running because the
user agent is idle and is offering time to the callback.

## Examples

See our [complete example](Web-API-Background_Tasks_API--26ba2d1355.md)
in the article [Cooperative Scheduling of Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/didTimeout)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/didTimeout)

## See also

- [Collaborative Scheduling of Background Tasks](Web-API-Background_Tasks_API--26ba2d1355.md)
- [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md)
- [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md)
- [Window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelIdleCallback)
