---
title: 'MDN — SVGTextPathElement: method property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 035b048d7b7e783204864599cb57240f7357e607b328897b890eff902d80ce7a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — SVGTextPathElement: method property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md) · [SVGTextPathElement: spacing property](Web-API-SVGTextPathElement-spacing--d14fab1a69.md) · [method](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md) · [<textPath>](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGTextPathElement.method`

## Reference text

The **`method`** read-only property of the [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md) interface represents the method by which text should be rendered along the path.

Note that the `method.baseVal` property reflects the [method](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md) attribute of the given [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md) element, as an enumerated value.
While `method` is read-only, you can use `method.baseVal` to modify the value of the corresponding attribute.

In SVG 2, `side.method` also reflects the non-animated value of the attribute.

## Value

An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) object.

The following static properties indicate the values that can be returned from `method.baseVal` (and `method.animVal`):

- [`SVGTextPathElement.TEXTPATH_METHODTYPE_UNKNOWN`](Web-API-SVGTextPathElement--e6dd1724f3.md) (0)
  - : The type is not one of the predefined types.
- [`SVGTextPathElement.TEXTPATH_METHODTYPE_ALIGN`](Web-API-SVGTextPathElement--e6dd1724f3.md) (1)
  - : Corresponds to the value [`align`](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md).
- [`SVGTextPathElement.TEXTPATH_METHODTYPE_STRETCH`](Web-API-SVGTextPathElement--e6dd1724f3.md) (2)
  - : Corresponds to the value [`stretch`](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md).

Note that `baseVal` cannot be set to `0` (`TEXTPATH_METHODTYPE_UNKNOWN`) or any value other than those listed above.
`animVal` is read-only and with throw if you attempt to write to it.

## Examples

### Accessing the `method` property

```html
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">
  <defs>
    <path id="myPath" d="M10 80 C 40 10, 65 10, 95 80 S 150 150, 180 80" />
  </defs>
  <text font-size="20" fill="blue">
    <textPath id="myTextPath" href="#myPath" method="align">
      This text follows a path!
    </textPath>
  </text>
</svg>
```

```js
const textPath = document.getElementById("myTextPath");

// Access the method property
console.log(textPath.method.baseVal); // Output: 1 (TEXTPATH_METHODTYPE_ALIGN)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/method)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/method)

## See also

- [SVGTextPathElement.spacing](Web-API-SVGTextPathElement-spacing--d14fab1a69.md)
- [`SVGTextPathElement` method types](Web-API-SVGTextPathElement--e6dd1724f3.md)
