---
title: MDN — CSS Properties and Values API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 836a33e35035e8ef1e705a6c13a22c3cd79d19ca0f71a999a3262769a2bbea69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — CSS Properties and Values API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS properties and values API](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](Web-API-Houdini_APIs--160601f317.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_properties_and_values_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_properties_and_values_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.CSSPropertyRule', 'api.CSS.registerProperty_static']`

## Reference text

[MDN DefaultAPISidebar — CSS Properties and Values API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API)

The **CSS Properties and Values API** — part of the [CSS Houdini](Web-API-Houdini_APIs--160601f317.md) umbrella of APIs — allows developers to explicitly define their [CSS custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking, default values, and properties that do or do not inherit their value.

## Interfaces

- [CSS.registerProperty](Web-API-CSS-registerProperty_static--39b51f91f3.md)
  - : Defines how a browser should parse [CSS custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md). Access this interface through [CSS.registerProperty](Web-API-CSS-registerProperty_static--39b51f91f3.md) in [JavaScript](../web-javascript/Web-JavaScript--814772e047.md).
- [@property](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md)
  - : Defines how a browser should parse [CSS custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md). Access this interface through [@property](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) in [CSS](../web-css/Web-CSS--2f6ea8623d.md).

## Examples

The following will register a [custom property](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md) named `--my-color` using [CSS.registerProperty](Web-API-CSS-registerProperty_static--39b51f91f3.md) in [JavaScript](../web-javascript/Web-JavaScript--814772e047.md). `--my-color` will use the CSS color syntax, it will have a default value of `#c0ffee`, and it will not inherit its value:

```js
window.CSS.registerProperty({
  name: "--my-color",
  syntax: "<color>",
  inherits: false,
  initialValue: "#c0ffee",
});
```

The same registration can take place in [CSS](../web-css/Web-CSS--2f6ea8623d.md) using the [@property](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md):

```css
@property --my-color {
  syntax: "<color>";
  inherits: false;
  initial-value: #c0ffee;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API)

## See also

- [Using the CSS properties and values API](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md)
- [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Typed Object Model](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)
