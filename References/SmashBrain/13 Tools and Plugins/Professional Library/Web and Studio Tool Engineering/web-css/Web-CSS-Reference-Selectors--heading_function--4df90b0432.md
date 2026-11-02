---
title: MDN — `:heading()` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35527e752cb18cb70b743ea695c0633398c83059799d92975204b7df5102ac0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
upstream_status:
- experimental
---

# MDN — `:heading()` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-level attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) · [ARIA: heading role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [`:heading` CSS pseudo-class](Web-CSS-Reference-Selectors--heading--70aa1a03af.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_heading_function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_heading_function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.headingfunction`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function)

The **`:heading()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) function represents all [heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) whose levels match a comma-separated list of integers. This allows you to style elements at specific heading levels at once, rather than matching and styling them individually.

> [!NOTE]
> The `:heading()` functional pseudo-class has the same [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) as a class selector, that is, `0-1-0`. For example, `section:heading()` has a specificity of `0-1-1`.

## Syntax

```css-nolint
:heading( <integer># ) {
  /* ... */
}
```

### Parameters

The `:heading()` pseudo-class function takes a comma-separated list of [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)s that represent the heading levels to be styled.

## Usage notes

The `:heading()` functional pseudo-class matches only elements that are semantically recognized as headings. It does not match elements that use [`role="heading"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) or ['aria-level'](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) attributes.

The heading level used by `:heading()` may be different from an element's [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) in cases where the browser computes a different exposed heading level. For example, `h1:heading(3)` will match any `<h1>` element that is exposed as a level 3 heading.

## Examples

### Selecting specific heading levels

In this example, a comma-separated list of values is used to target headings at odd-numbered levels (`<h1>` and `<h3>`) and even-numbered levels (`<h2>` and `<h4>`).

```html
<h1>Heading 1</h1>
<h2>Heading 2</h2>
<h3>Heading 3</h3>
<h4>Heading 4</h4>
```

```css
:heading(1, 3) {
  color: tomato;
}
:heading(2, 4) {
  color: slateblue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:heading_function)

## See also

- [:heading](Web-CSS-Reference-Selectors--heading--70aa1a03af.md)
