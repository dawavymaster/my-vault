---
title: MDN — CSS table
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Table
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 934d196b7fa048a795a41947e919457e3cfb908095b61e9365d73b1737ba0cd9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 345
---

# MDN — CSS table

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md) · [Styling tables](../learn_web_development/Learn_web_development-Core-Styling_basics-Tables--8d8f0768ad.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Table) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/table/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/table/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://www.w3.org/TR/CSS22/tables.html`

## Reference text

The **CSS table** module helps you define how to lay out table data.

This CSS module defines styles applicable to the HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, which is used to render tabular data. By default, tables are rendered as a two-dimensional grid with cells lined up in a series of consecutive rows and columns. This layout is generated from the table structure and sized according to the content of the cells. This module also enables defining the position of the table's [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md), if present.

The properties introduced in this module aren't limited to the `<table>` elements; they can be applied to any element with a table-related CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value.

## Reference

### Properties

- [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse)
- [border-spacing](Web-CSS-Reference-Properties-border-spacing--a20e79f512.md)
- [caption-side](Web-CSS-Reference-Properties-caption-side--2aba17ddf8.md)
- [empty-cells](https://developer.mozilla.org/en-US/docs/Web/CSS/empty-cells)
- [table-layout](Web-CSS-Reference-Properties-table-layout--46179f3004.md)

## Guides

- [Learn: Styling tables](../learn_web_development/Learn_web_development-Core-Styling_basics-Tables--8d8f0768ad.md)
  - : A guide to improving the appearance of HTML tables, covering table styling techniques.

- [Learn: HTML table basics](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md)
  - : An introduction to HTML tables, including the HTML for creating rows and cells, headings, and making cells span multiple columns and rows.

- [Learn: HTML table accessibility](../learn_web_development/Learn_web_development-Core-Structuring_content-Table_accessibilit--0dd536a691.md)
  - : A look at advanced HTML table features, including captions and grouping table rows into table head, body and footer sections — as well as looking at the accessibility of tables for visually impaired users.

## Related concepts

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property
- [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property
- [text-align](Web-CSS-Reference-Properties-text-align--b67fb403b7.md) property

- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
  - [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
  - [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
  - [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
  - [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
  - [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
  - [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
  - [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) keyword

- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
  - [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand
  - [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
  - [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
  - [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

- HTML table-related elements:
  - [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md)
  - [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md)
  - [colgroup](../web-html/Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md)
  - [col](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md)
  - [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md)
  - [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md)
  - [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md)
  - [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
  - [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)
  - [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Table)

> [!NOTE]
> The CSS 2.2 specification defines stable standards for web styling, including detailed specifications for table formatting. The [CSS Table Module Level 3](https://drafts.csswg.org/css-tables-3/) specification seeks to expand these capabilities with advanced features for table layout and rendering. However, the table module specification is still being developed and is not yet ready for implementation.

## See also

- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
