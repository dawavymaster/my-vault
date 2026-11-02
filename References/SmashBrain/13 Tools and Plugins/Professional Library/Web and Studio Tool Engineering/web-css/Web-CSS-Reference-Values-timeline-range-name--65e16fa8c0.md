---
title: MDN — `<timeline-range-name>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/timeline-range-name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5d0118ac18f6c9841128e812ffabb0ffbe9093a67c0d61c6ac0db26ba9816da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 665
---

# MDN — `<timeline-range-name>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [CSS animation triggers](Web-CSS-Guides-Animation_triggers--dff6be24ba.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md) · [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/timeline-range-name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/timeline-range-name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/timeline-range-name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.timeline-range-name`
- spec-urls: `https://drafts.csswg.org/scroll-animations/#typedef-timeline-range-name`

## Reference text

The **`<timeline-range-name>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) data type is a CSS identifier representing one of the predefined named timeline ranges inside a [view progress timeline](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md).

The `<timeline-range-name>` keyword values are used in [keyframe selectors](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md) and the following longhand and shorthand properties:

- [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md)
- [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md)
- [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) shorthand
- [timeline-trigger-activation-range-end](Web-CSS-Reference-Properties-timeline-trigger-activation-range-en--28b93db090.md)
- [timeline-trigger-activation-range-start](Web-CSS-Reference-Properties-timeline-trigger-activation-range-st--74ba35db3c.md)
- [timeline-trigger-activation-range](Web-CSS-Reference-Properties-timeline-trigger-activation-range--c074713b2c.md) shorthand
- [timeline-trigger-active-range-end](Web-CSS-Reference-Properties-timeline-trigger-active-range-end--f8fd25557a.md)
- [timeline-trigger-active-range-start](Web-CSS-Reference-Properties-timeline-trigger-active-range-start--bd66cdcd03.md)
- [timeline-trigger-active-range](Web-CSS-Reference-Properties-timeline-trigger-active-range--a0fdc045ba.md) shorthand

## Syntax

Valid `<timeline-range-name>` values:

- `cover`
  - : Represents the full range of a view progress timeline, from the point where the subject element's start border edge first enters the scrollport's view progress visibility range (`0%` progress) to the point where the end border edge has completely left it (`100%` progress). This is the default range for [view progress timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md).

- `contain`
  - : Represents the range of a view progress timeline where the subject element is fully contained by, or fully contains, the view progress visibility range within the [scrollport](../glossary/Glossary-Scroll_container--a79b6c362a.md)
    - If the subject element is smaller than the scrollport, it ranges from the point where the subject element is first completely contained by the scroll port (`0%` progress), to the point where it is no longer completely contained by the scroll port (`100%` progress).
    - If the subject element is larger than the scrollport, it ranges from the point where the subject element first completely covers the scroll port (`0%` progress), to the point where it no longer completely covers the scrollport (`100%` progress).

- `entry`
  - : Represents the range of a view progress timeline from the point where the subject element first starts to enter the scroll port, to the point where it has completely entered the scrollport. `0%` is equivalent to `0%` of the `cover` range. `100%` is equivalent to `0%` of the `contain` range.

- `exit`
  - : Represents the range of a view progress timeline from the point where the subject element first starts to exit the scroll port, to the point where it has completely exited the scrollport. `0%` is equivalent to `100%` of the `contain` range. `100%` is equivalent to `100%` of the `cover` range.

- `entry-crossing`
  - : Represents the range during which the principal box crosses the end border edge. The start (0% progress) of the range occurs when the start border edge of the element's principal box coincides with the end edge of its view progress visibility range. The end (100%) of the range is the point at which the end border edge of the element's principal box coincides with the end edge of its view progress visibility range. The size of the range is the size of the element's principal box in the scroll direction.

- `exit-crossing`
  - : Represents the range where the principal box crosses the start border edge. The range start (0% progress) occurs when the start border edge of the element's principal box coincides with the start edge of its view progress visibility range. The range end (100% progress) is the point at which the end border edge of the element's principal box coincides with the start edge of its view progress visibility range. The size of the range is the size of the element's principal box in the scroll direction.

- `scroll`
  - : Represents the full range of the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) on which the view progress timeline is defined. The range start (0% progress) and end (100% progress) occur at the very start and end positions of the scroll container underlying the view progress timeline. This is the default range for [scroll progress timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md).

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/timeline-range-name)

## Examples

See the [View timeline range visualizer](https://scroll-driven-animations.style/tools/view-timeline/ranges/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/timeline-range-name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/timeline-range-name)

## See also

- [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md), [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md), [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md)
- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md)
- [view-timeline-inset](Web-CSS-Reference-Properties-view-timeline-inset--35bc0095a2.md)
- [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md), [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)
- [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)
- [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
- [CSS animation triggers](Web-CSS-Guides-Animation_triggers--dff6be24ba.md) module
- [View timeline range visualizer](https://scroll-driven-animations.style/tools/view-timeline/ranges/)
