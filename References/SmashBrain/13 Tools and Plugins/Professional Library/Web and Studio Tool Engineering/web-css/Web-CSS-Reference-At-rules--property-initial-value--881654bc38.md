---
title: MDN — `initial-value` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b9ce68e2b7a9e76d2195ea3c070194e397f1e57dbaf06a71383e24f9f5c9aef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — `initial-value` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [Registering custom properties in CSS](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/initial-value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/initial-value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.property.initial-value`

## Reference text

The **`initial-value`** descriptor of the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) specifies the initial value for the registered [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md).
It is a required descriptor unless the [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) descriptor value is the universal syntax (`*`).
If required but missing or invalid, the entire `@property` rule is invalid and ignored.

## Syntax

```css
/* Set initial color value */
initial-value: rebeccapurple;

/* Set initial length value */
initial-value: 16px;
```

### Values

A value that matches the type specified in the [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) descriptor.
For example, if `syntax` is `<color>`, then the `initial-value` must be a valid [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value.

If the value of the `syntax` descriptor is not the universal syntax definition, the `initial-value` descriptor has to be a [computationally independent](https://drafts.css-houdini.org/css-properties-values-api-1/#computationally-independent) value. This means the value can be converted into a computed value without depending on other values, except for "global" definitions independent of CSS. For example, `10px` is computationally independent—it doesn't change when converted to a computed value. `2in` is also valid, because `1in` is always equivalent to `96px`. However, `3em` is not valid, because the value of an `em` is dependent on the parent's [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value)

## Examples

### Setting an initial value for a custom property

This example shows how to define a custom property `--my-color` with an initial color value of `#c0ffee`. This initial value will be used when the property is not inherited (`inherits: false`) and no other value is set on the element.

```css
@property --my-color {
  syntax: "<color>";
  inherits: false;
  initial-value: #c0ffee;
}
```

Using [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) [CSS.registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md):

```js
window.CSS.registerProperty({
  name: "--my-color",
  syntax: "<color>",
  inherits: false,
  initialValue: "#c0ffee",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/initial-value)

## See also

- Other [@property](Web-CSS-Reference-At-rules--property--403931287f.md) descriptors: [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md) and [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md)
- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
- [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Typed Object Model](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
