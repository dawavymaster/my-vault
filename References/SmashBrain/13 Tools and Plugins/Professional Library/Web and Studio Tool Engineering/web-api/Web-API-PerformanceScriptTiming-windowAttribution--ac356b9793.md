---
title: 'MDN — PerformanceScriptTiming: windowAttribution property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/windowAttribution
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c16be7a5ca5ed7c35c4718d35e81ce67558990caad50c06932946431a4050b3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
upstream_status:
- experimental
---

# MDN — PerformanceScriptTiming: windowAttribution property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) · [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) · [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/windowAttribution) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/windowattribution/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/windowattribution/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceScriptTiming.windowAttribution`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/windowAttribution)

The **`windowAttribution`** read-only property of the [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) interface returns an enumerated value describing the relationship of the container (i.e., either the top-level document or an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) in which the long animation frame (LoAF)-causing script was executed, relative to the window running the current document.

## Value

An enumerated value, which can be one of:

- `"ancestor"`
  - : The current document is a descendant of the document in which the script was executed, embedded inside it in an `<iframe>`.
- `"descendant"`
  - : The script was executed in a descendant document embedded inside the current document in an `<iframe>`.
- `"other"`
  - : The location of the document the script was executed in could not be determined.
- `"same-page"`
  - : The script was executed in a version of the current document embedded within the current document in an `<iframe>`.
- `"self"`
  - : The script was executed in the current document.

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/windowAttribution)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/windowAttribution)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)
