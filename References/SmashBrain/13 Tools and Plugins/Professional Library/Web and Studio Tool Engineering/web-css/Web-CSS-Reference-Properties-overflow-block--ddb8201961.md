---
title: MDN — `overflow-block` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cbe2f24c0f7f077987d9208dde6420c5e0b47e18af9f30c8b84dbe27258c5918
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — `overflow-block` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) · [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overflow-block/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overflow-block/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overflow-block`

## Reference text

The **`overflow-block`** [CSS](Web-CSS--2f6ea8623d.md) property sets what shows when content overflows the block start and block end edges of a box. This may be nothing, a scroll bar, or the overflow content.

> [!NOTE]
> The `overflow-block` property maps to [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md) or [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) depending on the writing mode of the document.

## Syntax

```css
/* Keyword values */
overflow-block: visible;
overflow-block: hidden;
overflow-block: clip;
overflow-block: scroll;
overflow-block: auto;

/* Global values */
overflow-block: inherit;
overflow-block: initial;
overflow-block: revert;
overflow-block: revert-layer;
overflow-block: unset;
```

The `overflow-block` property is specified as a single [&lt;overflow&gt;](Web-CSS-Reference-Values-overflow_value--a8f3913c01.md) keyword value:

### Values

- `visible`
  - : Content is not clipped and may be rendered outside the padding box's block start and block end edges.
- `hidden`
  - : Content is clipped if necessary to fit the block dimension in the padding box. No scrollbars are provided.
- `clip`
  - : Overflow content is clipped at the element's overflow clip edge that is defined using the [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) property.
- `scroll`
  - : Content is clipped if necessary to fit in the block dimension in the padding box. Browsers display scrollbars whether or not any content is actually clipped. (This prevents scrollbars from appearing or disappearing when the content changes.) Printers may still print overflowing content.
- `auto`
  - : Depends on the user agent. If content fits inside the padding box, it looks the same as `visible`, but still establishes a new block-formatting context.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block)

## Examples

### HTML

```html
<ul>
  <li>
    <code>overflow-block: hidden</code> (hides the text outside the box)
    <div id="hidden">
      Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim
      veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea
      commodo consequat. Duis aute irure dolor in reprehenderit in voluptate
      velit esse cillum dolore eu fugiat nulla pariatur.
    </div>
  </li>

  <li>
    <code>overflow-block: scroll</code> (always adds a scrollbar)
    <div id="scroll">
      Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim
      veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea
      commodo consequat. Duis aute irure dolor in reprehenderit in voluptate
      velit esse cillum dolore eu fugiat nulla pariatur.
    </div>
  </li>

  <li>
    <code>overflow-block: clip</code> (hides the text outside the box beyond the
    overflow clip edge)
    <div id="clip">
      Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim
      veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea
      commodo consequat. Duis aute irure dolor in reprehenderit in voluptate
      velit esse cillum dolore eu fugiat nulla pariatur.
    </div>
  </li>

  <li>
    <code>overflow-block: visible</code> (displays the text outside the box if
    needed)
    <div id="visible">
      Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim
      veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea
      commodo consequat. Duis aute irure dolor in reprehenderit in voluptate
      velit esse cillum dolore eu fugiat nulla pariatur.
    </div>
  </li>

  <li>
    <code>overflow-block: auto</code> (on most browsers, equivalent to
    <code>scroll</code>)
    <div id="auto">
      Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim
      veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea
      commodo consequat. Duis aute irure dolor in reprehenderit in voluptate
      velit esse cillum dolore eu fugiat nulla pariatur.
    </div>
  </li>
</ul>
```

### CSS

```css
div {
  border: 1px solid black;
  width: 250px;
  height: 100px;
  margin-bottom: 120px;
}

#hidden {
  overflow-block: hidden;
}
#scroll {
  overflow-block: scroll;
}
#clip {
  overflow-block: clip;
}
#visible {
  overflow-block: visible;
}
#auto {
  overflow-block: auto;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-block)

## See also

- [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md), [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md), [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow), [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md), [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md), [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md), [clip](https://developer.mozilla.org/en-US/docs/Web/CSS/clip), [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [CSS logical properties](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scrollbars style](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) module
- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md)
- [Learn: Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
