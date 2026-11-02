---
title: 'MDN — ScrollTimeline: axis property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be21280137643b6c05afa26747f5e912312b6919d736edbb60d9cc5571efc8c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — ScrollTimeline: axis property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) · [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ScrollTimeline.axis`

## Reference text

The **`axis`** read-only property of the
[ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) interface returns an enumerated value representing the scroll axis that is driving the progress of the timeline.

## Value

An enumerated value. Possible values are:

- `"block"`
  - : The scrollbar on the block axis of the scroll container, which is the axis in the direction perpendicular to the flow of text within a line. For horizontal writing modes, such as standard English, this is the same as `"y"`, while for vertical writing modes, it is the same as `"x"`.
- `"inline"`
  - : The scrollbar on the inline axis of the scroll container, which is the axis in the direction parallel to the flow of text in a line. For horizontal writing modes, this is the same as `"x"`, while for vertical writing modes, this is the same as `"y"`.
- `"y"`
  - : The scrollbar on the vertical axis of the scroll container.
- `"x"`
  - : The scrollbar on the horizontal axis of the scroll container.

## Examples

See the main [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/axis)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/axis)

## See also

- [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md)
- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
