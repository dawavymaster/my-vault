---
title: MDN — side
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2610a806e341722f1ec84e6d83f92a281c0adad5aade458f848b3753b585ef66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
upstream_status:
- experimental
---

# MDN — side

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<textPath>](Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/side/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/side/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.textPath.side`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side)

The **`side`** attribute determines the side of a path the text is placed on (relative to the path direction).

You can use this attribute with the following SVG elements:

- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)

## Example

### Basic usage

The following example draws two circular text paths, displaying text on the left-hand side and the right-hand side, respectively.

#### HTML

```css hidden
html,
body,
svg {
  height: 100%;
}

text {
  font:
    25px "Helvetica",
    "Arial",
    sans-serif;
}
```

```html
<svg viewBox="0 0 420 200" xmlns="http://www.w3.org/2000/svg">
  <text>
    <textPath href="#circle1" side="left">Text on left of path</textPath>
  </text>
  <text>
    <textPath href="#circle2" side="right">Text on right of path</textPath>
  </text>

  <circle id="circle1" cx="100" cy="100" r="70" fill="none" stroke="silver" />
  <circle id="circle2" cx="320" cy="100" r="70" fill="none" stroke="silver" />
</svg>
```

#### Result

Browsers that support setting the `side` attribute will display text to the left (outside) and to the right (inside) of the circular text path below.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><code>left</code> | <code>right</code></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>left</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `left`
  - : This value places the text on the left side of the path (relative to the path direction).
- `right`
  - : This value places the text on the right side of the path (relative to the path direction). This effectively reverses the path direction.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/side)

## See also

- [SVGTextPathElement.side](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/side)
