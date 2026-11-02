---
title: MDN — `corner-right-shape` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72b1f965d20e578117b4c7b2cc5d91466df3379ab6de94135bf8a79e0c0999e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
upstream_status:
- experimental
---

# MDN — `corner-right-shape` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [`border-bottom-right-radius` CSS property](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-top-right-radius` CSS property](Web-CSS-Reference-Properties-border-top-right-radius--6deb0ec616.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-right-shape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-right-shape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.corner-right-shape`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

The **`corner-right-shape`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the shape of both the corners on a box's right-hand edge, within their [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) area.

For a full description of corner shape behavior and multiple examples, see the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property page.

## Constituent properties

This property is a shorthand for the following physical properties:

- [corner-top-right-shape](Web-CSS-Reference-Properties-corner-top-right-shape--859c48d90a.md)
- [corner-bottom-right-shape](Web-CSS-Reference-Properties-corner-bottom-right-shape--45977d7bef.md)

## Syntax

```css
/* Single keyword value set for both corners */
corner-right-shape: bevel;
corner-right-shape: notch;

/* Single superellipse() value set for both corners */
corner-right-shape: superellipse(4);
corner-right-shape: superellipse(-0.9);

/* Top corner, bottom corner */
corner-right-shape: bevel notch;
corner-right-shape: notch superellipse(-0.9);

/* Global values */
corner-right-shape: inherit;
corner-right-shape: initial;
corner-right-shape: revert;
corner-right-shape: revert-layer;
corner-right-shape: unset;
```

### Values

The `corner-right-shape` property is specified using one or two [&lt;corner-shape-value&gt;](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md) values:

- If **one value** is used, it specifies the shape of **both right-hand corners**.
- If **two values** are used, the first one specifies the shape of the **top-right** corner, and the second one specifies the shape of the **bottom-right** corner.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

## Examples

You can find other related examples on the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) reference page.

### Basic `corner-right-shape` usage

#### HTML

The markup for this example contains a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

```html live-sample___basic-usage
<div></div>
```

#### CSS

We give the box some basic styles, which we've hidden for brevity. We also apply a [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), a `border-radius` of `20% 30% / 50% 40%`, and a `corner-right-shape` of `square scoop`.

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
  background-color: cyan;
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
  border-radius: 20% 30% / 50% 40%;
  corner-right-shape: square scoop;
}
```

#### Result

The rendered result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-right-shape)

## See also

- [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property
- [corner-top-shape](Web-CSS-Reference-Properties-corner-top-shape--ba76fa746e.md), [corner-bottom-shape](Web-CSS-Reference-Properties-corner-bottom-shape--a53dbfb792.md), and [corner-left-shape](Web-CSS-Reference-Properties-corner-left-shape--17e0d536fb.md)
- [corner-block-start-shape](Web-CSS-Reference-Properties-corner-block-start-shape--9ba92a21fe.md), [corner-block-end-shape](Web-CSS-Reference-Properties-corner-block-end-shape--fcb54a462d.md), [corner-inline-start-shape](Web-CSS-Reference-Properties-corner-inline-start-shape--81f1bd7da8.md), and [corner-inline-end-shape](Web-CSS-Reference-Properties-corner-inline-end-shape--393d8864d3.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [border-top-right-radius](Web-CSS-Reference-Properties-border-top-right-radius--6deb0ec616.md) and [border-bottom-right-radius](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md)
- [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
