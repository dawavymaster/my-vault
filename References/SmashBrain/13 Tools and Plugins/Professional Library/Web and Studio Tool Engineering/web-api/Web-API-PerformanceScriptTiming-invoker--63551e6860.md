---
title: 'MDN — PerformanceScriptTiming: invoker property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invoker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4af6231fe0fc9cd0b9551a65522b435c3dbf57d238cb0f4c366956e08b1c6d42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
upstream_status:
- experimental
---

# MDN — PerformanceScriptTiming: invoker property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: tagName property](Web-API-Element-tagName--6262c95438.md) · [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md) · [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) · [PerformanceScriptTiming: invokerType property](Web-API-PerformanceScriptTiming-invokerType--e40ce9c30c.md) · [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invoker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/invoker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancescripttiming/invoker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceScriptTiming.invoker`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invoker)

The **`invoker`** read-only property of the [PerformanceScriptTiming](Web-API-PerformanceScriptTiming--4b4b003048.md) interface returns a string value indicating the identity of the feature that, when invoked, ran the script.

## Value

A string, the structure of which depends on the script's [PerformanceScriptTiming.invokerType](Web-API-PerformanceScriptTiming-invokerType--e40ce9c30c.md) value:

| `invokerType`                             | `invoker` string structure                                                                                                                                                                                                                                    | Example(s)                                                                                          |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `"user-callback"`                         | The object class the containing function is defined on, followed by a dot, followed by the function name.                                                                                                                                                     | `"Window.requestAnimationFrame"`, `"Window.setTimeout"`                                             |
| `"event-listener"`                        | The [tagName](Web-API-Element-tagName--6262c95438.md) of the element, followed by a hash and its `id` (`#id`) or by `src=` and its `src` value in square brackets (`[src=url]`) if an `id` is not present, followed by a dot, followed by the event handler property. | `"IMG#hero.onload"`, `"IMG[src=https://example.com/img.jpg].onload"`, `"BUTTON#updateCart.onclick"` |
| `"resolve-promise"` or `"reject-promise"` | The object and method that invoked the promise, followed by a dot, followed by `"then"` for `"resolve-promise"` and `"catch"` for `"reject-promise"`.                                                                                                         | `"Response.json.then"`, `"Response.json.catch"`                                                     |
| `"classic-script"` or `"module-script"`   | The source URL of the invoking script.                                                                                                                                                                                                                        | `"https://example.com/scripts/myscript.js"`                                                         |

## Examples

See [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) for examples related to the Long Animation Frames API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invoker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceScriptTiming/invoker)

## See also

- [Long animation frame timing](Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceLongAnimationFrameTiming](Web-API-PerformanceLongAnimationFrameTiming--e880db9328.md)
