---
title: MDN — `corner-start-start-shape` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2f2f612cdcb5d53b8ca35192f8faefd125e6df64818d153eb16e17ca320ef0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
upstream_status:
- experimental
---

# MDN — `corner-start-start-shape` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`border-start-start-radius` CSS property](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-start-start-shape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/corner-start-start-shape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.corner-start-start-shape`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

The **`corner-start-start-shape`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the shape of a box's block-start and inline-start corner, within its [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) area.

For a full description of corner shape behavior and multiple examples, see the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property page.

## Syntax

```css
/* Keyword values */
corner-start-start-shape: notch;
corner-start-start-shape: squircle;

/* superellipse() function values */
corner-start-start-shape: superellipse(3);
corner-start-start-shape: superellipse(-1.5);

/* Global values */
corner-start-start-shape: inherit;
corner-start-start-shape: initial;
corner-start-start-shape: revert;
corner-start-start-shape: revert-layer;
corner-start-start-shape: unset;
```

### Values

The `corner-start-start-shape` property is specified using a [&lt;corner-shape-value&gt;](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md) value.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

## Examples

You can find other related examples on the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) reference page.

### Basic `corner-start-start-shape` usage

#### HTML

The markup for this example contains a single [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

```html live-sample___basic-usage
<div></div>
```

#### CSS

We give the box some basic styles, which we've hidden for brevity. We also apply a [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), a `border-radius` of `40% 10px 10px`, and a `corner-start-start-shape` of `scoop`.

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
  border-radius: 40% 10px 10px;
  corner-start-start-shape: scoop;
}
```

#### Result

The rendered result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/corner-start-start-shape)

## See also

- [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property
- [corner-start-end-shape](Web-CSS-Reference-Properties-corner-start-end-shape--0f3597e253.md), [corner-end-start-shape](Web-CSS-Reference-Properties-corner-end-start-shape--e676fa41bf.md), and [corner-end-end-shape](Web-CSS-Reference-Properties-corner-end-end-shape--22a2e8d652.md)
- [corner-top-left-shape](Web-CSS-Reference-Properties-corner-top-left-shape--d4b13f8ed4.md), [corner-top-right-shape](Web-CSS-Reference-Properties-corner-top-right-shape--859c48d90a.md), [corner-bottom-left-shape](Web-CSS-Reference-Properties-corner-bottom-left-shape--768f8885a2.md), and [corner-bottom-right-shape](Web-CSS-Reference-Properties-corner-bottom-right-shape--45977d7bef.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)
- [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
