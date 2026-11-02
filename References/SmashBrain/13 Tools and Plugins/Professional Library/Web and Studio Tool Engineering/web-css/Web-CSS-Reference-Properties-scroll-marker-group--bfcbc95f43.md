---
title: MDN — `scroll-marker-group` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30d82c6eb15bf85ac32429373ad71e41a018854a39fdd79f0bc63b3580501b22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 623
upstream_status:
- experimental
---

# MDN — `scroll-marker-group` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) · [`flex` CSS property](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) · [`overflow-x` CSS property](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) · [`scroll-snap-align` CSS property](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scroll-marker-group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scroll-marker-group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.scroll-marker-group`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

The **`scroll-marker-group`** [CSS](Web-CSS--2f6ea8623d.md) property controls whether a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) element has a [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element generated. If present, the property also specifies whether the scroll marker group should be placed `before` _or_ `after` the contents of the scroll group container in the default visual and tab order.

> [!NOTE]
> To create a scroll marker group container from an existing element that contains a set of [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements, use the [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md) property. Read about the [differences in behavior](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md) between the two.

## Syntax

```css
/* Single values */
scroll-marker-group: before;
scroll-marker-group: after;
scroll-marker-group: none;

/* Global values */
scroll-marker-group: inherit;
scroll-marker-group: initial;
scroll-marker-group: revert;
scroll-marker-group: revert-layer;
scroll-marker-group: unset;
```

### Values

This property is specified as one of the following keyword values:

- `after`
  - : A [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element is generated as a sibling of the scroll container's child DOM elements, immediately preceding them, and any generated [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md) pseudo-elements. It appears at the end of the container's tab order and layout box order (but not DOM structure).

- `before`
  - : A `::scroll-marker-group` pseudo-element is generated as a sibling of the scroll container's child DOM elements, immediately preceding them, and any generated [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md) pseudo-elements. The scroll marker group appears at the start of the container's tab order and layout box order.

- `none`
  - : No `::scroll-marker-group` pseudo-element will be generated on the element. This is the default value.

> [!NOTE]
> As an accessibility best practice, match the visual rendering position of the scroll marker group container with the tab order. When positioning the marker group at the start of the content with styles applied to [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md), put it at the beginning of the tab order using `before`. When positioning the group at the end of the content, put it at the end of the tab order using `after`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

## Examples

See [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) for full examples that use the `scroll-marker-group` property.

### Placement of the scroll markers

In this example, we demonstrate the three values of the `scroll-marker-group` property.

#### HTML

We have a basic HTML [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) list with several [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) list items.

```html hidden
<fieldset>
  <legend>Select <code>scroll-marker-group</code> value:</legend>
  <label><input type="radio" name="p" value="before" />before</label>
  <label><input type="radio" name="p" value="after" checked />after</label>
  <label><input type="radio" name="p" value="none" />none</label>
</fieldset>
```

```html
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

We convert our `<ul>` into a carousel by setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, creating a single, non-wrapping row of `<li>` elements. The [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) property is set to `auto`, meaning if the items overflow their container on the x-axis, the content will scroll horizontally. We then convert the `<ul>` into a [scroll-snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container), ensuring that items always snap into place when the container is scrolled with a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `mandatory`.

We create a scroll marker group container with the `scroll-marker-group` property, placing the group after all the content.

```css
ul {
  display: flex;
  gap: 4vw;
  padding-left: 0;
  margin: 32px 0;
  overflow-x: auto;
  overscroll-behavior-x: contain;
  scroll-snap-type: x mandatory;

  scroll-marker-group: after;
}
```

Next, we style the `<li>` elements, using the [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) property to make them `33%` of the width of the container. The [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) value of `start` makes the left-hand side of the left-most visible item snap to the left edge of the container when the content is scrolled.

```css
li {
  list-style-type: none;
  background-color: #eeeeee;
  flex: 0 0 33%;
  scroll-snap-align: start;
  text-align: center;
  line-height: 5;
}
```

We then use the [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-element to create a square marker for each list item with a red border, and apply styles to the [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element to lay out the scroll markers in a row with a `0.2em` gap between each one.

```css
li::scroll-marker {
  content: " ";
  border: 1px solid red;
  height: 1em;
  width: 1em;
}

::scroll-marker-group {
  display: flex;
  gap: 0.2em;
}
```

Finally, to ensure good user experience, we style the marker of the currently-scrolled element differently from the others, targeting the marker with the [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current) pseudoclass.

```css
::scroll-marker:target-current {
  background: red;
}
```

```css hidden
fieldset {
  width: 20em;
}

label {
  font-family: monospace;
  display: block;
}

:has([value="before"]:checked) ul {
  scroll-marker-group: before;
}
:has([value="after"]:checked) ul {
  scroll-marker-group: after;
}

:has([value="none"]:checked) ul {
  scroll-marker-group: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

Note the placement of the scroll marker group container. Check out how the keyboard tabbing order is different for `before` versus `after`, and note how the group disappears when the value is set to `none`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-marker-group)

## See also

- [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md)
- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [:target-before](Web-CSS-Reference-Selectors--target-before--6917278054.md)
- [:target-after](Web-CSS-Reference-Selectors--target-after--acaa913dfd.md)
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS Carousel Gallery](https://chrome.dev/carousel/) via chrome.dev (2025)
