---
title: MDN — `:heading` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af1254aa4b7f58e12492f179af0455a06f294eb2f39a27073876287c271ada6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
upstream_status:
- experimental
---

# MDN — `:heading` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: heading role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [`:heading()` CSS pseudo-class](Web-CSS-Reference-Selectors--heading_function--4df90b0432.md) · [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_heading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_heading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.heading`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading)

The **`:heading`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches all [heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) in a document.

## Syntax

```css
:heading {
  /* ... */
}
```

## Description

The `:heading` pseudo-class allows you to style all headings at once, rather than matching and styling them individually.

This pseudo-class matches only elements that by default are semantically recognized as headings (`<h1>` through `<h6>`). Elements with [`role="heading"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) are not matched; you can select those by using the `[role="heading"]` [attribute selector](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md).

The `:heading` pseudo-class has the same [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) as a class selector, that is, `0-1-0`. So `:heading` has a specificity of `0-1-0`, whereas `h1, h2, h3, h4, h5, h6` would have a specificity of `0-0-1` and `section:heading` would have a specificity of `0-1-1`.

## Examples

### Styling all headings

In this example, we use the `:heading` pseudo-class to style multiple levels of headings.

#### HTML

The document contains headings at three different levels, along with [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) paragraph elements.

```html
<h1>Mastering CSS</h1>
<h2>Chapter 1: Selectors</h2>
<p>
  A CSS selector is the part of a CSS rule that describes what elements in a
  document the rule will match.
</p>
<h3>1.1 Pseudo-classes</h3>
<p>
  CSS pseudo-classes enable selecting elements based on information that lies
  outside of the document tree.
</p>
```

#### CSS

We set the heading elements to be italic and tomato red.

```css
:heading {
  color: tomato;
  font-style: italic;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading)

The `:heading` pseudo-class applies the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) to all the headings in the document, but not the paragraphs:

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading)

## See also

- [`:heading()`](Web-CSS-Reference-Selectors--heading_function--4df90b0432.md)
