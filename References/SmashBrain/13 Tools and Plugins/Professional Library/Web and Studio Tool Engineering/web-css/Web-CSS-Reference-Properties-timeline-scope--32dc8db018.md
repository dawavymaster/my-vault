---
title: MDN — `timeline-scope` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be4b848057d1d25eb1a69f87530d241d2574c224f3f3f6b5a97e266eee36911a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 659
---

# MDN — `timeline-scope` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-timeline` CSS property](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) · [`scroll()` CSS function](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/timeline-scope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/timeline-scope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.timeline-scope`

## Reference text

The **`timeline-scope`** [CSS](Web-CSS--2f6ea8623d.md) property modifies the scope of a named animation timeline.

## Syntax

```css
/* Keyword values */
timeline-scope: all;
timeline-scope: none;

/* Custom name values */
timeline-scope: --custom_name_for_timeline;
timeline-scope: --timeline_name_one, --timeline_name_two;

/* Global values */
timeline-scope: inherit;
timeline-scope: initial;
timeline-scope: revert;
timeline-scope: revert-layer;
timeline-scope: unset;
```

### Values

This property is specified as a keyword or a comma-separated list of custom timeline names:

- `none`
  - : Applies no change to the timeline scope. This is the default.
- `all`
  - : Sets the scope so that any timeline names set on the element or in its subtree are matched only by elements within the same subtree.
- `<dashed-ident>`
  - : Specifies one or more comma-separated timeline names that are declared using [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) or [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md). Sets the scope so that when the specified `scroll-timeline-name` or `view-timeline-name` values are set on the element or in its subtree, they are matched only by elements within the same subtree.

## Description

The `timeline-scope` property modifies the scope of a named animation timeline. By default, a [named timeline](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) (i.e., declared using [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) or [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md)) can only be set as the controlling timeline of a direct descendant element (i.e., by setting [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) on it with the timeline name as its value). This is the default "scope" for the timeline.

The value of the `timeline-scope` is the name of a timeline defined on a descendant element; this changes the scope of the timeline to include the targeted element and its descendants. In other words, that element on which the `timeline-scope` property is defined, and all of its descendant elements, can be controlled using that timeline.

If no timeline (or more than one timeline) exists with the name given for the `timeline-scope` value, an inactive timeline with the specified name is created. The `timeline-scope` property only works with named timelines, and therefore cannot be used in conjunction with anonymous timelines created using the [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md) or [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md) animation timeline functions.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope)

## Examples

In this example, we animated an element in response to the scrolling of another element by increasing the timeline scope with the `timeline-scope` property.

### HTML

The HTML includes an element to animate and an element to scroll:

```html
<div class="content">
  <div class="box animation"></div>
</div>

<div class="scroller">
  <div class="long-element"></div>
</div>
```

### CSS

A scroll timeline named `--my-scroller` is defined using the [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) property on a scrolling element. This scroll timeline name is used in two other places: it is applied as the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) on the element we want to animate, and as `timeline-scope` on an ancestor of both the scroller and the animated element, increasing the scope.

We set the `<body>`'s height to `100vh`, and lay its two child elements out as two equal columns using flexbox. To increase the timeline scope from the `<div class="scroller">` element to the whole `<body>`, we set `timeline-scope: --my-scroller` on it. By doing so, the `--my-scroller` timeline can be set as the controlling timeline for an animation set on the `<body>` or any element nested inside it.

```css
body {
  margin: 0;
  height: 100vh;
  display: flex;

  timeline-scope: --my-scroller;
}

.content,
.scroller {
  flex: 1;
}
```

We set `--my-scroller` as the [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) on the scrolling element that should provide the scroll progress timeline for our animated element. We add [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) to enable scrolling, adding a background color to make its boundary visible. We set a large [height](Web-CSS-Reference-Properties-height--40f535d07f.md) on the contents of our scrolling element so the element actually scrolls.

```css
.scroller {
  overflow: scroll;
  scroll-timeline-name: --my-scroller;
  background: deeppink;
}

.long-element {
  height: 2000px;
}
```

Next, we give the animated element some rudimentary styles and apply an animation to it using the [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand property. We set the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) to the named scroll timeline: `--my-scroller`. To reiterate, animating the element based on the scroll progress of its cousin element is only possible because we set `timeline-scope` on a mutual ancestor; the animated element is **not** a descendant of the scrolling element.

```css
.box {
  width: 100px;
  height: 100px;
  border-radius: 10px;
  background-color: rebeccapurple;
}

.animation {
  animation: rotate-appear 1ms linear;
  animation-timeline: --my-scroller;
}

@keyframes rotate-appear {
  from {
    rotate: 0deg;
    translate: 0;
  }

  to {
    rotate: 720deg;
    translate: 100%;
  }
}
```

```css hidden
@layer supports {
  @supports not (timeline-scope: none) {
    body::before {
      content: "Your browser does not support the 'timeline-scope' property.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem;
    }
  }
}
```

### Result

Scroll the vertical bar on the pink area to see the square animate.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope)

The key point to note here is that the animated element is not a descendant of the scrolling element — to make this work, we increase the scope of the `--my-scroller` timeline by setting `timeline-scope: --my-scroller` on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/timeline-scope)

## See also

- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md), [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
- [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md), [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
