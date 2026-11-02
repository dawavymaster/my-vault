---
title: MDN — filter
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/filter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10d6e752f3402d9374979c9e2b23d0f99c9c714a7fe94fe2a03e2d5785026617
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — filter

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Value definition syntax](../web-css/Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md) · [`filter` CSS property](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) · [<use>](Web-SVG-Reference-Element-use--b16e1da4ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/filter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/filter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/filter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.filter`

## Reference text

The **`filter`** attribute specifies the filter effects defined by the [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element that shall be applied to its element.

> [!NOTE]
> As a presentation attribute, `filter` also has a CSS property counterpart: [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md). When both are specified, the CSS property takes priority.

Technically, `filter` can be applied to any element, but it only has effect on [container elements](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#container_elements) without the [defs](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/defs) element, all [graphics elements](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element#graphics_elements), and the [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) element.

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
  <filter id="blur">
    <feGaussianBlur stdDeviation="2" />
  </filter>

  <rect x="10" y="10" width="80" height="80" filter="url(#blur)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/filter)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>none</code>
        <a
          href="../web-css/Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md"
          title="Single bar: exactly one of the entities must be present"
          >|</a
        >
        <code>&#x3C;filter-value-list></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>none</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

For a description of the values see the CSS [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/filter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/filter)

## See also

- [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)
- CSS [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md) property
