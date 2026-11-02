---
title: MDN — `corner-block-start-shape` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0df711feab84bd4bdf1f78695b61063527d02d9e334b6fd35fd5771cae30aa2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
upstream_status:
- experimental
---

# MDN — `corner-block-start-shape` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-start-end-radius` CSS property](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md) · [`border-start-start-radius` CSS property](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-block-start-shape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-block-start-shape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.corner-block-start-shape`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

The **`corner-block-start-shape`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the shape of both the corners on a box's block-start edge, within their [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) area.

For a full description of corner shape behavior and multiple examples, see the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property page.

## Constituent properties

This property is a shorthand for the following logical properties:

- [corner-start-start-shape](Web-CSS-Reference-Properties-corner-start-start-shape--e7bf9fbbcb.md)
- [corner-start-end-shape](Web-CSS-Reference-Properties-corner-start-end-shape--0f3597e253.md)

## Syntax

```css
/* Single keyword value set for both corners */
corner-block-start-shape: notch;
corner-block-start-shape: squircle;

/* Single superellipse() value set for both corners */
corner-block-start-shape: superellipse(2.7);
corner-block-start-shape: superellipse(-2.5);

/* Block-start/inline-start corner, block-start/inline-end corner */
corner-block-start-shape: notch squircle;
corner-block-start-shape: notch superellipse(-2.5);

/* Global values */
corner-block-start-shape: inherit;
corner-block-start-shape: initial;
corner-block-start-shape: revert;
corner-block-start-shape: revert-layer;
corner-block-start-shape: unset;
```

### Values

The `corner-block-start-shape` property is specified using one or two [&lt;corner-shape-value&gt;](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md) values:

- If **one value** is used, it specifies the shape of both **block-start** corners.
- If **two values** are used, the first one specifies the shape of the **block-start/inline-start** corner, and the second one specifies the shape of the **block-start/inline-end** corner.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

## Examples

You can find other related examples on the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) reference page.

### Basic `corner-block-start-shape` usage

#### HTML

The markup for this example contains a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

```html live-sample___basic-usage
<div></div>
```

#### CSS

We give the box some basic styles, which we've hidden for brevity. We also apply a [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), a `border-radius` of `40px 60px`, and a `corner-block-start-shape` of `scoop notch`.

```css hidden live-sample___basic-usage
body {
  font-family: "Helvetica", "Arial", sans-serif;
  width: 240px;
  margin: 20px auto;
}

div {
  width: 100%;
  height: 180px;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: goldenrod;
  background-image: linear-gradient(
    to bottom,
    rgb(255 255 255 / 0),
    rgb(255 255 255 / 0.5)
  );
}
```

```css live-sample___basic-usage
div {
  box-shadow: 1px 1px 3px gray;
  border-radius: 40px 60px;
  corner-block-start-shape: scoop notch;
}
```

#### Result

The rendered result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-block-start-shape)

## See also

- [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property
- [corner-block-end-shape](Web-CSS-Reference-Properties-corner-block-end-shape--fcb54a462d.md), [corner-inline-start-shape](Web-CSS-Reference-Properties-corner-inline-start-shape--81f1bd7da8.md), and [corner-inline-end-shape](Web-CSS-Reference-Properties-corner-inline-end-shape--393d8864d3.md)
- [corner-top-shape](Web-CSS-Reference-Properties-corner-top-shape--ba76fa746e.md), [corner-bottom-shape](Web-CSS-Reference-Properties-corner-bottom-shape--a53dbfb792.md), [corner-left-shape](Web-CSS-Reference-Properties-corner-left-shape--17e0d536fb.md), and [corner-right-shape](Web-CSS-Reference-Properties-corner-right-shape--c08f1adde8.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md) and [border-start-end-radius](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md)
- [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
