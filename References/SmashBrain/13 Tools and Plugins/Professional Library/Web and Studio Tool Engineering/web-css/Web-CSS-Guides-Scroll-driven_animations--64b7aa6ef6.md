---
title: MDN — CSS scroll-driven animations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31926560a6493388f559734c5b90a039c38c7ab1fb23efb68d69d19c59140b69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — CSS scroll-driven animations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Animation](../web-api/Web-API-Animation--17408d4e35.md) · [Element: animate() method](../web-api/Web-API-Element-animate--327b01fe89.md) · [KeyframeEffect](../web-api/Web-API-KeyframeEffect--7b819aad49.md) · [ScrollTimeline](../web-api/Web-API-ScrollTimeline--30930f8d22.md) · [ViewTimeline](../web-api/Web-API-ViewTimeline--21b6b5b8c0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll-driven_animations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll-driven_animations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/scroll-animations-1/`

## Reference text

The **CSS scroll-driven animations** module provides functionality that builds on the [CSS animations module](Web-CSS-Guides-Animations--e40e6db0ad.md) and [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md). It allows you to animate property values along a scroll-based timeline rather than the default time-based document timeline. This means that you can animate an element by scrolling the element, its scroll container, or its root element, rather than just by the passing of time.

## Scroll-driven animations in action

You can define the scroller that controls the animation either by naming the animation or with the [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md) or [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md) functions.

```html hidden live-sample___scroll_animation
<main>
  <div></div>
</main>
```

```css live-sample___scroll_animation
main {
  scroll-timeline: --main-timeline;
}

div {
  animation: background-animation linear;
  animation-timeline: scroll(nearest inline);
}

div::after {
  animation: shape-animation linear;
  animation-timeline: --main-timeline;
}
```

```css hidden live-sample___scroll_animation
@layer animations {
  @keyframes background-animation {
    0% {
      background-color: palegoldenrod;
    }
    100% {
      background-color: magenta;
    }
  }
  @keyframes shape-animation {
    0% {
      left: 0;
      top: 0;
      background-color: black;
    }
    50% {
      top: calc(100% - var(--elSize));
      left: calc(50% - var(--elSize));
      background-color: red;
    }
    100% {
      left: calc(100vw - var(--elSize));
      top: 0;
      rotate: 1800deg;
      background-color: white;
    }
  }
}

@layer page-setup {
  :root {
    --elSize: 50px;
  }
  main {
    height: 90vh;
    overflow: scroll;
    border: 1px solid;
    margin: 5vh auto;
  }
  div {
    height: 400vh;
    width: 400vw;
  }
  div::after {
    content: "";
    border: 1px solid red;
    height: var(--elSize);
    width: var(--elSize);
    position: absolute;
    border-radius: 20px;
    corner-shape: superellipse(-4);
  }
}

@layer no-support {
  @supports not (scroll-timeline: --main-timeline) {
    body::before {
      content: "Your browser doesn't support scroll-driven animations.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations)

Scroll the element in the inline direction to see its background color change. Scroll it vertically to see the generated content move, spin, and change colors.

## Reference

### Properties

- [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) shorthand
  - [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md)
  - [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand
  - [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md)
  - [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
- [timeline-scope](Web-CSS-Reference-Properties-timeline-scope--32dc8db018.md)
- [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md) shorthand
  - [view-timeline-axis](Web-CSS-Reference-Properties-view-timeline-axis--b41e8b938b.md)
  - [view-timeline-inset](Web-CSS-Reference-Properties-view-timeline-inset--35bc0095a2.md)
  - [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md)

### Data types and values

- [axis](Web-CSS-Reference-Values-axis--13e9fdd1da.md)
- [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md)

### Functions

- [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md)
- [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)

### Interfaces

- [ScrollTimeline](../web-api/Web-API-ScrollTimeline--30930f8d22.md)
- [ViewTimeline](../web-api/Web-API-ViewTimeline--21b6b5b8c0.md)

## Guides

- [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
  - : Scroll-driven animation timelines and creating scroll-driven animations.
- [Timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)
  - : The [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md) data type: Understanding the various timeline range names.
- [Using CSS scroll-triggered animations](Web-CSS-Guides-Animation_triggers-Using_scroll-triggered_animatio--b272298429.md)
  - : Creating scroll-triggered animations.
- [Insetting view progress timelines](Web-CSS-Guides-Scroll-driven_animations-Timeline_insets--7907399121.md)
  - : Insetting the animation attachment ranges of scroll-driven animations.

## Related concepts

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
  - [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
  - [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule
  - [`<keyframe-selector>`](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md)
- [CSS animation triggers](Web-CSS-Guides-Animation_triggers--dff6be24ba.md) module
  - [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md)
  - [timeline-trigger](Web-CSS-Reference-Properties-timeline-trigger--577a34f692.md) shorthand
  - [timeline-trigger-activation-range](Web-CSS-Reference-Properties-timeline-trigger-activation-range--c074713b2c.md) shorthand
    - [timeline-trigger-activation-range-end](Web-CSS-Reference-Properties-timeline-trigger-activation-range-en--28b93db090.md)
    - [timeline-trigger-activation-range-start](Web-CSS-Reference-Properties-timeline-trigger-activation-range-st--74ba35db3c.md)
  - [timeline-trigger-active-range](Web-CSS-Reference-Properties-timeline-trigger-active-range--a0fdc045ba.md) shorthand
    - [timeline-trigger-active-range-end](Web-CSS-Reference-Properties-timeline-trigger-active-range-end--f8fd25557a.md)
    - [timeline-trigger-active-range-start](Web-CSS-Reference-Properties-timeline-trigger-active-range-start--bd66cdcd03.md)
  - [timeline-trigger-name](Web-CSS-Reference-Properties-timeline-trigger-name--b2b13c8b30.md)
  - [timeline-trigger-source](Web-CSS-Reference-Properties-timeline-trigger-source--ae60c6272a.md)
  - [trigger-scope](Web-CSS-Reference-Properties-trigger-scope--7fd2e947ce.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container)
  - [Scrollport](../glossary/Glossary-Scroll_container--a79b6c362a.md)
- [Web Animations](../web-api/Web-API-Web_Animations_API--b6261b54ec.md) API
  - [Element.animate()](../web-api/Web-API-Element-animate--327b01fe89.md)
  - [Animation](../web-api/Web-API-Animation--17408d4e35.md)
  - [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline)
  - [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline)
  - [KeyframeEffect](../web-api/Web-API-KeyframeEffect--7b819aad49.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations)

## See also

- [Animate elements on scroll with scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations) via developer.chrome.com (2023)
