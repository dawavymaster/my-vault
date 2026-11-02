---
title: MDN — `::scroll-marker` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b6ad2265bf3f4ffb84c2179b6468d38090b0d0bcbf2d77358ea0245e937f290
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 847
upstream_status:
- experimental
---

# MDN — `::scroll-marker` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: tab role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) · [ARIA: tablist role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-marker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-marker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.scroll-marker`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker)

The **`::scroll-marker`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) can be generated inside any element and represents its scroll marker. All elements can have a `::scroll-marker` pseudo-element, which is placed into the [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) of the nearest [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) ancestor. A scroll marker behaves like an anchor ([a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element) whose scroll target is the marker's originating element — and scrolls the scroll container to that element when activated.

## Syntax

```css-nolint
::scroll-marker {
  /* ... */
}
```

## Description

A `::scroll-marker` is generated on an element when the `::scroll-marker`'s [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property is set to a non-`none` value, and its has an ancestor scroll container with a non-`none` [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) property value (meaning that it will generate a [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element).

The scroll container's `::scroll-marker-group` pseudo-element automatically contains any `::scroll-marker` pseudo-elements generated on the scroll container or its descendants. This allows them to be positioned and laid out as a group and is typically used when creating a CSS carousel to create a scroll position indicator. The individual scroll markers can be used to navigate to their associated content items.

> [!NOTE]
> Alternatively, a scroll marker group container can be created from an existing element container using [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md); any contained [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements with fragment identifiers linking to sections of the page automatically behave like scroll markers.

When a scroll marker group container is created on a scroll container using the `scroll-marker-group` property, the scroll container is rendered with [`tablist`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)/[`tab`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) semantics. You can <kbd>Tab</kbd> to it with the keyboard, then move between the different "pages" using the left and right (or up and down) cursor keys, which also changes the state of the associated scroll markers and scroll buttons as expected. The scroll markers can also be tabbed between normally, as expected.

## Examples

See [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) for other examples that use the `::scroll-marker` pseudo-element.

### Creating carousel scroll markers

In this example, we demonstrate how to create scroll markers on a CSS carousel.

#### HTML

We have a basic HTML [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) list with several [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) list items.

```html live-sample___creating-scroll-markers live-sample___custom-numbering
<ul>
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
  <li>Item 4</li>
  <li>Item 5</li>
  <li>Item 6</li>
  <li>Item 7</li>
  <li>Item 8</li>
</ul>
```

#### CSS

We convert our `<ul>` into a scroll snapping overflow container by setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, creating a single, non-wrapping row of `<li>` elements. The [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) property is set to `auto`, meaning if the items overflow their container on the x-axis, the content will scroll horizontally. We then convert the `<ul>` into a [scroll-snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container), ensuring that items always snap into place when the container is scrolled with a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `mandatory`.

We create a scroll marker group container with the `scroll-marker-group` property, placing it after all the content.

```css live-sample___creating-scroll-markers live-sample___custom-numbering
ul {
  display: flex;
  gap: 4vw;
  padding-left: 0;
  overflow-x: auto;
  overscroll-behavior-x: contain;
  scroll-snap-type: x mandatory;
  scroll-marker-group: after;
}
```

Next, we style the `<li>` elements, using the [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) property to make them `33%` of the width of the container. The [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) value of `start` causes the left-hand side of the left-most visible item to snap to the left edge of the container when the content is scrolled.

```css live-sample___creating-scroll-markers live-sample___custom-numbering
li {
  list-style-type: none;
  background-color: #eeeeee;
  flex: 0 0 33%;
  height: 100px;
  padding-top: 20px;
  scroll-snap-align: start;
  text-align: center;
}
```

We then use the `::scroll-marker` pseudo-element to create a square marker for each list item with a red border:

```css live-sample___creating-scroll-markers
li::scroll-marker {
  content: "";
  border: 1px solid red;
  height: 1em;
  width: 1em;
}
```

We also apply styles to the [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element to lay out the scroll markers in the center of the row with a `0.4em` gap between each one:

```css live-sample___creating-scroll-markers live-sample___custom-numbering
::scroll-marker-group {
  display: flex;
  gap: 0.4em;
  place-content: center;
}
```

Finally, we style the marker of the currently-scrolled element differently from the others, targeting the marker with the [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current) pseudo-class.

```css live-sample___creating-scroll-markers
::scroll-marker:target-current {
  background: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker)

### Custom scroll marker numbering and style

This example is the same as the previous one, except that we have applied some different styling to the scroll markers, and used [CSS counters](Web-CSS-Guides-Lists--d8a05b0195.md) to increment the number shown on each marker. The CSS differences are explained in the next section.

### CSS

In this example, we set a name of a counter we want to increment on each `<li>` — `markers` — using the [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property:

```css live-sample___custom-numbering
li {
  counter-increment: markers;
}
```

We then set the `::scroll-marker` pseudo-element's [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property to the [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function, passing it the `markers` counter name as an argument. This has the effect of inserting a number into each marker, which increments automatically. The rest of the styling is rudimentary, but it illustrates how the markers can be fully-styled.

```css live-sample___custom-numbering
li::scroll-marker {
  content: counter(markers);
  font-family: sans-serif;
  width: fit-content;
  height: 1em;
  padding: 5px;
  color: black;
  text-decoration: none;
  border: 2px solid rgb(0 0 0 / 0.15);
  border-radius: 0.5em;
  background-color: #eeeeee;
}
```

For another interesting customization, we include two rules to select the marker of the first and last list items by inserting [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child) and [:last-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-child) into the selector chain, respectively. We give the first marker text content of "First", and the last marker text content of "Last".

```css live-sample___custom-numbering
li:first-child::scroll-marker {
  content: "First";
}

li:last-child::scroll-marker {
  content: "Last";
}
```

To improve user experience, we set a different color on the markers on [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and use the `:target-current` pseudo-class to set a different [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) on the currently-scrolled element's marker so users know which item is currently in view:

```css live-sample___custom-numbering
::scroll-marker:hover {
  background-color: #ddcccc;
}

::scroll-marker:target-current {
  background-color: purple;
  color: white;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-marker)

## See also

- [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md)
- [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md)
- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [:target-before](Web-CSS-Reference-Selectors--target-before--6917278054.md)
- [:target-after](Web-CSS-Reference-Selectors--target-after--acaa913dfd.md)
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS Carousel Gallery](https://chrome.dev/carousel/) via chrome.dev (2025)
