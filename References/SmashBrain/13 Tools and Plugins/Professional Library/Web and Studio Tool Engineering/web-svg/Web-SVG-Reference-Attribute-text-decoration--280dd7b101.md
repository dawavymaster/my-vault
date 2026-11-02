---
title: MDN — text-decoration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-decoration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09f7abb898387b42eed1da2dc225d0f8b831ac67c90be325207e5ca11aeb56f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — text-decoration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`text-decoration` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-color` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md) · [`text-decoration-line` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) · [`text-decoration-style` CSS property](../web-css/Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md) · [paint-order](Web-SVG-Reference-Attribute-paint-order--9cd5380e04.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-decoration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-decoration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/text-decoration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.text-decoration`

## Reference text

The **`text-decoration`** attribute defines whether text is decorated with an underline, overline and/or strike-through. It is a shorthand for the [text-decoration-line](../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) and [text-decoration-style](../web-css/Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md) properties.

The fill and stroke of the text decoration are given by the fill and stroke of the text at the point where the text decoration is declared.

The paint order of the text decoration, i.e., the fill and stroke, is determined by the value of the [paint-order](Web-SVG-Reference-Attribute-paint-order--9cd5380e04.md) attribute at the point where the text decoration is declared.

> [!NOTE]
> As a presentation attribute, `text-decoration` also has a CSS property counterpart: [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 250 50" xmlns="http://www.w3.org/2000/svg">
  <text y="20" text-decoration="underline">Underlined text</text>
  <text x="0" y="40" text-decoration="line-through">Struck-through text</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-decoration)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md"
            >&#x3C;'text-decoration-line'></a
          ></code
        >
        ||
        <code
          ><a href="../web-css/Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md"
            >&#x3C;'text-decoration-style'></a
          ></code
        >
        ||
        <code
          ><a href="../web-css/Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md"
            >&#x3C;'text-decoration-color'></a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>See individual properties</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the [CSS `text-decoration`](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-decoration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/text-decoration)

## See also

- CSS [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property
