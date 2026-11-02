---
title: MDN — Registering custom properties in CSS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API/Registering_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 165a26cadb7c20b046940b501ebaa416a725429bfc36d4f2cde43c56efbaac1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1565
---

# MDN — Registering custom properties in CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [Using the CSS properties and values API](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API/Registering_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/registering_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/registering_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The `@property` at-rule, part of the [CSS Houdini](../web-api/Web-API-Houdini_APIs--160601f317.md) set of APIs, allows developers to explicitly define [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md). In this guide, we learn how to use `@property` for type checking and constraining, set default custom property values in CSS, and define whether a custom property can inherit values or not.

## Why register custom properties?

CSS custom properties, commonly called CSS variables, can be defined by basic declaration. Generally, these are declared on the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root), and can be overridden with a different value in subsequent rulesets — including in rules based on UI state and within container and media queries.

In this example, `--myColor` is assigned the value `#bada55` on `:root`, then set to a different value on `main`, which is inherited by all descendants of `main`. That value is overridden when `main` is hovered or is in a viewport that is less than `750px` wide. Within elements with a class of `circles`, `--myColor` is set to `45deg`, which is a different data type.

```css
:root {
  --myColor: #bada55;
}
main {
  --myColor: #cacaca;
}
main:hover {
  --myColor: #aabbbbaa;
}
@media (width < 750px) {
  main {
    --myColor: #aabbbbaa;
  }
}

.circles {
  --myColor: 45deg;
}
```

The [CSS properties and values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) provides methods of registering custom properties. Registering CSS custom properties sets the variable's type, inheritance, and default value, making them more predictable and performant.

Registered properties are validated when they're computed rather than when they are parsed. This means that:

- Invalid values won't appear as invalid when inspecting the element's properties.
- An invalid property included after a valid one won't fall back to the valid property. An invalid property will, however, fall back to its registered default.

By default, all CSS variables inherit. When you change a non-registered variable value, the browser re-parses the DOM to check which elements in the DOM tree are affected. With registered properties, setting the value `inherits: false;` tells the browser that, if the value changes, the children don't need to be reparsed, narrowing the scope of style recalculation.

Generally, you'll want to register your custom properties if you are animating the variable, implementing type checking, or guaranteeing predictable inheritance behavior. If you're creating a CSS framework, namespace and register your custom properties to ensure that they always have a default value, and prevent framework users from assigning invalid data types to them if they change their values.

In CSS, properties are registered using the `@property` at-rule. In this example, `--myColor` is globally registered as an inheritable color with the value `#bada55`, and used in `main` in the hovered state. The registration improves the animation performance because the value is of the correct type, and the browser doesn't need to parse the value before animating it. The `.circles` assignment is ignored because the property's data type is registered as `<color>`, not `<angle>`.

```css
@property --myColor {
  syntax: "<color>";
  inherits: true;
  initial-value: #bada55;
}

main:hover {
  color: var(--myColor);
  animation: color-change 2s linear forwards;
}

@keyframes color-change {
  to {
    color: red;
  }
}

.circles {
  --myColor: 45deg;
}
```

## The @property and descriptors

The `@property` rule enables custom property registration directly inside stylesheets without requiring any JavaScript. Valid `@property` rules produce registered custom properties, producing the same effect as calling [registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) with equivalent parameters.

The custom property name is a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) that starts with `--` and is followed by a valid, user-defined identifier. It is case-sensitive. The declaration includes up to three descriptors: [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md), [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md), and [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md).

In this example, we create a `--rotation` custom property.

```css
@property --rotation {
  syntax: "<angle>";
  inherits: false;
  initial-value: 45deg;
}
```

### @property descriptors

For the `@property` rule to be valid, it must include both the [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) and [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md) descriptors. The [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md) descriptor is optional.

- `syntax`
  - : The [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) descriptor is a string that describes the allowed value types for the registered custom property. The value of the descriptor may be a data type name, such as `<color>`, `<length>`, or `<number>`, with multipliers (`+`, `#`) and combinators (`|`), or a custom ident. In our example, the `--rotation` property is set to `<angle>`, meaning it can only be assigned an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) value.

- `inherits`
  - : The [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md) descriptor is a [boolean](https://developer.mozilla.org/en-US/docs/Glossary/boolean) value that controls whether the custom property inherits by default: set it to `true` to have it inherit, `false` to not inherit. See [Registering and using custom properties](#registering_and_using_custom_properties) for an example of both values.

- `initial-value`
  - : The `@property` at-rule also accepts the [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md) descriptor. The value defines the starting value for the property. This descriptor is optional only if the value of the `syntax` descriptor is the universal syntax definition (that is, `syntax: "*"`). If the syntax has any other values, it is required and has to be a _computationally independent_ value, meaning the value can't be of a data-type that is dependent on another value, such as values with `%` or `em` units.

If either the `syntax` or `inherits` descriptor is missing, the entire `@property` rule is invalid and ignored. If the `initial-value` descriptor is required but omitted, the entire `@property` rule is invalid and ignored. Unknown descriptors are invalid and ignored, but do not invalidate the `@property` rule.

## Registering and using custom properties

In this example, we will define two custom properties: `--item-size` and `--item-color`. We'll then use these custom properties to define the size (width and height) and background color of the three following items.

```html
<div class="container">
  <div class="item one">Item one</div>
  <div class="item two">Item two</div>
  <div class="item three">Item three</div>
</div>
```

Here we use the CSS `@property` at-rule to define the `--item-size` custom property. We set its initial value to `40%` and limit valid values to [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values only. This means that when this property is used to size an element, the element's size will always be relative to its parent's size. The property is inheritable.

```css
@property --item-size {
  syntax: "<percentage>";
  inherits: true;
  initial-value: 40%;
}
```

You can also use [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) to register properties. JavaScript's [CSS.registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) method is equivalent to the `@property` at-rule. Here we defined our second custom property, `--item-color`, to have an initial value of `aqua`, to accept only [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values, and to not be inherited.

```js
window.CSS.registerProperty({
  name: "--item-color",
  syntax: "<color>",
  inherits: false,
  initialValue: "aqua",
});
```

See the [JavaScript API guide to registering custom properties](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) for more information.

### Using registered custom properties

We can assign new values to registered properties. Here, we set custom property values on the parent container, then set custom property values on the items themselves. The values set on `two` are valid while the values set on `three` are invalid.

```css
.container {
  --item-size: 20%;
  --item-color: orange;
}
.two {
  --item-size: initial;
  --item-color: inherit;
}
.three {
  --item-size: 1000px;
  --item-color: xyz;
}
```

We use the two custom properties as values for the items' [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), and [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) properties:

```css
.item {
  width: var(--item-size);
  height: var(--item-size);
  background-color: var(--item-color);
}
```

```css hidden
.container {
  display: flex;
  height: 200px;
  border: 1px dashed black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API/Registering_properties)

### Inheritance

The `inherits` descriptor controls whether or not the registered CSS custom property inherits by default.

In our example, the size property was set to be inheritable; the color was not. The two custom properties, `--item-size: 20%` and `--item-color: orange;` were set on the `container` parent, overriding the `40%` and `aqua` default values set when these custom properties were defined.

For item one, none of these custom properties were set. Because the `--item-size` is inheritable, the value `20%` set on its parent `container` was inherited and used. The property `--item-color` was not inheritable, so the value `orange` set on the parent was not considered. Instead, the default initial value `aqua` was used.

The `inherits` descriptor is a required descriptor; if it were missing or invalid, the entire `@property` rule would have been invalid and ignored.

### Valid and invalid values

A benefit of registering your custom properties (versus using simple declarations) is that they can be set to be reassigned only to valid values. The `syntax` descriptor defines which values are valid. Any declaration with a value that doesn't meet those constraints will be ignored.

For item two, CSS global keywords were set for both custom properties. The CSS global keyword values — [initial](Web-CSS-Reference-Values-initial--d348bd4396.md), [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [unset](Web-CSS-Reference-Values-unset--e193069961.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), and [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md) — are valid values for all value types and therefore valid no matter the `syntax` descriptor value. The `--item-size` was set to `initial` and therefore used the `initial-value: 40%;` set in the `@property` declaration. The `--item-color` was set to `inherit`, explicitly inheriting the `orange` value from its parent even though the custom property was set to otherwise not be inherited. This is why item two was orange.

For item three, the `--item-size` value was set to `1000px`. While `1000px` is a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value, the `@property` declaration requires the value be a `<percentage>`, so the declaration was not valid and was ignored, meaning the inheritable `20%` set on the parent was used. The `xyz` value was also invalid. As `registerProperty()` set `--item-color` to not be inherited, the default initial value of `aqua` was used and not the parent's `orange` value.

### Animating custom property values

Registered CSS custom properties offer a performance edge because they are treated as typed data rather than strings, providing the browser's rendering engine with a defined syntax and inheritance rules. The browser parses the defined syntax once; when that variable is used elsewhere, the type and internal representation are already known, so it doesn't need to be re-parsed.

Because non-registered custom properties are just strings, the browser cannot [interpolate](../glossary/Glossary-Interpolation--ea50b2bff0.md) them, so it cannot smoothly animate them. Instead, non-registered custom property values are animated discretely. Registered variables can be interpolated and therefore animated; their interpolation calculations are offloaded to the GPU, which is more performant than animations done on the main thread.

See [Animating a custom property value](Web-CSS-Reference-At-rules--property--403931287f.md) for an animation example.

## See also

- [var()](Web-CSS-Reference-Values-var--5d74ca948d.md)
- [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md)
- [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) guide
- [CSS Properties and Values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) module
- [CSS Properties and Values](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) API
- [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module
