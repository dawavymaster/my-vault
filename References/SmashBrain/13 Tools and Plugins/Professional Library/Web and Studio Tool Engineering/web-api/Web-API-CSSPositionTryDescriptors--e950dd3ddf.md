---
title: MDN — CSSPositionTryDescriptors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryDescriptors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c3b9e900bb45c77c690277725fa64bff9bbd1d3246fb2fbc52f3db1c07099c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 708
---

# MDN — CSSPositionTryDescriptors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript object basics](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](../web-css/Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryDescriptors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspositiontrydescriptors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csspositiontrydescriptors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSPositionTryDescriptors`

## Reference text

The **`CSSPositionTryDescriptors`** interface defines properties that represent the list of CSS descriptors that can be set in the body of a [@position-try](../web-css/Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

Each descriptor in the body of the corresponding [@position-try](../web-css/Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) at-rule can be accessed using either its property name in [bracket notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md) or the camel-case version of the property name "propertyName" in [dot notation](../learn_web_development/Learn_web_development-Core-Scripting-Object_basics--7562cec689.md).
For example, you can access the CSS property "property-name" as `style["property-name"]` or `style.propertyName`, where `style` is a `CSSPositionTryDescriptors` instance.
A property with a single-word name like [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) can be accessed using either notation: `style["height"]` or `style.height`.

> [!NOTE]
> The [CSSPositionTryRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule) interface represents a [@position-try](../web-css/Web-CSS-Reference-At-rules--position-try--4aac1a3468.md) at-rule, and the [CSSPositionTryRule.style](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule/style) property is an instance of this object.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryDescriptors)

## Instance properties

_Inherits properties from its ancestor [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

The following property names, in snake-case (accessed using bracket notation) and camel-case (accessed using dot notation), each represent the value of a descriptor in the corresponding `@position-try` at-rule:

- `align-self` or `alignSelf`
  - : A string representing the value of an [align-self](../web-css/Web-CSS-Reference-Properties-align-self--da11feb303.md) descriptor.
- `block-size` or `blockSize`
  - : A string representing the value of a [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size) descriptor.
- `bottom`
  - : A string representing the value of a [bottom](../web-css/Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) descriptor.
- `height`
  - : A string representing the value of a [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) descriptor.
- `inline-size` or `inlineSize`
  - : A string representing the value of an [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) descriptor.
- `inset`
  - : A string representing the value of an [inset](../web-css/Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) descriptor.
- `position-area` or `positionArea`
  - : A string representing the value of a [position-area](../web-css/Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) descriptor.
- `inset-block` or `insetBlock`
  - : A string representing the value of an [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) descriptor.
- `inset-block-end` or `insetBlockEnd`
  - : A string representing the value of an [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end) descriptor.
- `inset-block-start` or `insetBlockStart`
  - : A string representing the value of an [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start) descriptor.
- `inset-inline` or `insetInline`
  - : A string representing the value of an [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) descriptor.
- `inset-inline-end` or `insetInlineEnd`
  - : A string representing the value of an [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end) descriptor.
- `inset-inline-start` or `insetInlineStart`
  - : A string representing the value of an [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start) descriptor.
- `justify-self` or `justifySelf`
  - : A string representing the value of a [justify-self](../web-css/Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) descriptor.
- `left`
  - : A string representing the value of a [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md) descriptor.
- `margin`
  - : A string representing the value of a [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) descriptor.
- `margin-block` or `marginBlock`
  - : A string representing the value of a [margin-block](../web-css/Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) descriptor.
- `margin-block-end` or `marginBlockEnd`
  - : A string representing the value of a [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end) descriptor.
- `margin-block-start` or `marginBlockStart`
  - : A string representing the value of a [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start) descriptor.
- `margin-bottom` or `marginBottom`
  - : A string representing the value of a [margin-bottom](../web-css/Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) descriptor.
- `margin-inline` or `marginInline`
  - : A string representing the value of a [margin-inline](../web-css/Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) descriptor.
- `margin-inline-end` or `marginInlineEnd`
  - : A string representing the value of a [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end) descriptor.
- `margin-inline-start` or `marginInlineStart`
  - : A string representing the value of a [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start) descriptor.
- `margin-left` or `marginLeft`
  - : A string representing the value of a [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) descriptor.
- `margin-right` or `marginRight`
  - : A string representing the value of a [margin-right](../web-css/Web-CSS-Reference-Properties-margin-right--2a01f93b03.md) descriptor.
- `margin-top` or `marginTop`
  - : A string representing the value of a [margin-top](../web-css/Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) descriptor.
- `max-block-size` or `maxBlockSize`
  - : A string representing the value of a [max-block-size](../web-css/Web-CSS-Reference-Properties-max-block-size--9789fa415f.md) descriptor.
- `max-height` or `maxHeight`
  - : A string representing the value of a [max-height](../web-css/Web-CSS-Reference-Properties-max-height--465bc59496.md) descriptor.
- `max-inline-size` or `maxInlineSize`
  - : A string representing the value of a [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size) descriptor.
- `max-width` or `maxWidth`
  - : A string representing the value of a [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md) descriptor.
- `min-block-size` or `minBlockSize`
  - : A string representing the value of a [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size) descriptor.
- `min-height` or `minHeight`
  - : A string representing the value of a [min-height](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) descriptor.
- `min-inline-size` or `minInlineSize`
  - : A string representing the value of a [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size) descriptor.
- `min-width` or `minWidth`
  - : A string representing the value of a [min-width](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md) descriptor.
- `place-self` or `placeSelf`
  - : A string representing the value of a [place-self](../web-css/Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md) descriptor.
- `position-anchor` or `positionAnchor`
  - : A string representing the value of a [position-anchor](../web-css/Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) descriptor.
- `right`
  - : A string representing the value of a [right](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md) descriptor.
- `top`
  - : A string representing the value of a [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md) descriptor.
- `width`
  - : A string representing the value of a [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) descriptor.

## Instance methods

_No specific methods; inherits methods from its ancestor [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)._

## Examples

The CSS includes a `@position-try` at-rule with a name of `--custom-right` and three descriptors.

```css
@position-try --custom-right {
  position-area: right;
  width: 100px;
  margin-left: 10px;
}
```

```js
const myRules = document.styleSheets[0].cssRules;
const tryOption = myRules[0]; // a CSSPositionTryRule
console.log(tryOption.style); // "[object CSSPositionTryDescriptors]"
console.log(tryOption.style.margin); // "0 0 0 10px"
console.log(tryOption.style["position-area"]); // "right"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryDescriptors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryDescriptors)

## See also

- [CSSPositionTryRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule)
- [@position-try](../web-css/Web-CSS-Reference-At-rules--position-try--4aac1a3468.md)
- [position-try-fallbacks](../web-css/Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)
- [Handling overflow: try options and conditional hiding](../web-css/Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md)
