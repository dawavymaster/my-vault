---
title: MDN — `overflow-inline` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 81e3f537934d2be1adbb555d184ce4c07b6fdd09ce3304820e8add067d60379b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — `overflow-inline` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) · [`overflow-x` CSS property](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overflow-inline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overflow-inline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overflow-inline`

## Reference text

The **`overflow-inline`** [CSS](Web-CSS--2f6ea8623d.md) property sets what shows when content overflows the inline start and end edges of a box. This may be nothing, a scroll bar, or the overflow content.

> [!NOTE]
> The `overflow-inline` property maps to [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md) or [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) depending on the writing mode of the document.

## Syntax

```css
/* Keyword values */
overflow-inline: visible;
overflow-inline: hidden;
overflow-inline: clip;
overflow-inline: scroll;
overflow-inline: auto;

/* Global values */
overflow-inline: inherit;
overflow-inline: initial;
overflow-inline: revert;
overflow-inline: revert-layer;
overflow-inline: unset;
```

### Values

This property is specified as one of the following [&lt;overflow&gt;](Web-CSS-Reference-Values-overflow_value--a8f3913c01.md) keyword values:

- `visible`
  - : Content is not clipped and may be rendered outside the padding box's inline start and end edges.
- `hidden`
  - : Content is clipped if necessary to fit the inline dimension in the padding box. No scrollbars are provided.
- `clip`
  - : Overflow content is clipped at the element's overflow clip edge that is defined using the [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) property.
- `scroll`
  - : Content is clipped if necessary to fit in the padding box in the inline dimension. Browsers display scrollbars whether or not any content is actually clipped. (This prevents scrollbars from appearing or disappearing when the content changes.) Printers may still print overflowing content.
- `auto`
  - : Depends on the user agent. If content fits inside the padding box, it looks the same as `visible`, but still establishes a new block-formatting context. Desktop browsers provide scrollbars if content overflows.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline)

## Examples

### Setting inline overflow behavior

#### HTML

```html
<ul>
  <li>
    <code>overflow-inline: hidden</code> (hides the text outside the box)
    <div id="div1">ABCDEFGHIJKLMOPQRSTUVWXYZABCDEFGHIJKLMOPQRSTUVWXYZ</div>
  </li>

  <li>
    <code>overflow-inline: scroll</code> (always adds a scrollbar)
    <div id="div2">ABCDEFGHIJKLMOPQRSTUVWXYZABCDEFGHIJKLMOPQRSTUVWXYZ</div>
  </li>

  <li>
    <code>overflow-inline: visible</code> (displays the text outside the box if
    needed)
    <div id="div3">ABCDEFGHIJKLMOPQRSTUVWXYZABCDEFGHIJKLMOPQRSTUVWXYZ</div>
  </li>

  <li>
    <code>overflow-inline: auto</code> (equivalent to <code>scroll</code>
    in most browsers)
    <div id="div4">ABCDEFGHIJKLMOPQRSTUVWXYZABCDEFGHIJKLMOPQRSTUVWXYZ</div>
  </li>

  <li>
    <code>overflow-inline: clip</code> (hides the text outside the box beyond
    the overflow clip edge)
    <code>clip</code>
    <div id="div5">ABCDEFGHIJKLMOPQRSTUVWXYZABCDEFGHIJKLMOPQRSTUVWXYZ</div>
  </li>
</ul>
```

#### CSS

```css
div {
  border: 1px solid black;
  width: 250px;
  margin-bottom: 12px;
}

#div1 {
  overflow-inline: hidden;
}
#div2 {
  overflow-inline: scroll;
}
#div3 {
  overflow-inline: visible;
}
#div4 {
  overflow-inline: auto;
}
#div5 {
  overflow-inline: clip;
  overflow-clip-margin: 2em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-inline)

## See also

- [clip](https://developer.mozilla.org/en-US/docs/Web/CSS/clip), [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display), [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow), [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block), [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin), [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md), [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md), [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md), [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS logical properties](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md)
- [Learn: Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
