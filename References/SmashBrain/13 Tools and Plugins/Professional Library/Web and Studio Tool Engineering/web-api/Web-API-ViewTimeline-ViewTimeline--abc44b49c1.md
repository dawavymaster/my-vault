---
title: 'MDN — ViewTimeline: ViewTimeline() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/ViewTimeline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0fc9e7924fc8f19520fa188d9e9a771d6d27342e2b243c1ec08cf55e4279799
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — ViewTimeline: ViewTimeline() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [Element](Web-API-Element--269bf6482f.md) · [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) · [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/ViewTimeline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtimeline/viewtimeline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtimeline/viewtimeline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ViewTimeline.ViewTimeline`

## Reference text

The **`ViewTimeline()`** constructor creates a new [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) object instance.

## Syntax

```js-nolint
new ViewTimeline(options)
```

### Parameters

- `options`
  - : An object that can contain the following properties:
    - `subject`
      - : A reference to an [Element](Web-API-Element--269bf6482f.md) representing the subject element whose visibility within its nearest ancestor scrollable element (scroller) will drive the progress of the timeline.
    - `axis` *[optional]*
      - : An enumerated value representing the scroll axis that will drive the progress of the timeline. Possible values are:
        - `"block"`: The scrollbar on the block axis of the scroll container, which is the axis in the direction perpendicular to the flow of text within a line. For horizontal writing modes, such as standard English, this is the same as `"y"`, while for vertical writing modes, it is the same as `"x"`.
        - `"inline"`: The scrollbar on the inline axis of the scroll container, which is the axis in the direction parallel to the flow of text in a line. For horizontal writing modes, this is the same as `"x"`, while for vertical writing modes, this is the same as `"y"`.
        - `"y"`: The scrollbar on the vertical axis of the scroll container.
        - `"x"`: The scrollbar on the horizontal axis of the scroll container.

        If omitted, `axis` defaults to `"block"`.

    - `inset` *[optional]*
      - : A value or array of values representing an adjustment to the position of the scrollport (see [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container) for more details) in which the subject is deemed to be visible. Possible values are:
        - `"auto"`: The default box position is used.
        - A string: If a string is specified, it can consist of one or two values equal to `auto` or a CSS [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value. To put it another way, the string should be a valid [view-timeline-inset](../web-css/Web-CSS-Reference-Properties-view-timeline-inset--35bc0095a2.md) value.
        - An array of one or two values, which can be `"auto"` or a suitable [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) representing an absolute length or percentage offset.
          For example `CSS.px(20)` or `CSS.percent(10)` are allowed, but numeric values like `CSS.em(2)` that define relative units are not permitted.

          If an array is provided, the first value represents the start inset (which affects the [ViewTimeline.endOffset](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/endOffset) value) and the second value represents the end inset (which affects the [ViewTimeline.startOffset](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/startOffset) value).
          If the array has only one value, it is duplicated.

        The default value is `auto`.

### Return value

A new [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) object instance.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `inset` is an array with zero or more than two values, if an array value is a keyword other than `"auto"`, or if a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) array value does not resolve to an absolute length or percentage, such as when a relative unit like `em` or `vh` is used.

## Examples

See the main [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/ViewTimeline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/ViewTimeline)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
- [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)
