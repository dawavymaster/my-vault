---
title: MDN — `inherits` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bddd10a180ae2768cc02a5cd5c6a8140c6117895cec9c45783e2f784f458a0b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — `inherits` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/inherits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/inherits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.property.inherits`

## Reference text

The **`inherits`** [CSS](Web-CSS--2f6ea8623d.md) descriptor of the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) controls whether or not the registered [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md) inherits by default.
It is a required descriptor; if missing or invalid, the entire `@property` rule is invalid and ignored.

## Syntax

```css
/* Custom property does not inherit values */
inherits: false;

/* Custom property inherits values */
inherits: true;
```

### Values

- `true`
  - : The property inherits by default.
- `false`
  - : The property does not inherit by default.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits)

## Examples

### Setting inheritance behavior of a custom property

This example shows how to define a custom property `--my-color` that does not inherit its value from its parent elements:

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/inherits)

## See also

- Other [@property](Web-CSS-Reference-At-rules--property--403931287f.md) descriptors: [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md) and [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md)
- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
- [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Typed Object Model](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
