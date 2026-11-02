---
title: MDN — `baseline-source` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa5973d7ad76cdf59a736b7640ccc50119511ba789cd44f09afbb071429e648e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — `baseline-source` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [`vertical-align` CSS property](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) · [`<baseline-position>` CSS type](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/baseline-source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/baseline-source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.baseline-source`

## Reference text

The **`baseline-source`** [CSS](Web-CSS--2f6ea8623d.md) property defines which [baseline](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md) to use when inline-level boxes have multiple possible baselines, such as multi-line [inline blocks](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md) or inline [flex containers](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md).
The values allow for choosing between aligning to the box's first baseline, last baseline, or letting the browser decide automatically based on the box type.

## Syntax

```css
/* Keyword values */
baseline-source: auto;
baseline-source: first;
baseline-source: last;

/* Global values */
baseline-source: inherit;
baseline-source: initial;
baseline-source: revert;
baseline-source: revert-layer;
baseline-source: unset;
```

### Values

- `auto`
  - : Specifies [`last baseline`](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md) alignment for inline-block, [`first baseline`](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md) alignment for everything else.
- `first`
  - : Specifies `first baseline` alignment.
- `last`
  - : Specifies `last baseline` alignment.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source)

## Examples

### Baseline selection in inline flex containers

This example demonstrates using the `baseline-source` property to control the baseline alignment of inline flex containers.

#### HTML

Our HTML includes several [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements, which are generic inline containers for phrasing content.
Three of the `<span>` elements contain nested `<span>` children.

```html
<span>Baseline ___</span>

<span class="box first">
  <span>First</span>
  <span>A</span>
  <span>B</span>
  <span>C</span>
</span>

<span class="box auto">
  <span>Auto</span>
  <span>A</span>
  <span>B</span>
  <span>C</span>
</span>

<span class="box last">
  <span>A</span>
  <span>B</span>
  <span>C</span>
  <span>Last</span>
</span>
```

#### CSS

```css hidden
body {
  font-family: sans-serif;
}

.box {
  border: 2px solid #888888;
  width: 50px;
}

span {
  padding: 0.4rem;
}
```

We define all the boxes to be inline flex containers.
We set the `.first` box to use the first baseline, the `.auto` box uses the default baseline (which is `first` for inline flex containers), and the `.last` box uses the last baseline.

```css
.box {
  display: inline-flex;
  flex-direction: column;
}

.first {
  baseline-source: first;
}

.auto {
  baseline-source: auto;
}

.last {
  baseline-source: last;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-source)

## See also

- [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property
- [CSS box alignment overview](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
