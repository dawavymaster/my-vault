---
title: 'MDN — ScrollTimeline: ScrollTimeline() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/ScrollTimeline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd72e522ac9d3f90c044267ef437b7580ac6b6f69e6f673445b0c37696aabfa2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — ScrollTimeline: ScrollTimeline() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) · [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/ScrollTimeline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/scrolltimeline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/scrolltimeline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ScrollTimeline.ScrollTimeline`

## Reference text

The **`ScrollTimeline()`** constructor creates a new [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) object instance.

## Syntax

```js-nolint
new ScrollTimeline(options)
```

### Parameters

- `options`
  - : An object that can contain the following properties:
    - `source`
      - : A reference to an [Element](Web-API-Element--269bf6482f.md) representing the scrollable element (_scroller_) whose scroll position will drive the progress of the timeline.
    - `axis` *[optional]*
      - : An enumerated value representing the scroll axis that will drive the progress of the timeline. Possible values are:
        - `"block"`: The scrollbar on the block axis of the scroll container, which is the axis in the direction perpendicular to the flow of text within a line. For horizontal writing modes, such as standard English, this is the same as `"y"`, while for vertical writing modes, it is the same as `"x"`.
        - `"inline"`: The scrollbar on the inline axis of the scroll container, which is the axis in the direction parallel to the flow of text in a line. For horizontal writing modes, this is the same as `"x"`, while for vertical writing modes, this is the same as `"y"`.
        - `"y"`: The scrollbar on the vertical axis of the scroll container.
        - `"x"`: The scrollbar on the horizontal axis of the scroll container.

        If omitted, `axis` defaults to `"block"`.

### Return value

A new [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) object instance.

## Examples

See the main [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/ScrollTimeline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/ScrollTimeline)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
- [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md)
