---
title: 'MDN — PerformanceScriptTiming: invokerType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invokerType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51499b26d920404abbeed22001142db4ba05c7b74360de5a0da00e5b1a11b1b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
upstream_status:
- experimental
---

# MDN — PerformanceScriptTiming: invokerType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) · [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) · [PerformanceScriptTiming: invoker property](Web-API-PerformanceScriptTiming-invoker--63551e6860.md) · [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invokerType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/invokertype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/invokertype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceScriptTiming.invokerType`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invokerType)

The **`invokerType`** read-only property of the [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) interface returns a string value indicating the type of feature that, when invoked, ran the script.

## Value

A string indicating the invoker type of the script entry point. Possible values are:

- `"user-callback"`
  - : A known callback invoked from within a web platform API, such as [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) or [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md).
- `"event-listener"`
  - : An event listener for a web platform event, such as [`click`](Web-API-Element-click_event--d744aafd10.md), [`load`](Web-API-Window-load_event--2e859ee927.md), or [`keyup`](Web-API-Element-keyup_event--239c5a6572.md).
- `"resolve-promise"`
  - : A handler function for the resolved state of a web platform promise, such as [fetch()](Web-API-Window-fetch--920006feb5.md). Note that in the case of promises, all the handlers of the same promise are grouped together as a single `"script"` entry type.
- `"reject-promise"`
  - : A handler function for the rejected state of a web platform promise.
- `"classic-script"`
  - : The evaluation of a standard script (for example, via a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element or an [`import()`](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) statement).
- `"module-script"`
  - : The evaluation of a module script.

The structure of the [PerformanceScriptTiming.invoker](Web-API-PerformanceScriptTiming-invoker--63551e6860.md) value depends on the script's `invokerType` value. Check out the `invoker` page for more details.

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invokerType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invokerType)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)
