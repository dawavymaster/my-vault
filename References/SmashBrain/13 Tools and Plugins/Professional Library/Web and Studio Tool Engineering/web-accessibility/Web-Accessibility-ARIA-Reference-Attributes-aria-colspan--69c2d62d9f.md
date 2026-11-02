---
title: 'MDN — ARIA: aria-colspan attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colspan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37b96ad0ee26001e8b9ca99f8554c8fbf0aa14d34978309b7f24f7b97a7d8e4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 583
---

# MDN — ARIA: aria-colspan attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-colindex attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) · [ARIA: aria-rowspan attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md) · [ARIA: cell role](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) · [ARIA: grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: gridcell role](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colspan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colspan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-colspan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-colspan`

## Reference text

The `aria-colspan` attribute defines the number of columns spanned by a cell or gridcell within a [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md), [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md).

## Description

Intended for [`cell`s](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) and [`gridcell`s](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md) which are not contained in a native HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), the `aria-colspan` property value defines the number of columns spanned by an individual cell an ARIA [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md), [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), or [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md).

In HTML, [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements have the [`colspan`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute. When using the semantic [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), use the native `colspan` attribute as designed. This ARIA attribute is intended for cells and gridcells which are not contained in a native table, and will be ignored if used on a cell in a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md).

> [!NOTE]
> The first rule of ARIA use is if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. Employ HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) elements, including [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) and [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) with the `colspan` attribute instead of non-semantic elements with ARIA roles and attributes whenever possible.

The value of `aria-colspan` should be a positive integer. The default or assumed value of a cell span is 1. Make sure that the included value does cause the cell or gridcell to overlap the next cell or gridcell in the same row and does not cause the cell to span outside of the containing table, grid, or treegrid.

## Example

The following is an example of part of a bowling tournament league scoring spreadsheet. Each game spans 10 frames, and each frame spans a 3 scores: two balls and the current total. The 10th (and last) frame in each game spans 4 columns in case someone is scoring all strikes.

```html
<div role="grid" aria-rowcount="27">
  aria-label="Bowling League Scores"
  <div role="rowgroup">
    <div role="row" aria-rowindex="1">
      <!--
            aria-rowspan and aria-colspan provide
            assistive technologies with the correct data cell header information
            when header cells span more than one row or column.
          -->

      <span role="columnheader" aria-rowspan="2">Team</span>
      <span role="columnheader" aria-colspan="2">Player</span>
      <span role="columnheader" aria-colspan="31">Game 1 Frames</span>
      <span role="columnheader" aria-colspan="31">Game 2 Frames</span>
      <span role="columnheader" aria-colspan="31">Game 3 Frames</span>
      <span role="columnheader" aria-rowspan="2">Total</span>
    </div>
    <div role="row" aria-rowindex="2">
      <span role="columnheader">Last Name</span>
      <span role="columnheader">First Name</span>
      <span role="columnheader" aria-colspan="3">1</span>
      <span role="columnheader" aria-colspan="3">2</span>
      <span role="columnheader" aria-colspan="3">3</span>
      <span role="columnheader" aria-colspan="3">4</span>
      <span role="columnheader" aria-colspan="3">5</span>
      <span role="columnheader" aria-colspan="3">6</span>
      <span role="columnheader" aria-colspan="3">7</span>
      <span role="columnheader" aria-colspan="3">8</span>
      <span role="columnheader" aria-colspan="3">9</span>
      <span role="columnheader" aria-colspan="4">10</span>
      <span role="columnheader" aria-colspan="3">1</span>
      <span role="columnheader" aria-colspan="3">2</span>
      <span role="columnheader" aria-colspan="3">3</span>
      <span role="columnheader" aria-colspan="3">4</span>
      <span role="columnheader" aria-colspan="3">5</span>
      <span role="columnheader" aria-colspan="3">6</span>
      <span role="columnheader" aria-colspan="3">7</span>
      <span role="columnheader" aria-colspan="3">8</span>
      <span role="columnheader" aria-colspan="3">9</span>
      <span role="columnheader" aria-colspan="4">10</span>
      <span role="columnheader" aria-colspan="3">1</span>
      <span role="columnheader" aria-colspan="3">2</span>
      <span role="columnheader" aria-colspan="3">3</span>
      <span role="columnheader" aria-colspan="3">4</span>
      <span role="columnheader" aria-colspan="3">5</span>
      <span role="columnheader" aria-colspan="3">6</span>
      <span role="columnheader" aria-colspan="3">7</span>
      <span role="columnheader" aria-colspan="3">8</span>
      <span role="columnheader" aria-colspan="3">9</span>
      <span role="columnheader" aria-colspan="4">10</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-rowindex="10">
      <span role="rowheader" aria-rowspan="3">The Mighty Quokkas</span>
      <span role="cell">Henderson</span>
      <span role="cell">Alice</span>
      <span role="cell">7</span>
      <span role="cell">/</span>
      <span role="cell">20</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">39</span>
      <span role="cell">9</span>
      <span role="cell">-</span>
      <span role="cell">48</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">76</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">96</span>
      <span role="cell">8</span>
      <span role="cell">/</span>
      <span role="cell">113</span>
      <span role="cell">7</span>
      <span role="cell">-</span>
      <span role="cell">120</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">146</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">166</span>
      <span role="cell">6</span>
      <span role="cell">/</span>
      <span role="cell">X</span>
      <span role="cell">186</span>
      <span role="cell">7</span>
      <span role="cell">2</span>
      <span role="cell">9</span>
      <span role="cell">6</span>
      <span role="cell">-</span>
      <span role="cell">15</span>
      <span role="cell" aria-colspan="2">X</span>
      <span role="cell">35</span>
      <span role="cell">7</span>
      <span role="cell">/</span>
      …
    </div>
    <div role="row" aria-rowindex="11">
      <span role="cell">McPherson</span>
      <span role="cell">Leslie</span>
      <span role="cell">9</span>
      <span role="cell">-</span>
      <span role="cell">9</span>
      <span role="cell">8</span>
      <span role="cell">1</span>
      <span role="cell">18</span>
      …
    </div>
  </div>
</div>
```

If we had used a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) and semantic table elements our markup would have been less verbose and accessible by default.

## Values

- `<integer>`
  - : An integer greater than or equal to the default value of 1 defining the number of columns spanned by the cell. The value must be less than what would cause a cell to overlap the next cell in the same row.

## Associated interfaces

- [Element.ariaColSpan](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColSpan)
  - : The [`ariaColSpan`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaColSpan) property, part of each element's interface, reflects the value of the `aria-colspan` attribute, which defines the number of columns spanned by a cell or gridcell within a table, grid, or treegrid.

## Associated roles

Used in roles:

- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)

Inherits into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-colspan)

## See also

- The [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) [`colspan`](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) attribute
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md) property
- [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md) property
- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) role
- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) role
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) role
