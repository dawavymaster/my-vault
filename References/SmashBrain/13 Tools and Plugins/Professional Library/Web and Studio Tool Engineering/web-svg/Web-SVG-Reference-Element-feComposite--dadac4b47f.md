---
title: MDN — <feComposite>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5643d15baaba5c01b7829124823c48beeafcb588c54d4415312bf47ad7aacf8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 689
---

# MDN — <feComposite>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFECompositeElement](../web-api/Web-API-SVGFECompositeElement--ae7223b2c4.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fecomposite/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fecomposite/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.feComposite`

## Reference text

The **`<feComposite>`** [SVG](Web-SVG--08f1599d21.md) filter primitive performs the combination of two input images pixel-wise in image space using one of the Porter-Duff compositing operations: `over`, `in`, `atop`, `out`, `xor`, `lighter`, or `arithmetic`.

Like other filter primitives, it handles color components in the `linearRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) by default. You can use [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) to use `sRGB` instead.

The table below shows each of these operations using an image of the MDN logo composited with a red circle:

<table class="no-markdown">
  <tbody>
    <tr>
      <th>Operation</th>
      <th>Description</th>
    </tr>
    <tr>
      <td>
        <p>over [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)</p>
      </td>
      <td>
        The source graphic defined by the [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute
        (the MDN logo) is placed over the destination graphic defined by the
        [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) attribute (the circle).
        <p>
          This is the <em>default operation</em>, which will be used if no
          operation or an unsupported operation is specified.
        </p>
      </td>
    </tr>
    <tr>
      <td>
        <p>in [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)</p>
      </td>
      <td>
        The parts of the source graphic defined by the <code>in</code> attribute
        that overlap the destination graphic defined in the
        <code>in2</code> attribute, replace the destination graphic.
      </td>
    </tr>
    <tr>
      <td>
        <p>out [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)</p>
      </td>
      <td>
        The parts of the source graphic defined by the <code>in</code> attribute
        that fall outside the destination graphic defined in the
        <code>in2</code> attribute, are displayed.
      </td>
    </tr>
    <tr>
      <td>
        <p>atop [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)</p>
      </td>
      <td>
        The parts of the source graphic defined in the
        <code>in</code> attribute, which overlap the destination graphic defined
        in the <code>in2</code> attribute, replace the destination graphic. The
        parts of the destination graphic that do not overlap with the source
        graphic stay untouched.
      </td>
    </tr>
    <tr>
      <td>
        <p>xor [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)</p>
      </td>
      <td>
        The non-overlapping regions of the source graphic defined in the
        <code>in</code> attribute and the destination graphic defined in the
        <code>in2</code> attribute are combined.
      </td>
    </tr>
    <tr>
      <td>
        <p>
          lighter [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)
        </p>
      </td>
      <td>
        The sum of the source graphic defined in the <code>in</code> attribute
        and the destination graphic defined in the <code>in2</code> attribute is
        displayed.
      </td>
    </tr>
    <tr>
      <td>
        <p>
          arithmetic
          [Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)
        </p>
      </td>
      <td>
        <p>
          The <code>arithmetic</code> operation is useful for combining the
          output from the [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md) and
          [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md) filters with texture
          data. If the <code>arithmetic</code> operation is chosen, each result
          pixel is computed using the following formula:
        </p>
        <pre class="brush: plain">result = k1*i1*i2 + k2*i1 + k3*i2 + k4</pre>
        <p>where:</p>
        <ul>
          <li>
            <code>i1</code> and <code>i2</code> indicate the corresponding pixel
            channel values of the input image, which map to
            [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md) and [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md) respectively
          </li>
          <li>
            [k1](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k1), [k2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k2),
            [k3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k3), and [k4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k4) indicate the
            values of the attributes with the same name.
          </li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)

## Attributes

- [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md): First input for the given filter primitive.
- [in2](Web-SVG-Reference-Attribute-in2--c9059480d9.md): Second input for the given filter primitive (works the same as the `in` attribute).
- [operator](Web-SVG-Reference-Attribute-operator--f1c52a7908.md): `over` | `in` | `out` | `atop` | `xor` | `lighter` | `arithmetic`
- [k1](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k1), [k2](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k2), [k3](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k3), [k4](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/k4): Values used for calculating the result pixel in `arithmetic` [operator](Web-SVG-Reference-Attribute-operator--f1c52a7908.md) filter primitives.
- [Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md): [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

## DOM Interface

This element implements the [SVGFECompositeElement](../web-api/Web-API-SVGFECompositeElement--ae7223b2c4.md) interface.

## Example

This example defines filters for each of the supported operations (`over`, `atop`, `lighter`, etc.), which composite an input `SourceGraphic` with an image of the MDN logo. The filters are each applied to a circle element, which is then used as the `SourceGraphic`.

> [!NOTE]
> `BackgroundImage` cannot be used as a compositing source on modern browsers, so we can't define a filter that composites using whatever pixels happen to be under the filter as one of the sources. The approach taken here is a [workaround because we can't use `BackgroundImage`](Web-SVG-Reference-Attribute-in--ab60e032e2.md).

### SVG

```html
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <filter id="imageOver">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="over" />
    </filter>
    <filter id="imageIn">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="in" />
    </filter>
    <filter id="imageOut">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="out" />
    </filter>
    <filter id="imageAtop">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="atop" />
    </filter>
    <filter id="imageXor">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="xor" />
    </filter>
    <filter id="imageArithmetic">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite
        in2="SourceGraphic"
        operator="arithmetic"
        k1="0.1"
        k2="0.2"
        k3="0.3"
        k4="0.4" />
    </filter>
    <filter id="imageLighter">
      <feImage href="mdn_logo_only_color.png" x="10px" y="10px" width="160px" />
      <feComposite in2="SourceGraphic" operator="lighter" />
    </filter>
  </defs>
  <g transform="translate(0,25)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageOver)" />
    <text x="80" y="-5">over</text>
  </g>
  <g transform="translate(200,25)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageIn)" />
    <text x="80" y="-5">in</text>
  </g>
  <g transform="translate(400,25)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageOut)" />
    <text x="80" y="-5">out</text>
  </g>
  <g transform="translate(600,25)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageAtop)" />
    <text x="80" y="-5">atop</text>
  </g>
  <g transform="translate(0,240)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageXor)" />
    <text x="80" y="-5">xor</text>
  </g>
  <g transform="translate(200,240)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageArithmetic)" />
    <text x="70" y="-5">arithmetic</text>
  </g>
  <g transform="translate(400,240)">
    <circle
      cx="90px"
      cy="80px"
      r="70px"
      fill="#cc0000"
      filter="url(#imageLighter)" />
    <text x="80" y="-5">lighter</text>
  </g>
</svg>
```

```css hidden
svg {
  width: 800px;
  height: 400px;
  display: inline;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feComposite)

## See also

- [SVG filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)
- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feComponentTransfer](Web-SVG-Reference-Element-feComponentTransfer--243c1b4185.md)
- [feConvolveMatrix](Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md)
- [feDiffuseLighting](Web-SVG-Reference-Element-feDiffuseLighting--4d791ee2b4.md)
- [feDisplacementMap](Web-SVG-Reference-Element-feDisplacementMap--c97c7eee75.md)
- [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood)
- [feGaussianBlur](Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [feMerge](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMerge)
- [feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)
- [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset)
- [feSpecularLighting](Web-SVG-Reference-Element-feSpecularLighting--02b7e511c9.md)
- [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
- [SVG tutorial: Filter effects](Web-SVG-Tutorials-SVG_from_scratch-Filter_effects--8576db6e27.md)
