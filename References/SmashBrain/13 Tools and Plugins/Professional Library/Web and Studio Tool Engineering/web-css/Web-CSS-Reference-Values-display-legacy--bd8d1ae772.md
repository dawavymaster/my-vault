---
title: MDN — `<display-legacy>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95bb246fab867c37d9e106027619f81f8a11c63146ae3eb1168fe0fd94ebc9b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
---

# MDN — `<display-legacy>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<display-box>` CSS type](Web-CSS-Reference-Values-display-box--2e587b0fe3.md) · [`<display-inside>` CSS type](Web-CSS-Reference-Values-display-inside--6487ff3002.md) · [`<display-internal>` CSS type](Web-CSS-Reference-Values-display-internal--571fcfcd70.md) · [`<display-outside>` CSS type](Web-CSS-Reference-Values-display-outside--f15554de45.md) · [`<table>` HTML table element](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-legacy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-legacy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `['css.properties.display.inline-block', 'css.properties.display.inline-table', 'css.properties.display.inline-flex', 'css.properties.display.inline-grid']`
- spec-urls: `https://drafts.csswg.org/css-display/#typedef-display-legacy`

## Reference text

CSS 2 used a single-keyword syntax for the `display` property, requiring separate keywords for block-level and inline-level variants of the same layout mode. This page details those values.

## Syntax

Valid `<display-legacy>` values:

- `inline-block`
  - : The element generates a block element box that will be flowed with surrounding content as if it were a single inline box (behaving much like a replaced element would).

    It is equivalent to `inline flow-root`.

- `inline-table`
  - : The `inline-table` value does not have a direct mapping in HTML. It behaves like an HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, but as an inline box, rather than a block-level box. Inside the table box is a block-level context.

    It is equivalent to `inline table`.

- `inline-flex`
  - : The element behaves like an inline element and lays out its content according to the flexbox model.

    It is equivalent to `inline flex`.

- `inline-grid`
  - : The element behaves like an inline element and lays out its content according to the grid model.

    It is equivalent to `inline grid`.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy)

## Examples

In the below example, we are creating an inline flex container with the legacy keyword inline-flex.

### HTML

```html
<div class="container">
  <div>Flex Item</div>
  <div>Flex Item</div>
</div>

Not a flex item
```

### CSS

```css
.container {
  display: inline-flex;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy)

In the new syntax the inline flex container would be created using two values, inline for the outer display type, and flex for the inner display type.

```css
.container {
  display: inline flex;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-legacy)

## See also

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
  - [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
  - [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
  - [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
