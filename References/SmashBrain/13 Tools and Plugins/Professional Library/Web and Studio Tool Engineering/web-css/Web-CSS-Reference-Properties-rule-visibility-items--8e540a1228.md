---
title: MDN — `rule-visibility-items` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f69cc746c8e0579888fc0ca030f9a6f5337ac9834f1b1015445fc15a08cb474c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
upstream_status:
- experimental
---

# MDN — `rule-visibility-items` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [`column-rule-visibility-items` CSS property](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rule-visibility-items/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rule-visibility-items/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.rule-visibility-items`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

The **`rule-visibility-items`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property defines whether rule segments are painted in both row and column gaps adjacent to empty areas.

## Constituent properties

This property is a shorthand for the following CSS properties:

- [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md)
- [row-rule-visibility-items](Web-CSS-Reference-Properties-row-rule-visibility-items--a33c547a33.md)

[MDN InteractiveExample — CSS Demo: rule-visibility-items](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

```css interactive-example-choice
rule-visibility-items: all;
```

```css interactive-example-choice
rule-visibility-items: around;
```

```css interactive-example-choice
rule-visibility-items: between;
```

```css interactive-example-choice
rule-visibility-items: normal;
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
  rule: solid 5px red;
  gap: 10px;
  grid-template-rows: repeat(3, 1fr);
  grid-template-columns: repeat(3, 1fr);
}
cite {
  grid-row: 3;
  grid-column: 3;
}
```

## Syntax

```css
/* Keyword values */
rule-visibility-items: all;
rule-visibility-items: around;
rule-visibility-items: between;
rule-visibility-items: normal;

/* Global values */
rule-visibility-items: inherit;
rule-visibility-items: initial;
rule-visibility-items: revert;
rule-visibility-items: revert-layer;
rule-visibility-items: unset;
```

### Values

This property is specified as one of the following keyword values:

- `all`
  - : Rules should be painted in all gap segments, regardless of whether adjacent areas contain an item.

- `around`
  - : A rule should be painted in a gap segment if at least one of the two adjacent areas is occupied by an item.

- `between`
  - : A rule should be painted in a gap segment only if both adjacent areas are occupied by items.

- `normal`
  - : With grid containers, behaves the same as `all`. In multicol layout, behaves the same as `between`. This is the default.

## Description

The `rule-visibility-items` property defines whether rule segments are painted in gaps adjacent to empty areas in the gaps between rows and columns in [multi-row](Web-CSS-Guides-Multicol_layout--8f627d03da.md) and [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) containers with more than one row or column.

The value is a single keyword that sets the same value for both the [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md) and [row-rule-visibility-items](Web-CSS-Reference-Properties-row-rule-visibility-items--a33c547a33.md) properties.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

## Examples

### Basic example

In this example, we define a rule to be drawn between two grid areas if at least one adjacent grid area contains a grid item.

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

We define the ordered list ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)) to be a grid container, creating 4 columns and 4 rows by setting both the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) properties to `repeat(4, 1fr)`, and move the last item to the bottom-right grid area using the [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md) and [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md) properties. We include a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) of `20px` to provide enough room between the columns to fit our `5px` rules. We set the column rules to `dashed` and the row rules to `solid`.

Finally, we set `rule-visibility-items` to `between`, so that row- and column-rules are painted only if both grid areas adjacent to them contain a grid item.

```css
ol {
  display: grid;
  grid-template-rows: repeat(4, 1fr);
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;

  column-rule: dashed 5px blue;
  row-rule: solid 5px red;

  rule-visibility-items: around;
}
li:last-child {
  grid-row: 4;
  grid-column: 4;
}
```

```css hidden
li {
  margin-left: 1em;
}
@layer no-support {
  @supports not (rule-visibility-items: around) {
    body::before {
      content: "Your browser doesn't support the rule-visibility-items shorthand";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-visibility-items)

## See also

- [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md) shorthand
- [row-rule-visibility-items](Web-CSS-Reference-Properties-row-rule-visibility-items--a33c547a33.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
