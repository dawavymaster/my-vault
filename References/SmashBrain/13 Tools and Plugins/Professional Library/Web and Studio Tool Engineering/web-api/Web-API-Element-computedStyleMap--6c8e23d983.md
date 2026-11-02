---
title: 'MDN — Element: computedStyleMap() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2da6930a4bf0cae8256a4e167fe1da56819b7a0853034e249a5cce3f88e8fff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 411
---

# MDN — Element: computedStyleMap() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Element](Web-API-Element--269bf6482f.md) · [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) · [Window: getComputedStyle() method](Web-API-Window-getComputedStyle--102473702f.md) · [CSS property value processing](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/computedstylemap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/computedstylemap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.computedStyleMap`

## Reference text

The **`computedStyleMap()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns a [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) interface which provides a read-only representation of a CSS declaration block that is an alternative to [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md).

## Syntax

```js-nolint
computedStyleMap()
```

### Parameters

None.

### Return value

A [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) object.

Unlike [Window.getComputedStyle](Web-API-Window-getComputedStyle--102473702f.md), the return value contains [computed values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), not [resolved values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).
For most properties, they are the same, except a few layout-related properties, where the resolved value is the [used value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) instead of the computed value.
See the [comparison with `getComputedStyle()`](#comparison_with_getcomputedstyle) example for details.

## Examples

### Getting default styles

We start with some simple HTML: a paragraph with a link, and a definition list to which we will add all the CSS Property / Value pairs.

```html
<p>
  <a href="https://example.com">Link</a>
</p>
<dl id="regurgitation"></dl>
```

We add a little bit of CSS

```css
a {
  --color: red;
  color: var(--color);
}
```

We add JavaScript to grab our link and return a definition list of all the CSS property values using `computedStyleMap()`.

```js
// get the element
const myElement = document.querySelector("a");

// get the <dl> we'll be populating
const stylesList = document.querySelector("#regurgitation");

// Retrieve all computed styles with computedStyleMap()
const allComputedStyles = myElement.computedStyleMap();

// iterate through the map of all the properties and values, adding a <dt> and <dd> for each
for (const [prop, val] of allComputedStyles) {
  // properties
  const cssProperty = document.createElement("dt");
  cssProperty.appendChild(document.createTextNode(prop));
  stylesList.appendChild(cssProperty);

  // values
  const cssValue = document.createElement("dd");
  cssValue.appendChild(document.createTextNode(val));
  stylesList.appendChild(cssValue);
}
```

In [browsers that support `computedStyleMap()`](#browser_compatibility), you'll see a list of all the CSS properties and values.
In other browsers you'll just see a link.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap)

Did you realize how many default CSS properties a link had? Update the `document.querySelector("a")` to `document.querySelector("p")`, and you'll notice a difference in the `margin-top` and `margin-bottom` default computed values.

### Comparison with getComputedStyle()

[Window.getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md) returns [resolved values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md), while `computedStyleMap()` returns [computed values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).
These are usually the same, but for some properties, the resolved value is the [used value](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) instead of the computed value.
For example, percentage values for widths are resolved to pixel values _post-layout_, so the used values are in pixels, while the computed values are still in percentages.

Note that the way we present it makes the two APIs seem more similar than they are. `computedStyleMap()` contains [CSS Typed OM](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) objects, while `getComputedStyle()` contains strings.
The former presents the same information in a more structured and processable way.

In this example, the `width` property is specified as a percentage, so the computed value is given as a percentage, but the resolved value is given in pixels.
The `height` is always in pixels. The `background-color` is a named color, but it is computed to an RGB value.

```html
<div class="container">
  <div class="item"></div>
</div>
<pre id="result"></pre>
```

```css
.container {
  width: 200px;
  height: 200px;
}

.item {
  width: 50%;
  height: 100px;
  background-color: tomato;
}
```

```js
const item = document.querySelector(".item");
const result = document.querySelector("#result");
const resolvedValues = getComputedStyle(item);
const computedValues = item.computedStyleMap();

result.textContent = `resolvedValues.width = ${resolvedValues.width}
computedValues.get("width") = ${computedValues.get("width")}

resolvedValues.height = ${resolvedValues.height}
computedValues.get("height") = ${computedValues.get("height")}

resolvedValues.backgroundColor = ${resolvedValues.backgroundColor}
computedValues.get("background-color") = ${computedValues.get(
  "background-color",
)}`;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/computedStyleMap)

## See also

- [Window.getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md)
