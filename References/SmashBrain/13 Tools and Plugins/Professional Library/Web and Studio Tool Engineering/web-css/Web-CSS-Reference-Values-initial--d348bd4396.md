---
title: MDN — `initial` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/initial
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b152f635af5ab0b6069b7a674391e481f83e827d93dcc9fa262bdfddfe13a3ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — `initial` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`color` CSS property](Web-CSS-Reference-Properties-color--f108db4a3a.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/initial) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/initial/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/initial/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.initial`

## Reference text

The **`initial`** [CSS](Web-CSS--2f6ea8623d.md) keyword applies the [initial (or default) value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of a property to an element. It can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md). With `all` set to `initial`, all CSS properties can be restored to their respective initial values in one go instead of restoring each one separately.

On [inherited properties](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md), the initial value may be unexpected. You should consider using the [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [unset](Web-CSS-Reference-Values-unset--e193069961.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), or [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md) keywords instead.

## Examples

### Basic usage

In this example, we use the `initial` keyword to reset an element's [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) property values.

#### HTML

```html
<p>
  This text is red and large.
  <em
    >This text is in the initial color (typically black) and initial size
    (typically 16px).</em
  >
  This is red and large again.
</p>
```

#### CSS

We set `color` and `font-size` on the `<p>` element, then set those properties to `initial` on the [em](../web-html/Web-HTML-Reference-Elements-em--dea393b1c3.md) element to reset them.

```css
p {
  color: red;
  font-size: 2rem;
}

em {
  color: initial;
  font-size: initial;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/initial)

With the `initial` keyword in this example, the `color` and `font-size` values on the `em` element are restored to the initial values for [`color`](Web-CSS-Reference-Properties-color--f108db4a3a.md) and [`font-size`](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), respectively.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/initial)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/initial)

## See also

- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md), and [unset](Web-CSS-Reference-Values-unset--e193069961.md) keywords
- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
