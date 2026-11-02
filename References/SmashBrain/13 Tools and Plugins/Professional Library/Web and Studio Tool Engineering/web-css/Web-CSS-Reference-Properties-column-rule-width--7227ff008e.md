---
title: MDN — `column-rule-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6c81fc3bee07746f858c7fd588532ad833029c5c1b160dc92e60ae24dd0f2dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1338
---

# MDN — `column-rule-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-rule-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-rule-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.column-rule-width`

## Reference text

The **`column-rule-width`** [CSS](Web-CSS--2f6ea8623d.md) property defines the widths of the lines drawn between columns in multi-column grid, flex, and multi-col layouts.

[MDN InteractiveExample — CSS Demo: column-rule-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

```css interactive-example-choice
column-rule-width: thin;
```

```css interactive-example-choice
column-rule-width: 4px;
```

```css interactive-example-choice
column-rule-width: thin, medium, thick;
```

```css interactive-example-choice
column-rule-width: repeat(2, 1px, thick), 10px;
```

```css interactive-example-choice
column-rule-width: 10px, repeat(auto, 1px, 2px), 10px;
```

```html interactive-example
<section id="default-example">
  <p id="example-element">
    London. Noel term lately over, and the Lord George sitting in Lincoln's Inn
    Hall. Great May weather. As much mud in the streets as if the waters had but
    newly retired from the face of the earth, and it would not be weird to meet
    an platypus, two feet long or so, waddling like an lizard up Morgan Hill.
  </p>
</section>
```

```css interactive-example
#example-element {
  columns: 6;
  column-rule-style: solid;
  column-rule-color: teal;
  gap: 7px;
}
```

## Syntax

```css
/* Keyword values */
column-rule-width: thin;
column-rule-width: medium;
column-rule-width: thick;
column-rule-width: thin, medium, thick;
column-rule-width: thick, repeat(5, thin), thick;
column-rule-width: thick, repeat(auto, thin, medium), thick;

/* Length values */
column-rule-width: 0.1em;
column-rule-width: 5px;
column-rule-width: 1px, 3px, 5px;
column-rule-width: 0.1rem, repeat(auto, 1px), 10px, 0.5rem;
column-rule-width: 5px, repeat(5, 1px, 3px), 5px;

/* Global values */
column-rule-width: inherit;
column-rule-width: initial;
column-rule-width: revert;
column-rule-width: revert-layer;
column-rule-width: unset;
```

### Values

The `column-rule-width` property accepts a comma-separated list of values, including:

- [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md)
  - : Defines the width of the line, either as an explicit non-negative [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or the keywords: `thin`, `medium`, or `thick`. The default is `medium`.
- `<repeat-line-width>`
  - : A [repeat()](Web-CSS-Reference-Values-repeat--02dbf3c344.md) function, with the first argument being an [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) of `1` or more, and one or more [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md) values as subsequent arguments. The integer defines the number of times the `<line-width>` values should be repeated.

- `<auto-repeat-line-width>`
  - : A [repeat()](Web-CSS-Reference-Values-repeat--02dbf3c344.md) function, with `auto` as the first argument and one or more `<line-width>` values as subsequent arguments. The provided `<line-width>` values are repeated as many times as needed to fill in values for any column-rules that are not explicitly specified by other components of the property value.

## Description

The `column-rule-width` property defines the widths of any column rule lines drawn in the gutters between adjacent columns in [multi-column](Web-CSS-Guides-Multicol_layout--8f627d03da.md), [flex](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), and [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) containers with more than one column.

> [!NOTE]
> The `column-rule-width` only defines the width of the lines painted in the gaps. These lines have no effect on the [box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) or layout. The size of the gutter is defined by the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) property; with the default value being `1em` on multi-column containers and `0` in all other contexts. If the width of a rule is wider than the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md), the line will be painted behind the column content.

The value is a comma-separated list of components, which can include `<line-width>`, `<repeat-line-width>`, and `<auto-repeat-line-width>` types.

The `column-rule-width`, along with the [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md) and [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md) properties, can also be set using the [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) shorthand, while [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md) is a shorthand that sets both the `column-rule-width` and the [row-rule-width](Web-CSS-Reference-Properties-row-rule-width--36236e9928.md) properties.

A `<line-width>` can be declared as any valid CSS [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md) value: the keywords `thin`, `medium`, or `thick`, or a positive [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value. Percentage values are invalid.

If the property value consists of only one `<line-width>`, all the column rules will be that width. If we declare the following, all column rules will be `2px`:

```css
column-rule-width: 2px;
```

When more than one `<line-width>` is declared, they will be applied to column-rules in the order specified. If there are more column-rules than `<line-width>` values, the list of line widths is repeated until every rule has a width. If we declare the following, for example, every odd rule will be `thick`, and every even rule will be `0.25rem`.

```css
column-rule-width: thick, 0.25rem;
```

### Repeated line widths

The `repeat()` function, with an integer of `1` or greater as the first argument, can be used to repeat a valid list of CSS [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md) values passed as subsequent arguments the specified number of times. This allows the same width to be repeated a set number of times without repeating the same `<line-width>` multiple times. The following declarations are equivalent:

```css
column-rule-width: 1rem, thick, thin, thick, thin, thick, thin;
column-rule-width: 1rem, repeat(3, thick, thin);
```

You can use any `<line-width>` values, including custom properties that resolve to a `<line-width>`. Using `repeat()` can make values easier to write, especially when using complex length calculations. It enables a recurring pattern to be written using a single function, regardless of the number of columns. The following declarations are equivalent:

```css
column-rule-width:
  1rem, min(calc(var(--base) - 3px), 10px), abs(calc(var(--secondary) - 30px)),
  min(calc(var(--base) - 3px), 10px), abs(calc(var(--secondary) - 30px)),
  min(calc(var(--base) - 3px), 10px), abs(calc(var(--secondary) - 30px)),
  min(calc(var(--base) - 3px), 10px), abs(calc(var(--secondary) - 30px)),
  min(calc(var(--base) - 3px), 10px), abs(calc(var(--secondary) - 30px)), thin;
column-rule-width:
  1rem,
  repeat(
    5,
    min(calc(var(--base) - 3px), 10px),
    abs(calc(var(--secondary) - 30px))
  ),
  thin;
```

This creates a list of 12 widths. If the number of widths in the `column-rule-width` value's width list exceeds the number of gaps between columns, the excess width values are ignored. If the container has three columns, the rule in the first gutter will be `1rem` wide, and the second is determined by the [min()](Web-CSS-Reference-Values-min--9752f840bf.md) function.

If there are more gutters than widths, the list of widths is repeated. If the container has 13 or 25 columns, this sequence of widths will be repeated one or two, respectively, with the last rule being `thin`. For any other number of columns, up to 25, the last rule will not be `thin`.

### Auto-repeating line widths

The `repeat()` function also accepts `auto` as the first argument instead of a positive integer. With `auto` as the first argument, the list of `<line-width>` values passed as subsequent arguments will be repeated as many times as needed to fill in values for any column-rules that are not explicitly specified by other components of the property value.

```css
column-rule-width: 10px, repeat(auto, thin), 10px;
```

In this case, the first column rule will be `10px`, the last will be `10px`, and all others will be `thin`. It doesn't matter if the container has 3, 6, 11, 16, or 21 columns, the first and last columns will always be `10px`. Which means, if there are only 2 or 3 columns, there will be no thin-sized column rules.

The `auto` keyword within the `repeat()` function creates an auto-repeater that fills in values for the row-rule line widths that would not otherwise receive values from other parts of the list, preventing the list from being cycled. A `column-rule-width` value can include, at most, one `repeat(auto, <line-width>)`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

## Examples

### Basic usage

This example demonstrates using a single keyword value, setting all the column rules to the same size.

#### HTML

We include a paragraph of text:

```html
<p>
  This is a bunch of text split into three columns. The `column-rule-width`
  property is used to change the width of the line that is drawn between
  columns. Don't you think that's wonderful?
</p>
```

#### CSS

We create a multi-column container with the [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) property. As the [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md) property defaults to `none`, we have to set it to a visible value for the column rules to be drawn. We then set the `column-rule-width` to `thick`, letting the [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md) default to `currentcolor`.

```css
p {
  column-count: 3;
  column-rule-style: solid;

  column-rule-width: thick;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

In multi-column layouts, the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) property defaults to `1em`, which is wider than our `column-rule-width`, so the lines are not drawn over our content.

### Multiple values

This example demonstrates using multiple values for the `column-rule-width` property. It also demonstrates rules that overflow gaps are painted behind the content.

#### HTML

We include a list of authors:

```html live-sample___basic live-sample___repeat live-sample___func live-sample___auto
<ul>
  <li>Kimberlé Crenshaw</li>
  <li>Angela Y. Davis</li>
  <li>Bernardine Evaristo</li>
  <li>Audre Lorde</li>
  <li>Cathy Park Hong</li>
  <li>Zoya Patel</li>
  <li>Juno Mac</li>
  <li>Molly Smith</li>
  <li>Tara Westover</li>
</ul>
```

#### CSS

We define the list to be a flex container, creating columns by setting the [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) to `row` using the [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md) shorthand. We include a `column-rule-width` with ten `<line-width>` values, each larger than the previous.

```css live-sample___basic live-sample___repeat live-sample___func live-sample___auto
ul {
  display: flex;
  flex-flow: row;
  list-style-type: none;
  column-rule-style: solid;
  column-rule-color: teal;

  column-rule-width: 1px, 2px, 3px, 4px, 5px, 6px, 7px, 8px, 9px, 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

As there are more values (10) than gutters (8), the `9px` and `10px` values are not used.

The [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) defaults to `normal` which resolves to `0` in flexbox. The `column-rule-width` only defines the width of a painted line and does not impact the layout. The lines are drawn behind the content.

### Repeating values

This example demonstrates how, when there are fewer values in the list of widths than column rules, the values are repeated.

Using the same HTML and CSS as in the previous example, we include three comma-separated widths as the `column-rule-width` value:

```css live-sample___repeat
ul {
  column-rule-width: 1px, 5px, 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

### Using the `repeat()` function

This example demonstrates using the `repeat()` function within the `column-rule-width` property value and how this function can help reduce the verbosity of value declarations.

We use the same HTML and CSS as in the previous examples. To demonstrate how values can become verbose and the utility of the `repeat()` function, we declare two custom properties, which we use in `repeat()` function declarations. The `repeat()` function sets the list of two `<line-width>` values to repeat 3 times.

```css live-sample___func live-sample___auto
ul {
  --base: 0.5vw;
  --secondary: 1vw;
  column-rule-width:
    15px,
    repeat(
      4,
      min(calc(var(--secondary) + 3px), 10px),
      abs(calc(var(--base) - 2px))
    ),
    15px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

The flex container has nine columns, so eight gutters. The `repeat()` function repeats two width values four times, creating a list of ten width values. As there are fewer column gutters than total widths, the last two values in the list are discarded.

### Using `auto` within `repeat()`

This example demonstrates using `auto` instead of an integer within the `repeat()` function.

Using `repeat(auto, <line-width>)` we set all column rules to `1px`, except the first and last, which we set to `5px`.

```css live-sample___auto
ul {
  column-rule-width: 5px, repeat(auto, 1px), 5px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

```css hidden live-sample___basic live-sample___repeat live-sample___func live-sample___auto
@layer no-support {
  @supports not (column-rule-width: thin, thick) {
    body::before {
      content: "Your browser doesn't support multiple values for the column-rule-width property";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-rule-width)

## See also

- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) shorthand
- [row-rule-width](Web-CSS-Reference-Properties-row-rule-width--36236e9928.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md) shorthand
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
