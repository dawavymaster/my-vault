---
title: MDN — `box-decoration-break` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db9337b617116cece12ef2e9e42d7162dcb804699cb62328cff1716dff47c495
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — `box-decoration-break` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-repeat` CSS property](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/box-decoration-break/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/box-decoration-break/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.box-decoration-break`

## Reference text

The **`box-decoration-break`** [CSS](Web-CSS--2f6ea8623d.md) property specifies how an element's [fragments](Web-CSS-Guides-Fragmentation--dbb59003e4.md) should be rendered when broken across multiple lines, columns, or pages.

[MDN InteractiveExample — CSS Demo: box-decoration-break](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

```css interactive-example-choice
-webkit-box-decoration-break: slice;
box-decoration-break: slice;
```

```css interactive-example-choice
-webkit-box-decoration-break: clone;
box-decoration-break: clone;
```

```html interactive-example
<section id="default-example">
  <div id="example-container">
    <span id="example-element">This text breaks across multiple lines.</span>
  </div>
</section>
```

```css interactive-example
#example-container {
  width: 14rem;
}

#example-element {
  background: linear-gradient(to bottom right, #6f6f6f, black);
  color: white;
  box-shadow:
    8px 8px 10px 0 #ff1492,
    -5px -5px 5px 0 blue,
    5px 5px 15px 0 yellow;
  padding: 0 1em;
  border-radius: 16px;
  border-style: solid;
  margin-left: 10px;
  font: 24px sans-serif;
  line-height: 2;
}
```

## Syntax

```css
/* Keyword values */
box-decoration-break: slice;
box-decoration-break: clone;

/* Global values */
box-decoration-break: inherit;
box-decoration-break: initial;
box-decoration-break: revert;
box-decoration-break: revert-layer;
box-decoration-break: unset;
```

### Values

This property is specified as one of the following keyword values:

- `slice`
  - : The element is initially rendered as if its box were not fragmented, after which the rendering for this hypothetical box is sliced into pieces for each line/column/page. Note that the hypothetical box can be different for each fragment since it uses its own height if the break occurs in the inline direction, and its own width if the break occurs in the block direction. See the CSS specification for details.
- `clone`
  - : Each box fragment is rendered independently with the specified border, padding, and margin wrapping each fragment. The [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md), [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md), and [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) are applied to each fragment independently. The background is also drawn independently for each fragment, which means that a background image with [background-repeat: no-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) may nevertheless repeat multiple times.

## Description

The specified value will impact the appearance of the following properties:

- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md)
- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
- [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md)
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

## Examples

### Inline box fragments

An inline element with a box decoration may have unexpected appearance when it contains line breaks due to the initial `slice` value.
The following example shows the effect of adding `box-decoration-break: clone` to a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) that contains [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) tags:

```css hidden
body {
  display: flex;
  background-color: grey;
  justify-content: space-around;
}

span {
  padding: 0em 1em;
  border-radius: 1rem;
  border-style: solid;
  margin: 1rem;
  font: 22px sans-serif;
  line-height: 2;
}
```

```css
span {
  background: linear-gradient(to bottom right, yellow, green);
  box-shadow:
    8px 8px 10px 0px deeppink,
    -5px -5px 5px 0px blue,
    5px 5px 15px 0px yellow;
}

#clone {
  -webkit-box-decoration-break: clone;
  box-decoration-break: clone;
}
```

```html
<p>
  <span>The<br />quick<br />orange fox</span>
</p>
<p>
  <span id="clone">The<br />quick<br />orange fox</span>
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

### Block box fragments

The following example shows how block elements with box decoration look when they contain line breaks in a [multi-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md).
Notice how the result of `box-decoration-break: slice` would be the equivalent of the first [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) if stacked vertically.

```css hidden
body {
  background-color: grey;
}
span {
  padding: 0em 2em;
  border-radius: 250px;
  border-style: solid;
  margin-left: 1em;
  font: 20px sans-serif;
  line-height: 1.5;
}
```

```css
span {
  display: block;
  background: linear-gradient(to bottom right, yellow, green);
  box-shadow:
    inset 8px 8px 10px 0px deeppink,
    inset -5px -5px 5px 0px blue,
    inset 5px 5px 15px 0px yellow;
}
#base {
  width: 33%;
}
.columns {
  columns: 3;
}

.clone {
  -webkit-box-decoration-break: clone;
  box-decoration-break: clone;
}
```

```html
<div id="base">
  <span>The<br />quick<br />orange fox</span>
</div>
<br />

<h2>'box-decoration-break: slice'</h2>
<div class="columns">
  <span>The<br />quick<br />orange fox</span>
</div>

<h2>'box-decoration-break: clone'</h2>
<div class="columns">
  <span class="clone">The<br />quick<br />orange fox</span>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-decoration-break)

## See also

- [break-after](Web-CSS-Reference-Properties-break-after--72e36d48bb.md), [break-before](Web-CSS-Reference-Properties-break-before--dbd41d24f5.md), [break-inside](Web-CSS-Reference-Properties-break-inside--f8a550a69b.md)
