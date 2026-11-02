---
title: MDN — `<display-outside>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 019caa821436b536240611a17b26da1ae371d2cb892ed4af9e24116515b7fb86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — `<display-outside>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md) · [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md) · [`<display-box>` CSS type](Web-CSS-Reference-Values-display-box--2e587b0fe3.md) · [`<display-inside>` CSS type](Web-CSS-Reference-Values-display-inside--6487ff3002.md) · [`<display-internal>` CSS type](Web-CSS-Reference-Values-display-internal--571fcfcd70.md) · [`<display-legacy>` CSS type](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-outside/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-outside/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `['css.properties.display.block', 'css.properties.display.inline']`

## Reference text

The `<display-outside>` keywords specify the element's outer [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) type, which is essentially its role in flow layout. These keywords are used as values of the `display` property, and can be used for legacy purposes as a single keyword, or as defined in the Level 3 specification alongside a value from the [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md) keywords.

## Syntax

Valid `<display-outside>` values:

- `block`
  - : The element generates a block element box, generating line breaks both before and after the element when in the normal flow.
- `inline`
  - : The element generates one or more inline element boxes that do not generate line breaks before or after themselves. In normal flow, the next element will be on the same line if there is space.

> [!NOTE]
> When browsers encounter a display property with only an **outer** `display` value (e.g., `display: block` or `display: inline`), the inner value defaults to `flow` (e.g., `display: block flow` and `display: inline flow`).
> This is backwards-compatible with single-keyword syntax.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside)

## Examples

In the following example, span elements (normally displayed as inline elements) are set to `display: block` and so break onto new lines and expand to fill their container in the inline dimension.

### HTML

```html
<span>span 1</span> <span>span 2</span>
```

### CSS

```css
span {
  display: block;
  border: 1px solid rebeccapurple;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-outside)

## See also

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
  - [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
  - [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
  - [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)

- [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md)
- [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md)
