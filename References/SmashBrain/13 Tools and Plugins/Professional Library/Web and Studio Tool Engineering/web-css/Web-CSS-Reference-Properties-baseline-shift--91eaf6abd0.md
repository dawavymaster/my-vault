---
title: MDN — `baseline-shift` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd64b88006ee6d215dc3aca8e47a3356a9ecd5e683a24578d9e51ca12c2e8e08
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
---

# MDN — `baseline-shift` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`clip-rule` CSS property](Web-CSS-Reference-Properties-clip-rule--608734456b.md) · [`color-interpolation-filters` CSS property](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md) · [`fill-rule` CSS property](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/baseline-shift/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/baseline-shift/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.baseline-shift`

## Reference text

The **`baseline-shift`** [CSS](Web-CSS--2f6ea8623d.md) property repositions the dominant-baseline of a text element relative to the dominant-baseline of its parent text content element. The shifted element might be a sub- or superscript. If the property is present, the value overrides the element's [baseline-shift](../web-svg/Web-SVG-Reference-Attribute-baseline-shift--115620611c.md) attribute.

> [!NOTE]
> The `baseline-shift` property only applies to [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md) and [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG, HTML, or pseudo-elements.

## Syntax

```css
/* <length-percentage> values */
baseline-shift: -0.5px;
baseline-shift: 4%;

/* keyword values */
baseline-shift: sub;
baseline-shift: super;

/* Global values */
baseline-shift: inherit;
baseline-shift: initial;
baseline-shift: revert;
baseline-shift: revert-layer;
baseline-shift: unset;
```

### Values

- `sub`
  - : The dominant-baseline is shifted to the default position for subscripts.
- `super`
  - : The dominant-baseline is shifted to the default position for superscripts.
- `<length-percentage>`
  - : Raises (if positive) or lowers (if negative) the dominant-baseline of the text content element by the specified length or percentage, with the percentage being relative to the dominant-baseline of the parent text content element's [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md).

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift)

## Examples

### Using keyword values

This example demonstrates the basic usage of the `sub` and `super` keyword values of the `baseline-shift` property, as well as how the `baseline-shift` CSS property takes precedence over the `baseline-shift` SVG attribute.

#### HTML

We define an SVG with two SVG [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) elements, each containing a [tspan](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) element with the SVG [baseline-shift](../web-svg/Web-SVG-Reference-Attribute-baseline-shift--115620611c.md) attribute set on it.

```html hidden
<p>Original SVG</p>
```

```html
<svg viewBox="0 0 500 120" xmlns="http://www.w3.org/2000/svg">
  <text x="10" y="50">
    Ceci
    <tspan baseline-shift="super">n'est pas</tspan>
    une pipe super!
  </text>
  <text x="10" y="90">
    Ceci
    <tspan baseline-shift="sub">n'est pas</tspan>
    une pipe sub!
  </text>
</svg>
```

```html hidden
<p><code>baseline-shift: sub;</code></p>
<svg viewBox="0 0 500 120" xmlns="http://www.w3.org/2000/svg">
  <text x="10" y="50">
    Ceci
    <tspan baseline-shift="super">n'est pas</tspan>
    une pipe super!
  </text>
  <text x="10" y="90">
    Ceci
    <tspan baseline-shift="sub">n'est pas</tspan>
    une pipe sub!
  </text>
</svg>
<p><code>baseline-shift: super;</code></p>
<svg viewBox="0 0 500 120" xmlns="http://www.w3.org/2000/svg">
  <text x="10" y="50">
    Ceci
    <tspan baseline-shift="super">n'est pas</tspan>
    une pipe super!
  </text>
  <text x="10" y="90">
    Ceci
    <tspan baseline-shift="sub">n'est pas</tspan>
    une pipe sub!
  </text>
</svg>
```

The SVG is repeated three times; we've only shown one copy for the sake of brevity.

#### CSS

We make the text in all three SVG images large and cursive, adding some color to differentiate the content within the `<tspan>` elements.

We set the `baseline-shift` property value to `sub` on the second SVG's `<tspan>` element and `super` on the third SVG's `<tspan>` element. The first SVG has no additional CSS applied to it.

```css
text {
  font-family: cursive;
  font-size: 2rem;
}
[baseline-shift="sub"] {
  fill: deeppink;
}
[baseline-shift="super"] {
  fill: rebeccapurple;
}

svg:nth-of-type(2) tspan {
  baseline-shift: sub;
}
svg:nth-of-type(3) tspan {
  baseline-shift: super;
}
```

```css hidden
svg {
  border: 1px solid;
  width: 15em;
  margin-bottom: 10px;
}
@supports not (baseline-shift: sub) {
  body::before {
    content: "Your browser doesn't support the `baseline-shift` property.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift)

The SVG `baseline-shift` attribute values are used in the first SVG. In the second and third SVGs, the CSS `baseline-shift` values override the attribute values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/baseline-shift)

## See also

- SVG [baseline-shift](../web-svg/Web-SVG-Reference-Attribute-baseline-shift--115620611c.md) attribute
- Presentation properties: `baseline-shift`, [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md), [color-interpolation-filters](Web-CSS-Reference-Properties-color-interpolation-filters--a9263a7cc3.md), [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md), [fill-rule](Web-CSS-Reference-Properties-fill-rule--dbadb93b64.md), [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md), [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md), [marker-mid](Web-CSS-Reference-Properties-marker-mid--dd056a90cd.md), [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md), [shape-rendering](Web-CSS-Reference-Properties-shape-rendering--6ea9e1622d.md), [stop-color](Web-CSS-Reference-Properties-stop-color--d16b258e21.md), [stop-opacity](Web-CSS-Reference-Properties-stop-opacity--16f5da1a6e.md), [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md), [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md), [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md), [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md), [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md), [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md), [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md), [text-anchor](Web-CSS-Reference-Properties-text-anchor--415157a77f.md), and [vector-effect](Web-CSS-Reference-Properties-vector-effect--ce5f81674b.md)
