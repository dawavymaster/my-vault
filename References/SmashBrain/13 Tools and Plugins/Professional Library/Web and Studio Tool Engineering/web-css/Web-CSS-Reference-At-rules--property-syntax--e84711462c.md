---
title: MDN — `syntax` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0566254bc64aabd0157686d6d97aacf0fe557adebbee364e9ea59f5a770ddc4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 427
---

# MDN — `syntax` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/syntax/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/syntax/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.property.syntax`

## Reference text

The **`syntax`** descriptor of the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) defines the allowed value types for the registered [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md).
It controls how the property's specified value is processed to derive the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).
It is a required descriptor; if missing or invalid, the entire `@property` rule is invalid and ignored.

## Syntax

```css
/* A data type name */
syntax: "<color>";

/* A '|' combinator for multiple data types */
syntax: "<length> | <percentage>";

/* Space-separated list of values */
syntax: "<color>+";

/* Comma-separated list of values */
syntax: "<length>#";

/* Keywords */
syntax: "small | medium | large";

/* Combination of data type and keyword */
syntax: "<length> | auto";

/* Universal syntax value */
syntax: "*";
```

### Values

A string (known as the syntax string) that defines the allowed values.
It can be one of the following:

- One or more syntax component names, which can be:
  - Data type names (written with angle brackets, such as `<color>` or `<length>`)
  - Keywords (written without angle brackets, such as `auto` or `none`)
- The universal syntax `*`, which accepts any valid CSS value.
  It cannot be multiplied or combined with other syntax components.

The syntax component names can be used alone or multiplied and combined in different ways:

- The `+` (space-separated) and `#` (comma-separated) multipliers indicate that a list of values is expected.
  For example, `<color>#` means a comma-separated list of `<color>` values is the expected syntax.

- The vertical line (`|`) combinator can create "or" conditions for the expected syntax.
  For example, `<length> | auto` accepts `<length>` or `auto`, and `<color># | <integer>#` expects a comma-separated list of `<color>` values or a comma-separated list of `<integer>` values.

The following syntax component names are supported:

- `"<angle>"`
  - : Accepts any valid [angle](Web-CSS-Reference-Values-angle--351b81e429.md) value.
- `"<color>"`
  - : Accepts any valid [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value.
- `"<custom-ident>"`
  - : Accepts any valid [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) value.
- `"<image>"`
  - : Accepts any valid [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value.
- `"<integer>"`
  - : Accepts any valid [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) value.
- `"<length>"`
  - : Accepts any valid [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value.
- `"<length-percentage>"`
  - : Accepts any valid [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value and any valid [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) expression combining `<length>` and `<percentage>` values.
- `"<number>"`
  - : Accepts any valid [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) value.
- `"<percentage>"`
  - : Accepts any valid [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value.
- `"<resolution>"`
  - : Accepts any valid [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md) value.
- `"<string>"`
  - : Accepts any valid [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) value.
- `"<time>"`
  - : Accepts any valid [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) value.
- `"<transform-function>"`
  - : Accepts any valid [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) value.
- `"<transform-list>"`
  - : Accepts a list of valid [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) values. It is equivalent to `"<transform-function>+"`.
- `"<url>"`
  - : Accepts any valid [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) value.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax)

## Examples

### Registering a custom property with type checking

This example shows how to define a custom property `--my-color` that allows only `<color>` values:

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property/syntax)

## See also

- Other [@property](Web-CSS-Reference-At-rules--property--403931287f.md) descriptors: [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md) and [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md)
- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
- [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Typed Object Model](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
