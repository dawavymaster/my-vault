---
title: 'MDN — IdleDeadline: timeRemaining() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/timeRemaining
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eec64e34aab64b2c48c104bd3071d76dba910fde8c8fb2d945a7e89a16324610
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — IdleDeadline: timeRemaining() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) · [IdleDeadline: didTimeout property](Web-API-IdleDeadline-didTimeout--4c34afd9a6.md) · [Window: requestIdleCallback() method](Web-API-Window-requestIdleCallback--b055af3f32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/timeRemaining) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/timeremaining/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idledeadline/timeremaining/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.IdleDeadline.timeRemaining`

## Reference text

The **`timeRemaining()`** method
of the [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) interface returns the estimated number of
milliseconds the user agent will remain idle for. The callback can call this method at
any time to determine how much time it can continue to work before it must return. For
example, if the callback finishes a task and has another one to begin, it can call
`timeRemaining()` to see if there's enough time to complete the next task. If
there isn't, the callback can just return immediately, or look for other work to do with
the remaining time.

By the time `timeRemaining()` reaches `0`, it is suggested that the callback
should return control to the user agent's event loop.

> [!NOTE]
> The value returned by `timeRemaining()` is an estimate of how much time the user agent believes is available before the next latency-critical task needs to run. This estimate is not fixed and can suddenly drop to 0 if higher-priority work arrives. For example, the browser's estimate can change in the middle of an idle callback if the user clicks. Developers should not assume the value always decreases linearly like a countdown timer.

## Syntax

```js-nolint
timeRemaining()
```

### Parameters

None.

### Return value

A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) value (which is a floating-point number)
representing the number of milliseconds the user agent estimates are left in the current
idle period. The value is ideally accurate to within about 5 microseconds.

If the [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) object's [didTimeout](Web-API-IdleDeadline-didTimeout--4c34afd9a6.md)
property is true, this method returns zero.

## Examples

See our [complete example](Web-API-Background_Tasks_API--26ba2d1355.md)
in the article [Cooperative Scheduling of Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/timeRemaining)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IdleDeadline/timeRemaining)

## See also

- [Collaborative Scheduling of Background Tasks](Web-API-Background_Tasks_API--26ba2d1355.md)
- [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md)
- [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md)
- [Window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelIdleCallback)
