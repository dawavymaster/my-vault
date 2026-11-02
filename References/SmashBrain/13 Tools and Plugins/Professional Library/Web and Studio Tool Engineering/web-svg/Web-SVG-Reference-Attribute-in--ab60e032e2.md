---
title: MDN — in
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3aef54d3606b315ec786ec40b30c83f21ab58530956e595914c3d3590c26da5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 551
---

# MDN — in

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<custom-ident>` CSS type](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md) · [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) · [<feColorMatrix>](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) · [<feComponentTransfer>](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/in/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/in/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://drafts.csswg.org/filter-effects-1/#element-attrdef-filter-primitive-in`

## Reference text

The **`in`** attribute identifies input for the given filter primitive.

The value can be either one of the six keywords defined below, or a string which matches a previous [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute value within the same [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element. If no value is provided and this is the first filter primitive, then this filter primitive will use `SourceGraphic` as its input. If no value is provided and this is a subsequent filter primitive, then this filter primitive will use the result from the previous filter primitive as its input.

If the value for [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md) appears multiple times within a given [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, then a reference to that result will use the closest preceding filter primitive with the given value for attribute [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md).

You can use this attribute with the following SVG elements:

- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feComposite](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
- [feDropShadow](Web-SVG-Reference-Element-feDropShadow--2723564776.md)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
- [feMergeNode](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMergeNode)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>SourceGraphic</code> | <code>SourceAlpha</code> |
        <code>BackgroundImage</code> | <code>BackgroundAlpha</code> |
        <code>FillPaint</code> | <code>StrokePaint</code> |
        <code>&#x3C;filter-primitive-reference></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>
        <code>SourceGraphic</code> for first filter primitive, otherwise result
        of previous filter primitive
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `SourceGraphic`
  - : This keyword represents the graphics elements that were the original input into the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.
- `SourceAlpha`
  - : This keyword represents the graphics elements that were the original input into the `<filter>` element. `SourceAlpha` has all of the same rules as `SourceGraphic` except that only the alpha channel is used.
- `BackgroundImage`
  - : This keyword represents an image snapshot of the SVG document under the filter region at the time that the `<filter>` element was invoked.
- `BackgroundAlpha`
  - : Same as `BackgroundImage` except only the alpha channel is used.
- `FillPaint`
  - : This keyword represents the value of the [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) property on the target element for the filter effect. In many cases, the `FillPaint` is opaque everywhere, but that might not be the case if a shape is painted with a gradient or pattern which itself includes transparent or semi-transparent parts.
- `StrokePaint`
  - : This keyword represents the value of the [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) property on the target element for the filter effect. In many cases, the `StrokePaint` is opaque everywhere, but that might not be the case if a shape is painted with a gradient or pattern which itself includes transparent or semi-transparent parts.
- `<filter-primitive-reference>`
  - : This value is an assigned name for the filter primitive in the form of a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). If supplied, then graphics that result from processing this filter primitive can be referenced by an in attribute on a subsequent filter primitive within the same filter element. If no value is provided, the output will only be available for re-use as the implicit input into the next filter primitive if that filter primitive provides no value for its in attribute.

## Workaround for BackgroundImage

`BackgroundImage` is not supported as a filter source in modern browsers (see the [feComposite compatibility table](Web-SVG-Reference-Element-feComposite--dadac4b47f.md)). We therefore need to import one of the images to blend inside the filter itself, using an `<feImage>` element.

> [!NOTE]
> Firefox [Bug 455986](https://bugzil.la/455986) means that `feImage` cannot load partial images, including circles, rectangles, paths or other fragments defined in the document. So that this example works on more browsers, a full external image of the logo is loaded.

### HTML

```html
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <filter id="backgroundMultiply">
      <!-- This will not work. -->
      <feBlend in="BackgroundImage" in2="SourceGraphic" mode="multiply" />
    </filter>
  </defs>
  <image
    href="mdn_logo_only_color.png"
    x="10%"
    y="10%"
    width="80%"
    height="80%" />
  <circle
    cx="50%"
    cy="40%"
    r="40%"
    fill="#cc0000"
    filter="url(#backgroundMultiply)" />
</svg>

<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <filter id="imageMultiply">
      <!-- This is a workaround. -->
      <feImage
        href="mdn_logo_only_color.png"
        x="10%"
        y="10%"
        width="80%"
        height="80%" />
      <feBlend in2="SourceGraphic" mode="multiply" />
    </filter>
  </defs>
  <circle
    cx="50%"
    cy="40%"
    r="40%"
    fill="#cc0000"
    filter="url(#imageMultiply)" />
</svg>
```

```css hidden
svg {
  width: 200px;
  height: 200px;
  display: inline;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/in)
