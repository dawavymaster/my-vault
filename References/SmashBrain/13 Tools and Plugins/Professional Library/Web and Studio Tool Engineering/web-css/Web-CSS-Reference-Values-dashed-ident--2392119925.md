---
title: MDN — `<dashed-ident>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-ident
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef4c8e6d1723f2e1c56cb1ccc2f791161f1e2edaccdda695450f9abd438f5ba5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 312
---

# MDN — `<dashed-ident>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [`@color-profile` CSS at-rule](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`font-palette` CSS property](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-ident) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/dashed-ident/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/dashed-ident/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-values/#dashed-idents`

## Reference text

The **`<dashed-ident>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) is a case-sensitive [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) starting with two dashes that denotes an arbitrary string used as an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier).

## Syntax

The syntax of `<dashed-ident>` is similar to CSS identifiers (such as property names), except that it is case-sensitive. It is a user-defined identifier preceded by two dashes (`--`).

The double dash at the beginning makes them easily identifiable when reading through a CSS code block, and helps to avoid name clashes with standard CSS keywords.

Just like [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)s, `<dashed-ident>`s are defined by the user. However, some `<custom-ident>`s are defined by the CSS language itself; `<dashed-ident>`s will never be defined in CSS.

## Examples

### Using with CSS custom properties

When a `<dashed-ident>` is used as a [CSS custom property](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md), the property is declared first, and then the `<dashed-ident>` is used within a [CSS `var()` function](Web-CSS-Reference-Values-var--5d74ca948d.md).

```css
html {
  --primary-color: red;
  --secondary-color: blue;
  --tertiary-color: green;
}

h1,
h4 {
  color: var(--primary-color);
}

h2,
h5 {
  color: var(--secondary-color);
}

h3,
h6 {
  color: var(--tertiary-color);
}
```

### Using with @color-profile

When a `<dashed-ident>` is used with the [@color-profile](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) at-rule, the at-rule is declared first, and then the `<dashed-ident>` is used within a [CSS `color()` function](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md).

```css
@color-profile --my-color-profile {
  src: url("https://example.org/SWOP2006_Coated5v2.icc");
}

.header {
  background-color: color(--my-color-profile 0% 70% 20% 0%);
}
```

### Using with @font-palette-values

When a `<dashed-ident>` is used with the [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule, the at-rule is declared first, and then the `<dashed-ident>` is used as the value for the [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) property.

```css
@font-palette-values --my-palette {
  font-family: "Bixa";
  base-palette: 1;
  override-colors: 0 red;
}

h1,
h2,
h3,
h4 {
  font-palette: --my-palette;
}
```

### Using with env() and param()

When a `<dashed-dent>` is used in an external resource in an [env](Web-CSS-Reference-Values-env--659414c4d2.md) CSS function, it can be updated using the [param](Web-CSS-Reference-Values-param--188077ecdc.md) CSS function.

```svg
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <path fill="env(--color, black)" d="..." />
</svg>
```

```css
path:hover {
  link-parameters: param(--color, tomato);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/dashed-ident)

## Browser compatibility

_As this type is not a real type but a convenience type used to simplify the definition of other CSS syntax, there is no browser compatibility information as such._

## See also

- [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
- [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
