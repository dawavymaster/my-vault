---
title: MDN — path
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/path
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e56d243585425941a3cff8a6cb3dea3f151422ecf14d1766e1fcd3d825b556b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — path

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [d](Web-SVG-Reference-Attribute-d--44968ae390.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/path) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/path/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/path/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://w3c.github.io/svgwg/svg2-draft/text.html#TextPathElementPathAttribute', 'https://svgwg.org/specs/animations/#AnimateMotionElementPathAttribute']`

## Reference text

The **`path`** attribute has two different meanings, either it defines a text path along which the characters of a text are rendered, or a motion path along which a referenced element is animated.

You can use this attribute with the following SVG elements:

- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <path
    id="MyPath"
    fill="none"
    stroke="silver"
    d="M10,90 Q90,90 90,45 Q90,10 50,10 Q10,10 10,40 Q10,70 45,70 Q70,70 75,50" />

  <text>
    <textPath
      path="M10,90 Q90,90 90,45 Q90,10 50,10 Q10,10 10,40 Q10,70 45,70 Q70,70 75,50">
      Quick brown fox jumps over the lazy dog.
    </textPath>
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/path)

## animateMotion

For [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), `path` defines the motion path, expressed in the same format and interpreted the same way as the [d](Web-SVG-Reference-Attribute-d--44968ae390.md) geometric property for the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element. The effect of a motion path animation is a translation along the x- and y-axes of the current user coordinate system by the x and y values computed over time.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;path-data></code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `<path-data>`
  - : This value defines the motion path along which the referenced element is animated. For detailed information about the commands that can be used, see the [explanation for the `d` attribute](Web-SVG-Reference-Attribute-d--44968ae390.md).

## textPath

For [textPath](Web-SVG-Reference-Element-textPath--757425084c.md), `path` defines the path onto which the [glyphs](https://developer.mozilla.org/en-US/docs/Glossary/glyph) of a [text](Web-SVG-Reference-Element-text--d3ea856586.md) element will be rendered. An empty string indicates that there is no path data for the element. This means that the text within the `<textPath>` element does not render or contribute to the bounding box of the `<text>` element. If the attribute is not specified, the path specified in [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) is used instead.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;path-data></code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>Path specified in [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<path-data>`
  - : This value defines the text path along which the glyphs of the `<text>` element are aligned. For detailed information about the commands that can be used, see the [explanation for the `d` attribute](Web-SVG-Reference-Attribute-d--44968ae390.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/path)
