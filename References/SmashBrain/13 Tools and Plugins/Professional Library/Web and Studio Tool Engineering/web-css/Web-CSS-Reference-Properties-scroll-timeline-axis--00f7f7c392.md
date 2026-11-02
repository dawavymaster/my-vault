---
title: MDN — `scroll-timeline-axis` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d20b98c3acb54aa1bfc84de52c64773ad1d5c302b8430b7db5f9b812a428554
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 416
---

# MDN — `scroll-timeline-axis` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-timeline` CSS property](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) · [`scroll-timeline` CSS property](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scroll-timeline-axis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scroll-timeline-axis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.scroll-timeline-axis`

## Reference text

The **`scroll-timeline-axis`** [CSS](Web-CSS--2f6ea8623d.md) property is used to specify the scrollbar direction that will be used to provide the [timeline for a scroll driven animation](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md), which is progressed through by scrolling a scrollable element (_scroller_).

## Syntax

```css
/* Logical property values */
scroll-timeline-axis: block;
scroll-timeline-axis: inline;

/* Physical property values */
scroll-timeline-axis: y;
scroll-timeline-axis: x;

/* Global values */
scroll-timeline-axis: inherit;
scroll-timeline-axis: initial;
scroll-timeline-axis: revert;
scroll-timeline-axis: revert-layer;
scroll-timeline-axis: unset;
```

### Values

- `<axis>`
  - : An [axis](Web-CSS-Reference-Values-axis--13e9fdd1da.md) keyword value describing the direction, or axis, of the scrollport that controls the scroll-driven animation. The default value is `block`.

## Description

The `scroll-timeline-axis` property specifies which scrollbar will be used to provide the timeline for a [scroll progress timeline](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) animation. The value is the `<axis>` of the scrollbar. The `scroll-timeline` property is set on the scroller that will provide the timeline.

If the scroller element does not overflow its container in the axis dimension or if the overflow is hidden or clipped, no scroll progress timeline will be created.

The `scroll-timeline-axis` and [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) properties can also be set using the [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand property.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis)

## Examples

### Defining the axis of the scroll progress timeline

In this example, a scroll progress timeline named `--my-scroller` is defined using the `scroll-timeline-name` property on the <code>:root</code> element ([html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)). This timeline is then applied to the animation on the element with the `animation` class using `animation-timeline: --my-scroller`.

To demonstrate the effect of `scroll-timeline-axis`, a horizontal (non-default) scrollbar is used in this example to drive the animation.

#### HTML

The HTML for the example is shown below.

```html
<body>
  <div class="content"></div>
  <div class="box animation"></div>
</body>
```

#### CSS

The CSS for the container sets the <code>:root</code> as the source of a scroll progress timeline named `--my-scroller` using the `scroll-timeline-name` property.
The scroll axis is set using `scroll-timeline-axis: x;` which causes the _horizontal scrollbar_ position to determine the animation timeline. We also include `scroll-timeline-axis: horizontal;` for browsers that support the non-standard legacy `horizontal` and `vertical` values and not `x` and `y`.

The width of the `.content` element is set to a large value to make it overflow the `:root` element.

The `.animation` element has the animation applied to it using the [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand, and the scroll timeline set using the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md).

```css
:root {
  scroll-timeline-name: --my-scroller;

  scroll-timeline-axis: x;
  scroll-timeline-axis: horizontal;
}

body {
  margin: 0;
  overflow-y: hidden;
}

.content {
  height: 100vh;
  width: 2000px;
}

.box {
  width: 100px;
  height: 100px;
  border-radius: 10px;
  background-color: rebeccapurple;
  position: fixed;
  top: 25px;
  left: 25px;
}

.animation {
  animation: rotate-appear 1ms linear;
  animation-timeline: --my-scroller;
}

@keyframes rotate-appear {
  from {
    rotate: 0deg;
    top: 0%;
  }

  to {
    rotate: 720deg;
    top: 100%;
  }
}
```

```css hidden
@layer no-support {
  @supports not (scroll-timeline-axis: block) {
    body::before {
      content: "Your browser doesn't support the `scroll-timeline-axis` property.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

Scroll the horizontal bar at the bottom to see the square animate as you scroll.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-timeline-axis)

## See also

- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md)
- [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
- [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
