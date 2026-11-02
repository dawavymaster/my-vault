---
title: MDN — type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed31149355513e74af457efb441c0b4d109949b287bcd0c5827b4255b484c8a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 536
---

# MDN — type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<feColorMatrix>](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) · [<script>](Web-SVG-Reference-Element-script--eeef1447ab.md) · [<style>](Web-SVG-Reference-Element-style--eb96a12ac9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`

## Reference text

The `type` attribute is a generic attribute and it has different meaning based on the context in which it's used.

- For the [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform) element, it defines the type of transformation, whose values change over time.
- For the [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) element, it indicates the type of matrix operation. The keyword `matrix` indicates that a full 5x4 matrix of values will be provided. The other keywords represent convenience shortcuts to allow commonly used color operations to be performed without specifying a complete matrix.
- For the [feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR), [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG), [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB), and [feFuncA](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncA) elements, it Indicates the type of component transfer function.
- For the [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) element, it indicates whether the filter primitive should perform a noise or turbulence function.
- For the [style](Web-SVG-Reference-Element-style--eb96a12ac9.md) and [script](Web-SVG-Reference-Element-script--eeef1447ab.md) elements, it defines the content type of the element.

You can use this attribute with the following SVG elements:

- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)
- [feFuncA](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncA)
- [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB)
- [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG)
- [feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR)
- [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)
- [script](Web-SVG-Reference-Element-script--eeef1447ab.md)
- [style](Web-SVG-Reference-Element-style--eb96a12ac9.md)

## Usage context

### For the &lt;animateTransform&gt; elements

SVG element: [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Categories</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong><code>translate</code></strong> | <code>scale</code> |
        <code>rotate</code> | <code>skewX</code> | <code>skewY</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Normative document</th>
      <td>
        <a
          href="https://svgwg.org/specs/animations/#AnimateTransformElementTypeAttribute"
          >Scalable Vector Graphics (SVG) 2</a
        >
      </td>
    </tr>
  </tbody>
</table>

### For the &lt;feColorMatrix&gt; element

SVG element: [feColorMatrix](Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Categories</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>
        <strong><code>matrix</code></strong> | <code>saturate</code> |
        <code>hueRotate</code> | <code>luminanceToAlpha</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Normative document</th>
      <td>
        <a
          href="https://drafts.csswg.org/filter-effects-1/#element-attrdef-fecolormatrix-type"
          rel="external"
          >Filter Effects Module Level 1</a
        >
      </td>
    </tr>
  </tbody>
</table>

### For the &lt;feFuncR&gt;, &lt;feFuncG&gt;, &lt;feFuncB&gt;, and &lt;feFuncA&gt; elements

SVG elements: [feFuncR](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncR), [feFuncG](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncG), [feFuncB](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncB), [feFuncA](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFuncA)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Categories</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>identity</code> | <code>table</code> | <code>discrete</code> |
        <code>linear</code> | <code>gamma</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Normative document</th>
      <td>
        <a
          href="https://drafts.csswg.org/filter-effects-1/#element-attrdef-fecomponenttransfer-type"
          rel="external"
          >Filter Effects Module Level 1</a
        >
      </td>
    </tr>
  </tbody>
</table>

### For the &lt;feTurbulence&gt; element

SVG element: [feTurbulence](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Categories</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>fractalNoise</code> | <strong><code>turbulence</code></strong>
      </td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Normative document</th>
      <td>
        <a
          href="https://drafts.csswg.org/filter-effects-1/#element-attrdef-feturbulence-type"
          rel="external"
          >Filter Effects Module Level 1</a
        >
      </td>
    </tr>
  </tbody>
</table>

### For the &lt;style&gt; and &lt;script&gt; elements

SVG elements: [style](Web-SVG-Reference-Element-style--eb96a12ac9.md), [script](Web-SVG-Reference-Element-script--eeef1447ab.md)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Categories</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td>&#x3C;media-type></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">Normative document</th>
      <td>
        <a
          href="https://w3c.github.io/svgwg/svg2-draft/interact.html#ScriptElementTypeAttribute"
          rel="external"
          >Scalable Vector Graphics (SVG) 2</a
        ><br /><a
          href="https://w3c.github.io/svgwg/svg2-draft/styling.html#StyleElementTypeAttribute"
          rel="external"
          >Scalable Vector Graphics (SVG) 2</a
        >
      </td>
    </tr>
  </tbody>
</table>
