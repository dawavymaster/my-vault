---
title: 'MDN — SVGTextPathElement: spacing property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/spacing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4093a3389ec170ba79b524287a1098110d93fad5fcc583f43c9fb06a7ebcdd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — SVGTextPathElement: spacing property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md) · [SVGTextPathElement: method property](Web-API-SVGTextPathElement-method--2224999780.md) · [<textPath>](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/spacing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/spacing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/spacing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGTextPathElement.spacing`

## Reference text

The **`spacing`** read-only property of the [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md) interface represents the spacing between typographic characters that are to be rendered along a path.

Note that the `spacing.baseVal` property reflects the [spacing](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/spacing) attribute of the given [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md) element, as an enumerated value.
While `spacing` is read-only, you can use `spacing.baseVal` to modify the value of the corresponding attribute.

In SVG 2, `spacing.animVal` also reflects the non-animated value of the attribute.

## Value

An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) object.

The following static properties indicate the values that can be returned from `spacing.baseVal` (and `spacing.animVal`):

- [`SVGTextPathElement.TEXTPATH_SPACINGTYPE_UNKNOWN`](Web-API-SVGTextPathElement--e6dd1724f3.md) (0)
  - : The type is not one of the predefined types.
    This value cannot be set.
- [`SVGTextPathElement.TEXTPATH_SPACINGTYPE_AUTO`](Web-API-SVGTextPathElement--e6dd1724f3.md) (1)
  - : Corresponds to the value [`auto`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/spacing#auto).
- [`SVGTextPathElement.TEXTPATH_SPACINGTYPE_EXACT`](Web-API-SVGTextPathElement--e6dd1724f3.md) (2)
  - : Corresponds to the value [`exact`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/spacing#exact).

Note that `baseVal` cannot be set to `0` (`TEXTPATH_SPACINGTYPE_UNKNOWN`) or any value other than those listed above.
`animVal` is read-only and with throw if you attempt to write to it.

## Examples

### Accessing the `spacing` property

```html
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">
  <defs>
    <path id="myPath" d="M10 80 C 40 10, 65 10, 95 80 S 150 150, 180 80" />
  </defs>
  <text font-size="20" fill="blue">
    <textPath id="myTextPath" href="#myPath" spacing="auto">
      This text follows a path!
    </textPath>
  </text>
</svg>
```

```js
const textPath = document.getElementById("myTextPath");

// Access the spacing property
console.log(textPath.spacing.baseVal); // Output: 1 (TEXTPATH_SPACINGTYPE_AUTO)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/spacing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/spacing)

## See also

- [SVGTextPathElement.method](Web-API-SVGTextPathElement-method--2224999780.md)
- [SVGTextPathElement.side](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/side)
- [`SVGTextPathElement` spacing types](Web-API-SVGTextPathElement--e6dd1724f3.md)
