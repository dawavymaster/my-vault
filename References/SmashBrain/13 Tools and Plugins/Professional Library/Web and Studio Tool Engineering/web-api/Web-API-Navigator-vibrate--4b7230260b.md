---
title: 'MDN — Navigator: vibrate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b870bb00ca3030ad475566b01fb0bf85bd75763b9a4f3f649a9d1f3a3ddb9272
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — Navigator: vibrate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Vibration API](Web-API-Vibration_API--bc7fcaa7d1.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/vibrate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/vibrate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.vibrate`

## Reference text

The **`vibrate()`** method of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface pulses the vibration
hardware on the device, if such hardware exists. If the device doesn't support
vibration, this method has no effect. If a vibration pattern is already in progress when
this method is called, the previous pattern is halted and the new one begins instead.

If the method was unable to vibrate because of invalid parameters, it will return
`false`, else it returns `true`. If the pattern leads to a too
long vibration, it is truncated: the max length depends on the implementation.

Some devices may not vibrate if they are in Silent mode or Do Not Disturb (DND) mode. To ensure vibration works, make sure these modes are turned off and that vibration is enabled in the system settings.

## Syntax

```js-nolint
vibrate(pattern)
```

### Parameters

- `pattern`
  - : Provides a pattern of vibration and pause intervals. Each value indicates a number
    of milliseconds to vibrate or pause, in alternation. You may provide either a single
    value (to vibrate once for that many milliseconds) or an array of values to
    alternately vibrate, pause, then vibrate again. See [Vibration API](Web-API-Vibration_API--bc7fcaa7d1.md) for details.

Passing a value of `0`, an empty array, or an array containing all zeros
will cancel any currently ongoing vibration pattern.

### Return value

A boolean.

## Security

[Sticky user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

```js
navigator.vibrate(200); // vibrate for 200ms
navigator.vibrate([
  100, 30, 100, 30, 100, 30, 200, 30, 200, 30, 200, 30, 100, 30, 100, 30, 100,
]); // Vibrate 'SOS' in Morse.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate)

## See also

- [Vibration API](Web-API-Vibration_API--bc7fcaa7d1.md)
