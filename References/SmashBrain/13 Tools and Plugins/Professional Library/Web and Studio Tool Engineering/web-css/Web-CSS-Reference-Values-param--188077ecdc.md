---
title: MDN — `param()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9696241bc2dc084e4021e5621a67783ba7da1cba1cdd701443ed6d264d02350a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
upstream_status:
- experimental
---

# MDN — `param()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<dashed-ident>` CSS type](Web-CSS-Reference-Values-dashed-ident--2392119925.md) · [`env()` CSS function](Web-CSS-Reference-Values-env--659414c4d2.md) · [`url()` CSS function](Web-CSS-Reference-Values-url_function--0d0626b266.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/param/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/param/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.param`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param)

The **`param()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is used to set link parameters. This can be done using the [link-parameters](https://developer.mozilla.org/en-US/docs/Web/CSS/link-parameters) CSS function, in the fragment URL of an external resource, or in the [`<url-modifier>`](Web-CSS-Reference-Values-url_function--0d0626b266.md) of the `url()` CSS function.

## Syntax

```css
/* a single value */
param(--color, red);

/* multiple values */
param(--color1, red),
param(--color2, blue),
param(--color3, green);
```

## Values

- [`<dashed-ident>`](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
  - : A `<dashed-ident>` is a user-defined variable that is used as an identifier in the [env](Web-CSS-Reference-Values-env--659414c4d2.md) CSS function to update the value.

- `<declaration_value>` *[optional]*
  - : A `<declaration_value>` is the value of the attribute being updated. If the `<declaration-value>` is omitted, it represents an empty value.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param)

## Examples

All of the following examples use the same SVG file, which has attributes set with [env](Web-CSS-Reference-Values-env--659414c4d2.md) CSS function.

```svg
<!-- example of the code in the external SVG file -->
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <rect
    width="100"
    height="100"
    stroke="env(--color1, chartreuse)"
    stroke-width="10"
    fill="env(--color2, darkgreen)"
   />
</svg>
```

### Using `link-parameters` property

In this example the SVG attributes are updated with the [link-parameters](https://developer.mozilla.org/en-US/docs/Web/CSS/link-parameters) CSS property and `param()` function.

```html
<div class="squares">
  <img
    class="original"
    src="square.svg"
    alt="A square with a chartreuse border and a dark green fill." />
  <img
    class="greyscale"
    src="square.svg"
    alt="A square with a slate grey border and a light grey fill." />
  <img
    class="high-contrast"
    src="square.svg"
    alt="A square with a fuchsia border and a yellow fill." />
</div>
```

```css hidden
.squares {
  height: 200px;
  display: flex;
  flex-direction: row;
  justify-content: space-between;
}
img {
  height: 100%;
}
```

```css-nolint
.greyscale {
  link-parameters:
    param(--color1, slategrey),
    param(--color2, lightgrey);
  &:hover {
    link-parameters:
      param(--color1, lightgrey),
      param(--color2, slategrey);
  }
}
.high-contrast {
  link-parameters:
    param(--color1, fuchsia),
    param(--color2, yellow);
  &:hover {
    link-parameters:
      param(--color1, yellow),
      param(--color2, fuchsia);
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param)

### Passing `param()` into URL modifier

In this example the SVG attributes are updated by passing the `param()` function into the URL fragment of the [`src`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML element.

```html-nolint
<img
  src="square.svg#param(--color1, slategrey)&param(--color2, lightgrey)"
  alt="A square with a slate grey border and a light grey fill."
/>
```

### Using `param()` with `background-image` property

In this example the SVG attributes are updated by passing the `param()` function into the [url()](https://developer.mozilla.org/en-US/docs/Web/CSS/url) data type of the [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) CSS property.

```css-nolint
.foo {
  background-image: url(
    "square.svg"
    param(--color1, slategrey)
    param(--color2, lightgrey)
  );
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/param)

## See also

- [link-parameters](https://developer.mozilla.org/en-US/docs/Web/CSS/link-parameters)
- [env](Web-CSS-Reference-Values-env--659414c4d2.md)
