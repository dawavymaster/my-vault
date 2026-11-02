---
title: MDN — `@property` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0645b2eb83fb305929b4e0e13b7191bccc4c39b2f0e50384a06598168d56e4a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 690
---

# MDN — `@property` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [Houdini APIs](../web-api/Web-API-Houdini_APIs--160601f317.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@property/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.property`

## Reference text

The **`@property`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) is used to explicitly define [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking and constraining, setting default values, and defining whether a custom property can inherit values or not.

> [!NOTE]
> The JavaScript [registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) method is equivalent to the `@property` at-rule.

## Syntax

```css
@property --canBeAnything {
  syntax: "*";
  inherits: true;
}

@property --rotation {
  syntax: "<angle>";
  inherits: false;
  initial-value: 45deg;
}

@property --defaultSize {
  syntax: "<length> | <percentage>";
  inherits: true;
  initial-value: 200px;
}
```

The custom property name is a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) that starts with `--` and is followed by a valid, user-defined identifier. It is case-sensitive.

### Descriptors

- [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md)
  - : A string that describes the allowed value types for the registered custom property.
- [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md)
  - : A boolean value that controls whether the custom property registration specified by `@property` inherits by default.
- [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md)
  - : A value that sets the starting value for the property.

## Description

The `@property` at-rule is part of the [CSS Houdini](../web-api/Web-API-Houdini_APIs--160601f317.md) set of APIs. It allows developers to explicitly define [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking and constraining, setting default values, and defining whether a custom property can inherit values or not.

The `@property` rule enables custom property registration directly inside stylesheets without requiring any JavaScript. Valid `@property` rules produce registered custom properties, producing the same effect as calling [registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) with equivalent parameters.

The following conditions must be met for the `@property` rule to be valid:

- The `@property` rule must include both the [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) and [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md) descriptors.
  If either is missing, the entire `@property` rule is invalid and ignored.
- The `syntax` may be a data type name (such as `<color>`, `<length>`, or `<number>`, etc.), with multipliers (`+` to accept a space-separated list, or `#` to accept a comma-separated list) and combinators (`|` to accept one data type or another), a custom ident, or the universal syntax definition (`*`), meaning the syntax can be any valid token stream. The value is a [string](Web-CSS-Reference-Values-string--e0166458c2.md). As such, it must be in quotes.
- The [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md) descriptor is optional if the value of the `syntax` descriptor is the universal syntax definition (`syntax: "*"`).
  If the `initial-value` descriptor is required but omitted, the entire `@property` rule is invalid and ignored.
- If the value of the `syntax` descriptor is not the universal syntax definition, the [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md) descriptor has to be a [computationally independent](https://drafts.css-houdini.org/css-properties-values-api-1/#computationally-independent) value.
  This means the value can be converted into a computed value without depending on other values, except for "global" definitions independent of CSS.
  For example, `10px` is computationally independent—it doesn't change when converted to a computed value. `2in` is also valid, because `1in` is always equivalent to `96px`. However, `3em` is not valid, because the value of an `em` is dependent on the parent's [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md).
- Unknown descriptors are invalid and ignored, but do not invalidate the `@property` rule.

If multiple valid `@property` rules are defined using the same name, the last one in stylesheet order "wins". If custom properties are registered with the same name using `@property` in CSS and `CSS.registerProperty()` in JavaScript, the JavaScript registration wins.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)

## Examples

### Basic example

In this example, we use the `@property` at-rule to declare two custom properties, and then use those properties in our style declarations.

#### HTML

```html
<p>Hello world!</p>
```

#### CSS

```css
@property --myColor {
  syntax: "<color>";
  inherits: true;
  initial-value: rebeccapurple;
}

@property --myWidth {
  syntax: "<length> | <percentage>";
  inherits: true;
  initial-value: 200px;
}

p {
  background-color: var(--myColor);
  width: var(--myWidth);
  color: white;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)

The paragraph should be `200px` wide, with a purple background and white text.

### Animating a custom property value

In this example, we define a custom property called `--progress` using `@property`: this accepts [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values and has an initial value of `25%`. We use `--progress` to define the position value of the color stops in a [gradient/linear-gradient](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md), specifying where a green color stops, and black starts. We then animate the value of `--progress` to `100%` over 2.5 seconds, giving the effect of animating a progress bar.

#### HTML

```html
<div class="bar"></div>
```

#### CSS

```css
@property --progress {
  syntax: "<percentage>";
  inherits: false;
  initial-value: 25%;
}

.bar {
  display: inline-block;
  --progress: 25%;
  width: 100%;
  height: 5px;
  background: linear-gradient(
    to right,
    #00d230 var(--progress),
    black var(--progress)
  );
  animation: progressAnimation 2.5s ease infinite;
}

@keyframes progressAnimation {
  to {
    --progress: 100%;
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)

## See also

- [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
- [Custom properties (`--*`)](Web-CSS-Reference-Properties--bc5a3da729.md)
- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
- [CSS Properties and Values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) module
- [CSS Properties and Values](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) API documentation
- [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) guide
- [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module
