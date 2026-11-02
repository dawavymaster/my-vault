---
title: MDN — `row-rule-visibility-items` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 51a07fd97dc134c8aff7e30951a394549feb9451ac5812e47661b1c493c3a7ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
upstream_status:
- experimental
---

# MDN — `row-rule-visibility-items` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [`column-rule-visibility-items` CSS property](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md) · [`gap` CSS property](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-rule-visibility-items/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-rule-visibility-items/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.row-rule-visibility-items`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

The **`row-rule-visibility-items`** [CSS](Web-CSS--2f6ea8623d.md) property defines whether a row-rule segment is painted in gaps adjacent to empty areas.

[MDN InteractiveExample — CSS Demo: row-rule-visibility-items](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

```css interactive-example-choice
row-rule-visibility-items: all;
```

```css interactive-example-choice
row-rule-visibility-items: around;
```

```css interactive-example-choice
row-rule-visibility-items: between;
```

```css interactive-example-choice
row-rule-visibility-items: normal;
```

```html interactive-example
<section id="default-example">
  <section id="example-element">
    <p>One fish</p>
    <p>Two fish</p>
    <p>Red fish</p>
    <p>Blue fish</p>
    <cite>-- Dr. Seuss</cite>
  </section>
</section>
```

```css interactive-example
#example-element {
  display: grid;
  row-rule: solid 5px red;
  gap: 10px;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(3, 1fr);
}
cite {
  grid-column: 3;
  grid-row: 3;
}
```

## Syntax

```css
/* Keyword values */
row-rule-visibility-items: all;
row-rule-visibility-items: around;
row-rule-visibility-items: between;
row-rule-visibility-items: normal;

/* Global values */
row-rule-visibility-items: inherit;
row-rule-visibility-items: initial;
row-rule-visibility-items: revert;
row-rule-visibility-items: revert-layer;
row-rule-visibility-items: unset;
```

### Values

This property is specified as one of the following keyword values:

- `all`
  - : The row rule should be painted in all gap segments, regardless of whether adjacent areas contain an item.

- `around`
  - : The row rule should be painted in a gap segment if at least one of the two adjacent areas is occupied by an item.

- `between`
  - : The row rule should be painted in a gap segment if both adjacent areas are occupied by items.

- `normal`
  - : Behaves the same as `all`. This is the default.

## Description

The `row-rule-visibility-items` property defines whether, in [multi-column](Web-CSS-Guides-Multicol_layout--8f627d03da.md) and [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) containers with more than one row, row rule segments are painted in the gaps between two adjacent areas if one or both of the areas are empty.

The `row-rule-visibility-items` and [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md) properties can both be set to the same values using the [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

## Examples

### Basic example

In this example, we define a row rules to be drawn between two grid areas if at least one adjacent grid area contains grid items.

#### HTML

We include a list of dynamic sports duos:

```html
<ol>
  <li>Simone Biles + Jonathan Owens</li>
  <li>Serena Williams + Venus Williams</li>
  <li>Aaron Judge + Giancarlo Stanton</li>
  <li>LeBron James + Dwyane Wade</li>
  <li>Xavi Hernandez + Andres Iniesta</li>
  <li>Kerri Walsh + Misty May Treanor</li>
</ol>
```

#### CSS

We define the ordered list ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)) to be a grid container, creating 4 rows and 4 columns by setting both the [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) and [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) properties to `repeat(4, 1fr)`, and move the last item to the bottom-right grid area using [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md) and [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md). We include a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) of `20px` to provide enough room between the rows to fit our `5px` dashed rule.

Finally, we set `row-rule-visibility-items` to `around`, so that a row rule segment is only painted in a row gap if one or both adjacent grid areas contain a grid item.

```css
ol {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-template-rows: repeat(4, 1fr);
  gap: 10px;

  row-rule: dashed 5px blue;
  row-rule-visibility-items: around;
}
li:last-child {
  grid-column: 4;
  grid-row: 4;
}
```

```css hidden
li {
  margin-left: 1em;
}
@layer no-support {
  @supports not (row-rule-visibility-items: around) {
    body::before {
      content: "Your browser doesn't support the row-rule-visibility-items property";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-visibility-items)

## See also

- [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md) shorthand
- [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md) shorthand
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
