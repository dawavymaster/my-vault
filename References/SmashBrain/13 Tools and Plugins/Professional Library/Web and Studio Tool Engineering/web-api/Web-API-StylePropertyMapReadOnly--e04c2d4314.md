---
title: MDN — StylePropertyMapReadOnly
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55e597529db56ef9654fbdf1b3506e2571ed6fe15a2033ea48c448116473177c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — StylePropertyMapReadOnly

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Element: computedStyleMap() method](Web-API-Element-computedStyleMap--6c8e23d983.md) · [StylePropertyMapReadOnly: get() method](Web-API-StylePropertyMapReadOnly-get--679165a657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymapreadonly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymapreadonly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.StylePropertyMapReadOnly`

## Reference text

*[worker availability: see upstream page]*

The **`StylePropertyMapReadOnly`** interface of the [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) provides a read-only representation of a CSS declaration block that is an alternative to [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md).
Retrieve an instance of this interface using [Element.computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md).

## Instance properties

- [StylePropertyMapReadOnly.size](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/size) *[read-only]*
  - : Returns an unsigned integer containing the size of the `StylePropertyMapReadOnly` object.

## Instance methods

- [StylePropertyMapReadOnly.entries()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/entries)
  - : Returns an array of a given object's own enumerable property `[key, value]` pairs, in the same order as that provided by a [for...in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///in) loop (the difference being that a for-in loop enumerates properties in the prototype chain as well).
- [StylePropertyMapReadOnly.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/forEach)
  - : Executes a provided function once for each element of `StylePropertyMapReadOnly`.
- [StylePropertyMapReadOnly.get()](Web-API-StylePropertyMapReadOnly-get--679165a657.md)
  - : Returns the value of the specified property.
- [StylePropertyMapReadOnly.getAll()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/getAll)
  - : Returns an array of [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) objects containing the values for the provided property.
- [StylePropertyMapReadOnly.has()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/has)
  - : Indicates whether the specified property is in the `StylePropertyMapReadOnly` object.
- [StylePropertyMapReadOnly.keys()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/keys)
  - : Returns a new _array iterator_ containing the keys for each item in `StylePropertyMapReadOnly`.
- [StylePropertyMapReadOnly.values()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/values)
  - : Returns a new _array iterator_ containing the values for each index in the `StylePropertyMapReadOnly` object.

## Examples

### Basic usage

We have to have an element to observe:

```html
<p>
  This is a paragraph with some text. We can add some CSS, or not. The style map
  will include all the default and inherited CSS property values.
</p>
<dl id="output"></dl>
```

We add a touch of CSS with a custom property to better demonstrate the output:

```css
p {
  --some-variable: 1.6em;
  --some-other-variable: translateX(33vw);
  --another-variable: 42;
  line-height: var(--some-variable);
}
```

We add JavaScript to grab our paragraph and return a definition list of all the default CSS property values using [Element.computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md).

```js
// get the element
const myElement = document.querySelector("p");

// get the <dl> we'll be populating
const stylesList = document.querySelector("#output");

// Retrieve all computed styles with computedStyleMap()
const stylePropertyMap = myElement.computedStyleMap();

// iterate through the map of all the properties and values, adding a <dt> and <dd> for each
for (const [prop, val] of stylePropertyMap) {
  // properties
  const cssProperty = document.createElement("dt");
  cssProperty.innerText = prop;
  stylesList.appendChild(cssProperty);

  // values
  const cssValue = document.createElement("dd");
  cssValue.innerText = val;
  stylesList.appendChild(cssValue);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly)
