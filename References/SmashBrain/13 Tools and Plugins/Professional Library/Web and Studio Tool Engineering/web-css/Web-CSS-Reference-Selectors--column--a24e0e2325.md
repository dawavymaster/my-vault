---
title: MDN — `::column` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66d5f5ee94b96af8fad78d8fe82d049c7cabcbe0cc5afb9d0710adf7c7e2b2b1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 824
upstream_status:
- experimental
---

# MDN — `::column` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) · [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_column/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_column/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.column`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column)

The **`::column`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents the individual columns generated when a container is set to display its content in multiple columns via [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md). The `::column` pseudo-element enables applying styles that do not affect the layout to these generated fragments.

## Syntax

```css-nolint
::column {
  /* ... */
}
```

## Description

When CSS multi-column layout is used to lay out a container's content in multiple columns (for example, using the [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) property), `::column` pseudo-elements are generated to contain each individual column.

The `::column` pseudo-element only accepts scroll snap properties that apply to elements inside a scroll container, including [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md), [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md), and [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md).

The `::column` pseudo-element can have a [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-element. Other pseudo-elements like [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) are not generated on `::column`. Applying `::column::scroll-marker` creates a marker for every column of the originating [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md), with the `::scroll-marker` pseudo-elements inheriting from the `::column` pseudo-element's originating element rather than the `::column` itself.

This is useful for [CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) — `::column` can be used to generate `::scroll-marker` pseudo-elements for each column, and set them as [snap targets](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#snap_target) using [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md).

While the styling that can be applied to `::column` is very limited, it may be expanded in the future. Any properties and values supported in the future will be limited to ones that do not affect layout.

## Examples

### Scrolling column layout

This demo creates a responsive container that snaps each "page" of content into place. It uses the [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) property and the `::column` pseudo-element to create content columns that span the full width of their parent [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container), which can be scrolled horizontally. Each column contains one or more list items, which vary in number depending on the viewport width.

#### HTML

The HTML consists of an [unordered list](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), with each [list item](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) containing some sample content:

```html-nolint
<ul>
...
  <li>
    <h2>Item 1</h2>
  </li>
...
</ul>
```

```html hidden live-sample___column-layout-example live-sample___carousel-example
<ul>
  <li>
    <h2>Item 1</h2>
  </li>
  <li>
    <h2>Item 2</h2>
  </li>
  <li>
    <h2>Item 3</h2>
  </li>
  <li>
    <h2>Item 4</h2>
  </li>
  <li>
    <h2>Item 5</h2>
  </li>
  <li>
    <h2>Item 6</h2>
  </li>
  <li>
    <h2>Item 7</h2>
  </li>
  <li>
    <h2>Item 8</h2>
  </li>
  <li>
    <h2>Item 9</h2>
  </li>
  <li>
    <h2>Item 10</h2>
  </li>
  <li>
    <h2>Item 11</h2>
  </li>
  <li>
    <h2>Item 12</h2>
  </li>
  <li>
    <h2>Item 13</h2>
  </li>
  <li>
    <h2>Item 14</h2>
  </li>
  <li>
    <h2>Item 15</h2>
  </li>
</ul>
```

#### CSS

The list is given a fixed [height](Web-CSS-Reference-Properties-height--40f535d07f.md) and a [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) of `100vw` to make it span the full width of the viewport. An [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) value of `scroll` is then set so that the content will scroll horizontally, and [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) is used to snap to each item or "page" — a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `x mandatory` is used to make the list into a [scroll snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container). Finally, a [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) value of `1` is set to force the list contents to display as a single column. A [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md) value of `center` is also applied, to align the content with the center of the list.

```css hidden live-sample___column-layout-example live-sample___carousel-example
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: "Helvetica", "Arial", sans-serif;
}
```

```css live-sample___column-layout-example live-sample___carousel-example
ul {
  width: 100vw;
  height: 300px;
  padding: 10px;

  overflow-x: scroll;
  scroll-snap-type: x mandatory;

  columns: 1;
  text-align: center;
}
```

The list items are then styled:

- A [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `inline-block` is set to make the list items sit alongside one another and make the list scroll horizontally.
- A fixed [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) has been set on them.
- A `text-align` value of `left` is set on them to override the `text-align: center` set on the parent container, so the item content will be left-aligned.
- Every even-numbered list item is given a different background-color via [:nth-child()](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md), so that it is easier to see the scrolling effect.

```css live-sample___column-layout-example live-sample___carousel-example
li {
  list-style-type: none;

  display: inline-block;
  height: 100%;
  width: 200px;
  text-align: left;

  background-color: #eeeeee;
  outline: 1px solid #dddddd;
  padding: 0 20px;
  margin: 0 10px;
}

li:nth-child(even) {
  background-color: cyan;
}
```

The [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) property is set on the `::column` pseudo-elements — which represent the content columns generated by the `columns` property — so that when scrolled, a column is snapped to be centered within the scroll container.

```css live-sample___column-layout-example live-sample___carousel-example
ul::column {
  scroll-snap-align: center;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column)

### Column-based carousel with scroll markers

Expanding on the previous example, we will create scroll markers to enable direct navigation to different columns by applying a [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) to the container and a [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) to each `::column` pseudo-element. The HTML remains unchanged.

#### CSS

We create a scroll marker group with the [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) property, placing the group after all the content:

```css live-sample___carousel-example
ul {
  scroll-marker-group: after;
}
```

We then apply styles to the [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) pseudo-element to lay out the scroll markers in the center of the row with a `0.4em` gap between each one:

```css live-sample___carousel-example
::scroll-marker-group {
  display: flex;
  gap: 0.4em;
  place-content: center;
}
```

Finally, we use the [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-element to create a round, transparent marker for each list item with a black border, then style the marker of the currently-scrolled element differently from the others, targeting the marker with the [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current) pseudo-class:

```css live-sample___carousel-example
ul::column::scroll-marker {
  content: "";
  width: 16px;
  height: 16px;
  background-color: transparent;
  border: 2px solid black;
  border-radius: 10px;
}

ul::column::scroll-marker:target-current {
  background-color: black;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column)

Try pressing the scroll markers to jump straight to each page. Note how the current marker is highlighted so you can see where you are in the pagination. Also try tabbing to the scroll marker group, then use the cursor keys to cycle through each page.

See [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) for more carousel examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::column)

## See also

- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
- [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS Carousel Gallery](https://chrome.dev/carousel/) via chrome.dev (2025)
