---
title: MDN — CSS custom properties for cascading variables
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b46d804072d7d79dabab1b9208c3c04c5a65d6112d7a9a3f50515736bc627a98
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 387
---

# MDN — CSS custom properties for cascading variables

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSSStyleDeclaration: getPropertyValue() method](../web-api/Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [CSS properties and values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) · [CSS error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascading_variables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cascading_variables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-variables/`

## Reference text

The **CSS custom properties for cascading variables** module adds support for cascading variables in CSS properties and lets you create custom properties to define these variables along with the mechanisms to use custom properties as the values for other CSS properties.

When working with CSS, you often end up reusing common project-specific values such as widths that work well with your layout, or a set of colors for your color scheme.
One way of managing repetition in stylesheets is to define a value once and use it many times in other places.
Custom properties let you create and define custom variables that can be reused, simplifying complex or repetitive rules and making them easier to read and maintain.
For example, `--dark-grey-text` and `--dark-background` are easier to understand than hexadecimal colors such as `#323831`, and the context of how you use them is more obvious, too.

## Custom properties in action

To see how custom properties can be used, move the input slider left to right.

```html hidden
<div class="container">
  <div id="color-1">--hue</div>
  <div id="color-2">--hue + 10</div>
  <div id="color-3">--hue + 20</div>
  <div id="color-4">--hue + 30</div>
  <div id="color-5">--hue + 40</div>
  <div id="color-6">--hue + 50</div>
  <div id="color-7">--hue + 60</div>
  <div id="color-8">--hue + 70</div>
</div>
<input type="range" min="0" max="360" value="0" step="0.1" id="hue" />
```

```js hidden
const hue = document.querySelector("#hue");

const updateHue = () => {
  document.documentElement.style.setProperty("--hue", hue.value);
};

hue.addEventListener("input", updateHue);
```

```css hidden
.container {
  display: grid;
  font-family: sans-serif;
  color: white;
  gap: 0.5rem;
  grid-template-columns: repeat(4, 1fr);
  margin-bottom: 1rem;
}
.container div {
  border-radius: 0.5rem;
  padding: 1rem;
}

input {
  width: 100%;
  margin: 0;
}

:root {
  --hue: 0;
}

#color-1 {
  background-color: hsl(var(--hue) 50% 50%);
}
#color-2 {
  background-color: hsl(calc(var(--hue) + 10) 50% 50%);
}
#color-3 {
  background-color: hsl(calc(var(--hue) + 20) 50% 50%);
}
#color-4 {
  background-color: hsl(calc(var(--hue) + 30) 50% 50%);
}
#color-5 {
  background-color: hsl(calc(var(--hue) + 40) 50% 50%);
}
#color-6 {
  background-color: hsl(calc(var(--hue) + 50) 50% 50%);
}
#color-7 {
  background-color: hsl(calc(var(--hue) + 60) 50% 50%);
}
#color-8 {
  background-color: hsl(calc(var(--hue) + 70) 50% 50%);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables)

In these color swatches, the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is set using the [hsl()](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) function as `hsl(var(--hue) 50% 50%)`.
Each color swatch increments the [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) value by 10 degrees like `calc(var(--hue) + 10)`, `calc(var(--hue) + 20)` etc.
As the slider's value changes from 0 up to 360, the value of the `--hue` [custom property](Web-CSS-Reference-Properties--bc5a3da729.md) is updated using [calc](Web-CSS-Reference-Values-calc--245cca13e0.md), and the background color of each box inside the grid is updated, also.

## Reference

### Properties

- [--*](Web-CSS-Reference-Properties--bc5a3da729.md)

### Functions

- [var](Web-CSS-Reference-Values-var--5d74ca948d.md)

## Guides

- [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md)
  - : Explains how to use custom properties in CSS and JavaScript, with hints on handling undefined and invalid values, fallbacks, and inheritance.

- [Invalid custom properties](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
  - : Explains how browsers handle property values when a custom property's value is an invalid data type for that property.

## Related concepts

- [CSS Properties and Values API](Web-CSS-Guides-Properties_and_values_API--cd3a013a72.md) module
  - [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule
  - [`CSS.registerProperty()`](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) method

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables)

## See also

- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
- [CSS `env()`](Web-CSS-Reference-Values-env--659414c4d2.md) function
- [CSS `calc()`](Web-CSS-Reference-Values-calc--245cca13e0.md) function
- [`getPropertyValue()`](../web-api/Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) method
