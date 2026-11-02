---
title: MDN — `line-height-step` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91fbc953a9c50cd63b1ae1e569a0df54ad956d7e9d158106e3e20c1cc421c93c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
upstream_status:
- experimental
---

# MDN — `line-height-step` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font` CSS property](Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`line-height` CSS property](Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/line-height-step/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/line-height-step/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.line-height-step`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step)

The **`line-height-step`** [CSS](Web-CSS--2f6ea8623d.md) property sets the step unit for line box heights. When the property is set, line box heights are rounded up to the closest multiple of the unit.

## Syntax

```css
/* Point values */
line-height-step: 18pt;

/* Global values */
line-height-step: inherit;
line-height-step: initial;
line-height-step: revert;
line-height-step: revert-layer;
line-height-step: unset;
```

### Values

This property is specified as the following value:

- `<length>`
  - : The specified [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) is used in the calculation of the line box height step.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step)

## Examples

### Setting step unit for line box height

In the following example, the height of line box in each paragraph is rounded up to the step unit. The line box in `<h1>` does not fit into one step unit and thus occupies two, but it is still centered within the two step unit.

```css
:root {
  font-size: 12pt;
  --my-grid: 18pt;
  line-height-step: var(--my-grid);
}
h1 {
  font-size: 20pt;
  margin-top: calc(2 * var(--my-grid));
}
```

The result of these rules is shown below in the following screenshot:

[Source image: How the line-height-step property affects the appearance of text.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step/line-grid-center.png)

## Specifications

Currently, no browsers support this feature.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height-step)

## See also

- [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md)
- [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [CSS Rhythmic Sizing](https://drafts.csswg.org/css-rhythm/) specification
