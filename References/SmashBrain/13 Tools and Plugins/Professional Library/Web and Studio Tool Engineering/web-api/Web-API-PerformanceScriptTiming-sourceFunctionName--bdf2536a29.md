---
title: 'MDN — PerformanceScriptTiming: sourceFunctionName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceFunctionName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80185553f7dd29866abbc904da172094a403ec8f97091e93d30cdd1555b5a85a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
upstream_status:
- experimental
---

# MDN — PerformanceScriptTiming: sourceFunctionName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) · [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) · [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceFunctionName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/sourcefunctionname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/sourcefunctionname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceScriptTiming.sourceFunctionName`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceFunctionName)

The **`sourceFunctionName`** read-only property of the [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) interface returns a string representing the name of the function that contributed to the long animation frame (LoAF).

It is important to note that the reported function name will be the "entry point" of the script, that is, the top level of the stack, not any specific slow sub-function.

For example, if an event handler calls a top-level function, which then calls a slow sub-function, the `source*` fields will report the name and location of the top-level function, not the slow sub-function — the function that was passed to the platform API is always the one reported. This is because of performance reasons; a full stack trace is costly.

In the following snippet:

```js
setTimeout(function libFunc() {
  slowFunction();
});
```

`sourceFunctionName` would report `libFunc`, not `slowFunction`.

## Value

A string. Returns an empty string if the function name was not found.

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceFunctionName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/sourceFunctionName)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)
