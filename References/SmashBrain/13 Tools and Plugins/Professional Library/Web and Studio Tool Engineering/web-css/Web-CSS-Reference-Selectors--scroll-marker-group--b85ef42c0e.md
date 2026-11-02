---
title: MDN — `::scroll-marker-group` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17657826ee4a7af3fbeb61c237e09a481091d23a4317e19b875d1d6c4d2ac9f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 926
upstream_status:
- experimental
---

# MDN — `::scroll-marker-group` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: tab role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) · [ARIA: tablist role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-marker-group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-marker-group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.scroll-marker-group`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group)

The **`::scroll-marker-group`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) is generated inside a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) and contains any [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-elements generated on descendants of the scroll container.

## Syntax

```css-nolint
::scroll-marker-group {
  /* ... */
}
```

## Description

A scroll container's **`::scroll-marker-group`** pseudo-element represents a **scroll marker group container**. This is a container that automatically contains any [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-elements generated on itself or its descendants. This allows them to be positioned and styled as a group. This pseudo-element is typically used when creating a CSS carousel to provide a scroll position indicator. The individual scroll markers can be used to navigate to their associated content items.

The scroll container must have its [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) property set to a non-`none` value for the `::scroll-marker-group` pseudo-element to be generated. The [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) value determines where the scroll marker group container appears in the carousel's tab order and layout box order (but not DOM structure) — `before` puts it at the start, while `after` puts it at the end.

> [!NOTE]
> Alternatively, a scroll marker group container can be created from an existing element containing a set of [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements using [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md).

As an accessibility best practice, match the visual rendering position of the scroll marker group container with the tab order. When positioning the group at the start of the content, put it at the beginning of the tab order using `before`. When positioning the group at the end of the content, put it at the end of the tab order using `after`.

When a scroll marker group container is created on a scroll container using the `scroll-marker-group` property, the scroll container is rendered with [`tablist`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)/[`tab`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) semantics. You can <kbd>Tab</kbd> to it with the keyboard, then move between the different "pages" using the left and right (or up and down) cursor keys, which also changes the state of the associated scroll markers and scroll buttons as expected. The scroll markers can also be tabbed between normally, as expected.

## Examples

See [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) for other examples that use the `::scroll-marker` pseudo-element.

### Creating carousel scroll markers

This demo is a carousel of single pages, with each item taking up the full page. We have included scroll markers to enable the user to navigate to any page with the click of a marker.

#### HTML

The HTML consists of an [unordered list](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), with each [list item](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) containing some sample content:

```html live-sample___carousel-example live-sample___carousel-example_final
<ul>
  <li>
    <h2>Page 1</h2>
  </li>
  <li>
    <h2>Page 2</h2>
  </li>
  <li>
    <h2>Page 3</h2>
  </li>
  <li>
    <h2>Page 4</h2>
  </li>
</ul>
```

#### CSS

We first convert our `<ul>` into a carousel by setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, creating a single, non-wrapping row of `<li>` elements. The [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) property is set to `auto`, meaning if the items overflow their container on the x-axis, the content will scroll horizontally. We then convert the `<ul>` into a [scroll-snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container), ensuring that items always snap into place when the container is scrolled with a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `mandatory`.

```css hidden live-sample___carousel-example live-sample___carousel-example_final
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: "Helvetica", "Arial", sans-serif;
}
```

```css live-sample___carousel-example live-sample___carousel-example_final
ul {
  display: flex;
  gap: 4vw;
  padding-left: 0;
  overflow-x: auto;
  overscroll-behavior-x: contain;
  scroll-snap-type: x mandatory;
}
```

Next, we style the `<li>` elements, using the [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) property to make them `100%` of the width of the container. The [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) value of `start` causes the left-hand side of the left-most visible item to snap to the left edge of the container when the content is scrolled.

```css live-sample___carousel-example live-sample___carousel-example_final
li {
  list-style-type: none;
  background-color: #eeeeee;
  flex: 0 0 100%;
  height: 200px;
  padding-top: 20px;
  scroll-snap-align: start;
  text-align: center;
}
```

Next, the list's [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) property is set to `after`, so the `::scroll-marker-group` pseudo-element is placed after the list's DOM content in the tabbing order and layout box order; this means it comes after the scroll buttons:

```css live-sample___carousel-example live-sample___carousel-example_final
ul {
  scroll-marker-group: after;
}
```

Next, the list's `::scroll-marker-group` pseudo-element is laid out using flexbox, with a [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) value of `center` and a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) of `20px` so that its children (the [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-elements) are centered inside the `::scroll-marker-group` with a gap between each one.

```css live-sample___carousel-example live-sample___carousel-example_final
ul::scroll-marker-group {
  display: flex;
  justify-content: center;
  gap: 20px;
}
```

Next, the scroll markers themselves are styled. The look of each one is handled by setting [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), and [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md), but we also need to set a non-`none` value for the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md), property so they are actually generated.

```css live-sample___carousel-example live-sample___carousel-example_final
li::scroll-marker {
  width: 16px;
  height: 16px;
  background-color: transparent;
  border: 2px solid black;
  border-radius: 50%;
  content: "";
}
```

> [!NOTE]
> Generated content is inline by default; we can apply `width` and `height` to our scroll markers because they are being laid out as flex items.

Finally, the [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current) pseudo-class is used to select whichever scroll marker corresponds to the currently visible "page", highlighting how far the user has scrolled through the content. In this case, we set the `background-color` to `black` so it is styled as a filled-in circle.

```css live-sample___carousel-example live-sample___carousel-example_final
li::scroll-marker:target-current {
  background-color: black;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group)

### Positioning the scroll marker group container with anchor positioning

This example extends the previous one, demonstrating the use of [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) to position the scroll marker group container relative to the carousel.

#### CSS

The list's `::scroll-marker-group` pseudo-element is positioned relative to the carousel using CSS anchor positioning by giving the group a value for [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) that matches the [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) of the `<ul>`. We then position the group relative to the scroll container in the block direction by setting a [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) value that includes an [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function. We also add a [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) value of `anchor-center`, which aligns the group to the center of the scroll container in the inline direction.

```css live-sample___carousel-example_final
ul {
  anchor-name: --my-carousel;
}

ul::scroll-marker-group {
  /* From the previous example */
  display: flex;
  gap: 20px;

  position: absolute;
  position-anchor: --my-carousel;
  top: calc(anchor(bottom) - 70px);
  justify-self: anchor-center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker-group)

## See also

- [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md)
- [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md)
- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [:target-before](Web-CSS-Reference-Selectors--target-before--6917278054.md)
- [:target-after](Web-CSS-Reference-Selectors--target-after--acaa913dfd.md)
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS Carousel Gallery](https://chrome.dev/carousel/) via chrome.dev (2025)
