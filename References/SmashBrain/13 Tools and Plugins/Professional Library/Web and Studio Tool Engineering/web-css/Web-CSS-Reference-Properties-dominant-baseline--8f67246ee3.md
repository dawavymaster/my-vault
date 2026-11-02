---
title: MDN — `dominant-baseline` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 641df3a7c8b733119831c9058948137665f9f8fc6341af2487de2dedc4fabb15
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 758
---

# MDN — `dominant-baseline` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`alignment-baseline` CSS property](Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`text-anchor` CSS property](Web-CSS-Reference-Properties-text-anchor--415157a77f.md) · [`vertical-align` CSS property](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/dominant-baseline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/dominant-baseline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.dominant-baseline`

## Reference text

The **`dominant-baseline`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the specific [baseline](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) used to align the box's text and inline-level contents. It also indicates the default alignment baseline of any boxes participating in baseline alignment in the box's alignment context. If present, it overrides the shape's [dominant-baseline](../web-svg/Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) attribute.

Baselines are selected from the font baseline table. If there is no baseline table in the nominal font, or if the baseline table lacks an entry for the desired baseline, then the browser may use heuristics to determine the position of the desired baseline.

The `dominant-baseline` property is used to determine or re-determine a _scaled-baseline-table_. A scaled-baseline-table is a compound value with three components:

1. a baseline-identifier for the dominant-baseline,
2. a baseline-table, and
3. a baseline-table font-size.

Some values of `dominant-baseline` re-determine all three values. Others only re-establish the baseline-table font-size. When the initial value, `auto`, would give an undesired result, this property can be used to explicitly set the desired scaled-baseline-table.

> [!NOTE]
> The `dominant-baseline` property only has an effect on the [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md), [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md), and [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) SVG elements.

## Syntax

```css
/* Initial value */
dominant-baseline: auto;

/* Keyword values */
dominant-baseline: alphabetic;
dominant-baseline: central;
dominant-baseline: hanging;
dominant-baseline: ideographic;
dominant-baseline: mathematical;
dominant-baseline: middle;
dominant-baseline: text-bottom;
dominant-baseline: text-top;

/* Global values */
dominant-baseline: inherit;
dominant-baseline: initial;
dominant-baseline: revert;
dominant-baseline: revert-layer;
dominant-baseline: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : If this property is applied to a [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element, then the computed value depends on the value of the [writing-mode](../web-svg/Web-SVG-Reference-Attribute-writing-mode--70e6ca8e7b.md) attribute.

    If the [writing-mode](../web-svg/Web-SVG-Reference-Attribute-writing-mode--70e6ca8e7b.md) is horizontal, then the value of the dominant-baseline component is `alphabetic`. Otherwise, if the [writing-mode](../web-svg/Web-SVG-Reference-Attribute-writing-mode--70e6ca8e7b.md) is vertical, then the value of the dominant-baseline component is `central`.

    If this property is applied to a [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md), or [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md) element, then the dominant-baseline and the baseline-table components remain the same as those of the parent text content element.

    If the computed [baseline-shift](../web-svg/Web-SVG-Reference-Attribute-baseline-shift--115620611c.md) value actually shifts the baseline, then the baseline-table font-size component is set to the value of the [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) attribute on the element on which the `dominant-baseline` attribute occurs, otherwise the baseline-table font-size remains the same as that of the element.

    If there is no parent text content element, the scaled-baseline-table value is constructed as for [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) elements.

- `alphabetic`
  - : The baseline-identifier for the dominant-baseline is set to be `alphabetic`, the derived baseline-table is constructed using the `alphabetic` baseline-table in the font, and the baseline-table font-size is changed to the value of the element's [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute or the CSS [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), if set.
- `central`
  - : The baseline-identifier for the dominant-baseline is set to be `central`. The derived baseline-table is constructed from the defined baselines in the font's baseline-table. That font baseline-table is chosen using the following priority order of baseline-table names: `ideographic`, `alphabetic`, `hanging`, `mathematical`. The baseline-table font-size is changed to the value of the element's [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute or the CSS [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), if set.
- `hanging`
  - : The baseline-identifier for the dominant-baseline is set to be `hanging`, the derived baseline-table is constructed using the `hanging` baseline-table in the font, and the baseline-table font-size is changed to the value of the [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute of [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) CSS property on this element.
- `ideographic`
  - : The baseline-identifier for the dominant-baseline is set to be `ideographic`, the derived baseline-table is constructed using the `ideographic` baseline-table in the font, and the baseline-table font-size is changed to the value of the value of the element's [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute or the CSS [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), if set.
- `mathematical`
  - : The baseline-identifier for the dominant-baseline is set to be `mathematical`, the derived baseline-table is constructed using the `mathematical` baseline-table in the font, and the baseline-table font-size is changed to the value of the value of the element's [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute or the CSS [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), if set.
- `middle`
  - : The baseline-identifier for the dominant-baseline is set to be `middle`. The derived baseline-table is constructed from the defined baselines in a baseline-table in the font. That font baseline-table is chosen using the following priority order of baseline-table names: `ideographic`, `alphabetic`, `hanging`, `mathematical`. The baseline-table font-size is changed to the value of the element's [font-size](../web-svg/Web-SVG-Reference-Attribute-font-size--cf2d750e94.md) SVG attribute or the CSS [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), if set.
- `text-bottom`
  - : The _line-under_ edge is used as the baseline, which is usually the bottom edge of the font's em box.
- `text-top`
  - : The _line-over_ edge is used as the baseline, which is usually the top edge of the font's em box.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)

## Example

```html
<svg viewBox="0 0 450 160" width="700" height="200">
  <text x="50" y="20">alphabetic</text>
  <text x="50" y="60">central</text>
  <text x="50" y="100">hanging</text>
  <text x="50" y="140">ideographic</text>
  <text x="250" y="20">mathematical</text>
  <text x="250" y="60">middle</text>
  <text x="250" y="100">text-bottom</text>
  <text x="250" y="140">text-top</text>
  <path
    d="M   0,20 l 400,0
       m -400,40 l 400,0
       m -400,40 l 400,0
       m -400,40 l 400,0"
    stroke="grey" />
  <text x="0" y="20" fill="red">auto</text>
  <text x="0" y="60" fill="red">auto</text>
  <text x="0" y="100" fill="red">auto</text>
  <text x="0" y="140" fill="red">auto</text>
</svg>
```

```css
text {
  font-size: 20px;
}
text:nth-of-type(1) {
  dominant-baseline: alphabetic;
}
text:nth-of-type(2) {
  dominant-baseline: central;
}
text:nth-of-type(3) {
  dominant-baseline: hanging;
}
text:nth-of-type(4) {
  dominant-baseline: ideographic;
}
text:nth-of-type(5) {
  dominant-baseline: mathematical;
}
text:nth-of-type(6) {
  dominant-baseline: middle;
}
text:nth-of-type(7) {
  dominant-baseline: text-bottom;
}
text:nth-of-type(8) {
  dominant-baseline: text-top;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/dominant-baseline)

## See also

- [alignment-baseline](Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md)
- [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md)
- [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md)
- SVG [dominant-baseline](../web-svg/Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) attribute
