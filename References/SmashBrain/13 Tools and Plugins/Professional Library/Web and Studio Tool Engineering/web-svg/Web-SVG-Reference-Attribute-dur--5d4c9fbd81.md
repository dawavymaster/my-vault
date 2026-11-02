---
title: MDN — dur
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dur
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f75775597fe630a9abb97ca095d8cdcf953afdddfe20ff437039e9ef0256d6e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — dur

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dur) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/dur/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/dur/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.animate.dur`

## Reference text

The **`dur`** attribute indicates the simple duration of an animation.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 220 150" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="100" height="100">
    <animate
      attributeType="XML"
      attributeName="y"
      from="0"
      to="50"
      dur="1s"
      repeatCount="indefinite" />
  </rect>
  <rect x="120" y="0" width="100" height="100">
    <animate
      attributeType="XML"
      attributeName="y"
      from="0"
      to="50"
      dur="3s"
      repeatCount="indefinite" />
  </rect>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dur)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md"
            >&#x3C;clock-value></a
          ></code
        >
        | <code>media</code> | <code>indefinite</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>indefinite</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `<clock-value>`
  - : This value specifies the length of the simple duration. The value must be greater than 0 and can be expressed with hours (`h`), minutes (`m`), seconds (`s`) or milliseconds (`ms`). It's possible to combine those time representations to create some complex durations like `hh:mm:ss.iii` or `mm:ss.iii`.
- `media`
  - : This value specifies the simple duration as the intrinsic media duration. This is only valid for elements that define media.
    (For [animation elements](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#animation_elements) the attribute will be ignored if `media` is specified.)
- `indefinite`
  - : This value specifies the simple duration as indefinite.

> [!NOTE]
> The [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) will not work if the simple duration is indefinite (although this may still be useful for [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set) elements).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dur)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/dur)
