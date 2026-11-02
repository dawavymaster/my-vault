---
title: MDN — CSS properties and values API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56991305e118d593c1e448ac023af88d3c2883b6ea4235493591e0f1ff65cc70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 673
---

# MDN — CSS properties and values API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS properties and values API](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.css-houdini.org/css-properties-values-api-1/`

## Reference text

The **CSS properties and values API** module defines a method for registering new CSS properties, defining the property's data type, inheritance behavior, and, optionally, an initial value.
This API expands on [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module, which allows authors to define custom properties in CSS using [two dash syntax (`--`)](Web-CSS-Reference-Properties--bc5a3da729.md).
The CSS properties and values API is part of the [CSS Houdini](../web-api/Web-API-Houdini_APIs--160601f317.md) umbrella of APIs.

Custom properties let you reuse values across a project to simplify complex or repetitive stylesheets.
Basic custom properties are defined in the [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module.
The CSS properties and values API expands on that module, enabling adding metadata to custom properties using CSS with the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule or, alternatively, using JavaScript's [CSS.registerProperty](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) method.

Whether registered with CSS or JavaScript, setting metadata on custom properties provides for an expected data type that the browser can use depending on the context, defines an initial value, and lets you control inheritance.

CSS properties and values API custom property registration is more robust than the more basic CSS cascading variable custom property declaration, especially when it comes to transitioning and animating values as browsers can interpolate between custom values of this type, whereas properties that use [two dash syntax (`--`)](Web-CSS-Reference-Properties--bc5a3da729.md) behave more like a string substitution.

## Properties and values API in action

To see how custom properties and values can be used via API, hover over the box below.

```js hidden
CSS.registerProperty({
  name: "--stop-color",
  syntax: "<color>",
  inherits: false,
  initialValue: "cornflowerblue",
});
```

```css hidden
.box {
  padding: 1rem;
  width: 90%;
  height: 4rem;
  font-family: sans-serif;
  font-size: large;
  color: white;
  border-radius: 0.5rem;
}

.box {
  background: linear-gradient(to right, var(--stop-color), lavenderblush);
  transition: --stop-color 2s;
}

.box:hover {
  --stop-color: aquamarine;
}
```

```html hidden
<div class="box"><p>Linear gradient with transition</p></div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API)

The box has a [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) consisting of a [linear gradient](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md) from `--stop-color` (the custom property) to [`lavenderblush`](Web-CSS-Reference-Values-named-color--b3c5a26326.md).
The value of `--stop-color` is set to `cornflowerblue` at first, but when you hover over the box, `--stop-color` [transitions](Web-CSS-Reference-Properties-transition--5d723926a0.md) to `aquamarine` over two seconds (`linear-gradient(to right, aquamarine, lavenderblush)`).

## Reference

### At-rules and descriptors

- [@property](Web-CSS-Reference-At-rules--property--403931287f.md)
  - [syntax](Web-CSS-Reference-At-rules--property--403931287f.md) descriptor
    - [`+` and `#`](Web-CSS-Reference-At-rules--property--403931287f.md) multipliers
    - [`|`](Web-CSS-Reference-At-rules--property--403931287f.md) combinator
  - [inherits](Web-CSS-Reference-At-rules--property--403931287f.md) descriptor
  - [initial-value](Web-CSS-Reference-At-rules--property--403931287f.md) descriptor

### Interfaces and APIs

- [CSSPropertyRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPropertyRule)
- [CSS.registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md)

## Guides

- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
  - : Covers how to register CSS custom properties with the `@property` at-rule and explains the benefits of doing so.
- [Using the CSS properties and values API](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md)
  - : Explains how to register custom properties in CSS and JavaScript, with hints on handling undefined and invalid values, fallbacks, and inheritance.
- [CSS Houdini](Web-CSS-Guides-Properties_and_values_API-Houdini--383cf0ad34.md)
  - : Reference guide to Houdini resources including the CSS modules, API guides, and external resources.
- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
  - : Explains what CSS Houdini is and its advantages, along with a list of available APIs and their statuses.

## Related concepts

- [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
- [CSSRule](../web-api/Web-API-CSSRule--b0ce4dbfc0.md)
- [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)
- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md)
- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Worklet](../web-api/Web-API-Worklet--769d95ef3b.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API)

## See also

- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md)
- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) module
- [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) module
- [Worklet](../web-api/Web-API-Worklet--769d95ef3b.md) interface
- [CSS `env()`](Web-CSS-Reference-Values-env--659414c4d2.md)
- [CSS Typed Object Model](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
