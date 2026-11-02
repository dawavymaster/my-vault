---
title: MDN — requiredExtensions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/requiredExtensions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7e844d740e99026debefecfbbc079e564d7bc36faafde3cd32b9d62310733e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — requiredExtensions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/requiredExtensions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/requiredextensions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/requiredextensions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.requiredExtensions`

## Reference text

The **`requiredExtensions`** SVG [conditional processing attribute](Web-SVG-Reference-Attribute--f1085f013b.md) is a list of space-separated URL values each referencing a language extension. Language extensions are extended capabilities that go beyond those defined by standard browser specifications.

The value is a space-separated list of URL references identifying the required extensions. If all of the named extensions in the list are supported by the user agent, the element is rendered as usual. If attribute is present but the value is an empty string, or if any of the extensions are not supported by the browser, the browser will skip the element, along with all its descendants, not rendering it.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- [defs](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/defs)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- [g](Web-SVG-Reference-Element-g--49134b8073.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [switch](Web-SVG-Reference-Element-switch--8e8b2f5916.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <a href="Web-SVG-Guides-Content_type--09af16a30a.md"><code>&lt;list-of-IRIs&gt;</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>(none)</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/requiredExtensions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/requiredExtensions)

## See also

- [tabindex](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/tabindex)
- [systemLanguage](Web-SVG-Reference-Attribute-systemLanguage--fc4c028372.md)
- [requiredFeatures](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/requiredFeatures)
