---
title: MDN — systemLanguage
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/systemLanguage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38f88cf7f7e592cbbe44a0d3a08915903a5a8ec9e25ca773abacd8e84120a301
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — systemLanguage

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<clipPath>](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/systemLanguage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/systemlanguage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/systemlanguage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.a.systemLanguage`

## Reference text

The **`systemLanguage`** attribute represents a list of supported language tags. This list is matched against the language defined in the user preferences.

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
      <td><code>&#x3C;language-tags></code></td>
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

- `<language-tags>`
  - : The value is a set of comma-separated tokens, each of which must be a valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).

`systemLanguage` is often used in conjunction with the [switch](Web-SVG-Reference-Element-switch--8e8b2f5916.md) element. If the attribute is used in other situations, then it represents a simple switch on the given element whether to render the element or not.

> [!NOTE]
> If several alternative language objects are enclosed in a `<switch>` and none of them matches, this may lead to situations where no content is displayed. It is thus recommended to include a "catch-all" choice at the end of such a `<switch>` which is acceptable in all cases.

The attribute evaluates to "true" if one of the language tags indicated by user preferences is a case-insensitive match or prefix (followed by a "-") of one of the language tags given in the value of this parameter. Otherwise it evaluates to "false".

> [!NOTE]
> The prefix matching rule does not imply that if a user understands a language with a certain tag, that the user will also understand all languages with the tag as prefix.

If the attribute is not present, then it implicitly evaluates to "true". If a null string or empty string value is given, the attribute evaluates to "false".

The prefix rule allows the use of prefix tags if this is the case.

Multiple languages may be listed for content that is intended for multiple audiences. For example, content that is presented simultaneously in the original Maori and English versions, would call for:

```html
<text systemLanguage="mi, en"><!-- content goes here --></text>
```

However, just because multiple languages are present within the object on which the `systemLanguage` test attribute is placed, this does not mean that it is intended for multiple linguistic audiences. An example would be a beginner's language primer, such as "A First Lesson in Latin," which is clearly intended to be used by an English-literate audience. In this case, the attribute should only include `en`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/systemLanguage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/systemLanguage)

## See also

- [requiredExtensions](Web-SVG-Reference-Attribute-requiredExtensions--47d7f6e046.md)
