---
title: MDN — Contentful paint
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Contentful_paint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 349b826fb0134ea242fe59cccfc501cebe9751772ae7f83d8354b8d4df46bbbb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 334
---

# MDN — Contentful paint

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [InteractionContentfulPaint](../web-api/Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [LargestContentfulPaint](../web-api/Web-API-LargestContentfulPaint--3756950ba6.md) · [PerformanceElementTiming](../web-api/Web-API-PerformanceElementTiming--5bc5d899e2.md) · [PerformancePaintTiming](../web-api/Web-API-PerformancePaintTiming--6e97975a0e.md) · [PerformanceSoftNavigation](../web-api/Web-API-PerformanceSoftNavigation--5894b4f55d.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Contentful_paint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/contentful_paint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/contentful_paint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Several performance metrics such as [First Contentful Paint (FCP)](https://developer.mozilla.org/en-US/docs/Glossary/First_contentful_paint) and [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest_contentful_paint) use the concept of a "contentful paint".

Contentful paints are paint operations that render significant content and are therefore significant for performance measurements. These stand apart from less important paints that contain no useful content for the user, such as background color paints. For example, a page that loads, sets the background color, but then shows no actual content for a long period afterwards is not as useful as one that shows text, images, or other content.

What exactly counts as "content" is heuristic-based to some extent and may not perfectly align with user perception or developer intent. This means paints drawn to screen in different ways may count as "contentful" or not, even if they appear the same to the user. For example, using a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with a background color would not be contentful, while using an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) for that color may be considered contentful.

The types of paints considered contentful also differ slightly between metrics:

- FCP is intended to measure when the page starts to load. It therefore [includes most elements that paint](https://w3c.github.io/paint-timing/#contentful) including [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) and `<svg>` elements. Skeleton screens using only `<div>` elements would not count as contentful.
- LCP is intended to measure when the page is mostly loaded and ready for the user, so it tries to ensure there is meaningful content before triggering. It has stricter criteria than FCP, only counting [timing-eligible](https://w3c.github.io/paint-timing/#timing-eligible) elements as contentful. It therefore doesn't include `<canvas>` or `<svg>` elements, since those are more difficult to measure in terms of when (or even if) they are representative of the largest content drawn on the page. Furthermore, LCP also excludes low-entropy images.
- Other metrics like [Interaction Contentful Paint](../web-api/Web-API-InteractionContentfulPaint--3fbf1373f1.md), [soft navigations](../web-api/Web-API-PerformanceSoftNavigation--5894b4f55d.md), [Element Timing](../web-api/Web-API-PerformanceElementTiming--5bc5d899e2.md), and the upcoming [Container Timing](https://github.com/w3c/container-timing) are closer to the LCP model with some small differences like low-entropy images not being excluded.

## See also

- Related glossary terms:
  - [First Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Contentful%20Paint)
  - [Largest Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint)
- Performance APIs
  - [InteractionContentfulPaint](../web-api/Web-API-InteractionContentfulPaint--3fbf1373f1.md)
  - [LargestContentfulPaint](../web-api/Web-API-LargestContentfulPaint--3756950ba6.md)
  - [PerformanceElementTiming](../web-api/Web-API-PerformanceElementTiming--5bc5d899e2.md)
  - [PerformancePaintTiming](../web-api/Web-API-PerformancePaintTiming--6e97975a0e.md)
  - [PerformanceSoftNavigation](../web-api/Web-API-PerformanceSoftNavigation--5894b4f55d.md)
