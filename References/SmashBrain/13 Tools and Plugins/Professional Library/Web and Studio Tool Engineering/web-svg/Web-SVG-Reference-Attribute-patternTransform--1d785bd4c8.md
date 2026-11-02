---
title: MDN — patternTransform
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e7cad483a34069584d27eaa664416aa4c7b51c7fdfeced6ce4687825de0e10d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — patternTransform

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`transform` CSS property](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [transform](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) · [<pattern>](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patterntransform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/patterntransform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.pattern.patternTransform`

## Reference text

The **`patternTransform`** attribute defines a list of [transform definitions](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) that are applied to a pattern tile.

You can use this attribute with the following SVG elements:

- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <!-- Apply a transform on the tile -->
  <pattern
    id="p1"
    width=".25"
    height=".25"
    patternTransform="rotate(20)
                      skewX(30)
                      scale(1 0.5)">
    <circle cx="10" cy="10" r="10" />
  </pattern>

  <!-- Apply the transformed pattern tile -->
  <rect x="10" y="10" width="80" height="80" fill="url(#p1)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform)

## Elements

You can use this attribute with the SVG elements described in the sections below.

### `<pattern>`

For [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md), `patternTransform` defines a list of [transform definitions](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) that are applied to a pattern tile.

> [!NOTE]
> As of SVG2, it is also allowed to use the CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property. However, the current state of implementation isn't very good. For backward compatibility reason, it is highly suggested to keep using the `patternTransform` attribute.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <a href="Web-SVG-Reference-Attribute-transform--b3403bd6de.md"
          >&#x3C;transform-list></a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>Identity transform</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### Transform functions

To know more about the definition of transform functions, see the [transform](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute definition.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/patternTransform)
