---
title: MDN — Interaction to Next Paint (INP)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Interaction_to_next_paint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26e24a0f6bf9497e277ea652416ec4d88b5e47c2cc1fab33833f9c4a48bcc7b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — Interaction to Next Paint (INP)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEventTiming](../web-api/Web-API-PerformanceEventTiming--aaca32221b.md) · [Long animation frame timing](../web-api/Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Interaction_to_next_paint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interaction_to_next_paint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/interaction_to_next_paint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Interaction to Next Paint** (INP) measures the responsiveness of a website to user interactions (for example, when they click a link, tap on a button, or use a custom, JavaScript-powered control).

INP was designed by Google as one of the [Core Web Vital](https://web.dev/articles/vitals) metrics, replacing [First Input Delay](https://developer.mozilla.org/en-US/docs/Glossary/First%20Input%20Delay) (FID) in May 2024. There are two key differences between FID and INP that make INP a more reliable measure of a page's responsiveness:

- FID measures only the first user interaction, whereas INP considers all user interactions.
- FID only measures the input delay of the interaction, whereas INP measures for a longer period: beginning at the input delay, followed by the time it takes to process event handlers, and the browser's presentation time until the browser has painted the next frame.

INP measures the worst length of time (minus some outliers), in milliseconds, between the user interaction on a web page and the next frame presentation after that interaction is processed. Scrolling and zooming are not included in this metric. INP is calculated using the [Event Timing API](../web-api/Web-API-PerformanceEventTiming--aaca32221b.md). Asynchronous operations such as network fetches or file reads usually do not delay INP as painting can occur while such operations are handled.

All eligible interactions throughout the page lifetime are considered. For highly interactive pages of 50 or more interactions, the 98th percentile is used to exclude extreme outliers that are not reflective of overall page responsiveness. The [Performance.interactionCount](https://developer.mozilla.org/en-US/docs/Web/API/Performance/interactionCount) value can be used to query the interaction count to determine when a large number of interactions have happened on a page.

The longer the delay, the worse the user experience. The [Long Animation Frames API](../web-api/Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md) can help identify causes of high INP.

## See also

- [Long animation frame timing](../web-api/Web-API-Performance_API-Long_animation_frame_timing--d5c29225c6.md)
- [PerformanceEventTiming](../web-api/Web-API-PerformanceEventTiming--aaca32221b.md)
- [Performance.interactionCount](https://developer.mozilla.org/en-US/docs/Web/API/Performance/interactionCount)
- [INP](https://web.dev/articles/inp) on web.dev (2023)
- [Optimize Interaction to Next Paint](https://web.dev/articles/optimize-inp) on web.dev (2023)
- [Interaction to Next Paint is officially a Core Web Vital](https://web.dev/blog/inp-cwv-launch) on web.dev (2024)
