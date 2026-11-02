---
title: MDN — `corner-bottom-right-shape` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 532a5aac8d9fb01b758c71b445e627a7a6fb6273547befa7fd81968a4d3e3644
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
upstream_status:
- experimental
---

# MDN — `corner-bottom-right-shape` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [`border-bottom-right-radius` CSS property](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-bottom-right-shape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-bottom-right-shape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.corner-bottom-right-shape`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

The **`corner-bottom-right-shape`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the shape of a box's bottom-right corner, within its [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) area.

For a full description of corner shape behavior and multiple examples, see the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property page.

## Syntax

```css
/* Keyword values */
corner-bottom-right-shape: notch;
corner-bottom-right-shape: scoop;

/* superellipse() function values */
corner-bottom-right-shape: superellipse(1.7);
corner-bottom-right-shape: superellipse(-3);

/* Global values */
corner-bottom-right-shape: inherit;
corner-bottom-right-shape: initial;
corner-bottom-right-shape: revert;
corner-bottom-right-shape: revert-layer;
corner-bottom-right-shape: unset;
```

### Values

The `corner-bottom-right-shape` property is specified using a [&lt;corner-shape-value&gt;](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md) value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

## Examples

You can find other related examples on the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) reference page.

### Basic `corner-bottom-right-shape` usage

#### HTML

The markup for this example contains a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

```html live-sample___basic-usage
<div></div>
```

#### CSS

We give the box some basic styles, which we've hidden for brevity. We also apply a [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), a `border-radius` of `30% / 20%`, and a `corner-bottom-right-shape` of `notch`.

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
  border-radius: 30% / 20%;
  corner-bottom-right-shape: notch;
}
```

#### Result

The rendered result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-bottom-right-shape)

## See also

- [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property
- [corner-top-left-shape](Web-CSS-Reference-Properties-corner-top-left-shape--d4b13f8ed4.md), [corner-top-right-shape](Web-CSS-Reference-Properties-corner-top-right-shape--859c48d90a.md), and [corner-bottom-left-shape](Web-CSS-Reference-Properties-corner-bottom-left-shape--768f8885a2.md)
- [corner-start-start-shape](Web-CSS-Reference-Properties-corner-start-start-shape--e7bf9fbbcb.md), [corner-start-end-shape](Web-CSS-Reference-Properties-corner-start-end-shape--0f3597e253.md), [corner-end-start-shape](Web-CSS-Reference-Properties-corner-end-start-shape--e676fa41bf.md), and [corner-end-end-shape](Web-CSS-Reference-Properties-corner-end-end-shape--22a2e8d652.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [border-bottom-right-radius](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md)
- [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
