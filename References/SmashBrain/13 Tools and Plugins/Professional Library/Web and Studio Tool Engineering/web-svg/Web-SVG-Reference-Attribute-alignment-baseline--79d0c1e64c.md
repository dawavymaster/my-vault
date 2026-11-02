---
title: MDN — alignment-baseline
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/alignment-baseline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f70fc72506b9fd3fe8283461bee45e9bd9e1bdf4a7de40ce8d091c3be1b2f2c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 607
---

# MDN — alignment-baseline

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Baseline (typography)](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) · [CSS box alignment overview](../web-css/Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) · [`alignment-baseline` CSS property](../web-css/Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md) · [`vertical-align` CSS property](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) · [dominant-baseline](Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/alignment-baseline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/alignment-baseline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/alignment-baseline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.alignment-baseline`

## Reference text

The **`alignment-baseline`** attribute specifies how an object is aligned with respect to its parent. This property specifies which baseline of this element is to be aligned with the corresponding baseline of the parent. For example, this allows [alphabetic baselines](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) in Roman text to stay aligned across font size changes. It defaults to the baseline with the same name as the computed value of the `alignment-baseline` property.

> [!NOTE]
> As a presentation attribute, `alignment-baseline` also has a CSS property counterpart: [alignment-baseline](../web-css/Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>auto</code> | <code>baseline</code> | <code>before-edge</code> |
        <code>text-before-edge</code> | <code>middle</code> |
        <code>central</code> | <code>after-edge</code> |
        <code>text-after-edge</code> | <code>ideographic</code> |
        <code>alphabetic</code> | <code>hanging</code> |
        <code>mathematical</code> | <code>top</code> | <code>center</code> |
        <code>bottom</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>auto</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `auto` *[deprecated]*
  - : The value is the dominant-baseline of the script to which the character belongs - i.e., use the dominant-baseline of the parent.
- `baseline`
  - : Uses the [dominant-baseline](Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md) choice of the parent. Matches the box's corresponding [baseline](../glossary/Glossary-Baseline-Typography--f6d79697b0.md) to that of its parent.
- `before-edge` *[deprecated]*
  - : The alignment-point of the object being aligned is aligned with the "before-edge" baseline of the parent text content element.
- `text-bottom`
  - : Matches the bottom of the box to the top of the parent's content area.
- `text-before-edge`
  - : The alignment-point of the object being aligned is aligned with the "text-before-edge" baseline of the parent text content element.

    > [!NOTE]
    > This keyword may be mapped to `text-top`.

- `middle`
  - : Aligns the vertical midpoint of the box with the baseline of the parent box plus half the x-height of the parent.
- `central`
  - : Matches the box's central baseline to the central baseline of its parent.
- `after-edge` *[deprecated]*
  - : The alignment-point of the object being aligned is aligned with the "after-edge" baseline of the parent text content element.
- `text-top`
  - : Matches the top of the box to the top of the parent's content area.
- `text-after-edge`
  - : The alignment-point of the object being aligned is aligned with the "text-after-edge" baseline of the parent text content element.

    > [!NOTE]
    > This keyword may be mapped to `text-bottom`.

- `ideographic`
  - : Matches the box's ideographic character face under-side baseline to that of its parent.
- `alphabetic`
  - : Matches the box's alphabetic baseline to that of its parent.
- `hanging`
  - : The alignment-point of the object being aligned is aligned with the "hanging" baseline of the parent text content element.
- `mathematical`
  - : Matches the box's mathematical baseline to that of its parent.
- `top`
  - : Aligns the top of the aligned subtree with the top of the line box.
- `center`
  - : Aligns the center of the aligned subtree with the center of the line box.
- `bottom`
  - : Aligns the bottom of the aligned subtree with the bottom of the line box.

SVG 2 introduces some changes to the definition of this property. In particular: the values `auto`, `before-edge`, and `after-edge` have been removed. For backwards compatibility, `text-before-edge` may be mapped to `text-top` and `text-after-edge` to `text-bottom`. Neither `text-before-edge` nor `text-after-edge` should be used with the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property.

## Example

```html
<svg
  width="300"
  height="120"
  viewBox="0 0 300 120"
  xmlns="http://www.w3.org/2000/svg">
  <!-- Materialization of anchors -->
  <path
    d="M60,10 L60,110
              M30,10 L300,10
              M30,65 L300,65
              M30,110 L300,110
              "
    stroke="grey" />

  <!-- Anchors in action -->
  <text alignment-baseline="hanging" x="60" y="10">A hanging</text>

  <text alignment-baseline="middle" x="60" y="65">A middle</text>

  <text alignment-baseline="baseline" x="60" y="110">A baseline</text>

  <!-- Materialization of anchors -->
  <circle cx="60" cy="10" r="3" fill="red" />
  <circle cx="60" cy="65" r="3" fill="red" />
  <circle cx="60" cy="110" r="3" fill="red" />

  <style>
    <![CDATA[
      text {
        font: bold 36px Verdana, Helvetica, Arial, sans-serif;
      }
    ]]>
  </style>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/alignment-baseline)

For object alignment in other elements (such as [text](Web-SVG-Reference-Element-text--d3ea856586.md)), see [dominant-baseline](Web-SVG-Reference-Attribute-dominant-baseline--6886518c9c.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/alignment-baseline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/alignment-baseline)

## See also

- CSS [alignment-baseline](../web-css/Web-CSS-Reference-Properties-alignment-baseline--bc75ffa99d.md) property
- [CSS baseline alignment](../web-css/Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md)
