---
title: MDN — Using the CSS Typed Object Model
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 519d7741cd77bedbbdaae42cebef8d682b6e8e46ad659b0455ce623982e090f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1487
---

# MDN — Using the CSS Typed Object Model

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) · [CSSMathValue: operator property](Web-API-CSSMathValue-operator--893cc6324a.md) · [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_typed_om_api/guide/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_typed_om_api/guide/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — CSS Typed Object Model API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide)

The **[CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)** exposes CSS values as typed JavaScript objects to allow their performant manipulation.

Converting [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md) value strings into meaningfully-typed JavaScript representations and back (via [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md)) can incur a significant performance overhead.

The CSS Typed OM makes CSS manipulation more logical and performant by providing object features (rather than CSSOM string manipulation), providing access to types, methods, and an object model for CSS values.

This article provides an introduction to all of its main features.

## computedStyleMap()

With the CSS Typed OM API, we can access all the CSS properties and values — including custom properties — that are impacting an element. Let's see how this works by creating our first example, which explores [computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md).

### Getting all the properties and values

#### HTML

We start with some HTML: a paragraph with a link, as well as a definition list to which we will add all the CSS Property / Value pairs.

```html
<p>
  <a href="https://example.com">Link</a>
</p>
<dl id="regurgitation"></dl>
```

#### JavaScript

We add JavaScript to grab our unstyled link and return a definition list of all the default CSS property values impacting the link using `computedStyleMap()`.

```js
// Get the element
const myElement = document.querySelector("a");

// Get the <dl> we'll be populating
const stylesList = document.querySelector("#regurgitation");

// Retrieve all computed styles with computedStyleMap()
const defaultComputedStyles = myElement.computedStyleMap();

// Iterate through the map of all the properties and values, adding a <dt> and <dd> for each
for (const [prop, val] of defaultComputedStyles) {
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

The `computedStyleMap()` method returns a [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) object containing the [`size`](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/size) property, which indicates how many properties are in the map. We iterate through the style map, creating a [`<dt>`](../web-html/Web-HTML-Reference-Elements-dt--1eb71083f2.md) and [`<dd>`](../web-html/Web-HTML-Reference-Elements-dd--411cf2fab6.md) for each property and value respectively.

#### Result

In [browsers that support `computedStyleMap()`](Web-API-Element-computedStyleMap--6c8e23d983.md), you'll see a list of all the CSS properties and values. In other browsers, you'll just see a link.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide)

Did you realize how many default CSS properties a link had? Update the first `document.querySelector` call to select the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) rather than the [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md). You'll notice a difference in the [margin-top](../web-css/Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) and [margin-bottom](../web-css/Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md) default computed values.

### .get() method / custom properties

Let's update our example to only retrieve a few properties and values. Let's start by adding some CSS to our example, including a custom property and an inheritable property:

```css
p {
  font-weight: bold;
}

a {
  --color: red;
  color: var(--color);
}
```

Instead of getting _all_ the properties, we create an array of properties of interest and use the [StylePropertyMapReadOnly.get()](Web-API-StylePropertyMapReadOnly-get--679165a657.md) method to get each of their values:

```html hidden
<p>
  <a href="https://example.com">Link</a>
</p>
<dl id="regurgitation"></dl>
```

```js
// Get the element
const myElement = document.querySelector("a");

// Get the <dl> we'll be populating
const stylesList = document.querySelector("#regurgitation");

// Retrieve all computed styles with computedStyleMap()
const allComputedStyles = myElement.computedStyleMap();

// Array of properties we're interested in
const ofInterest = ["font-weight", "border-left-color", "color", "--color"];

// iterate through our properties of interest
for (const value of ofInterest) {
  // Properties
  const cssProperty = document.createElement("dt");
  cssProperty.appendChild(document.createTextNode(value));
  stylesList.appendChild(cssProperty);

  // Values
  const cssValue = document.createElement("dd");
  cssValue.appendChild(document.createTextNode(allComputedStyles.get(value)));
  stylesList.appendChild(cssValue);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide)

We included [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color) to demonstrate that, had we included all the properties, every value that defaults to [`currentColor`](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) (including [caret-color](../web-css/Web-CSS-Reference-Properties-caret-color--ec352452fe.md), [outline-color](../web-css/Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-decoration-color](../web-css/Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [column-rule-color](../web-css/Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md), etc.) would return `rgb(255 0 0)`. The link has inherited `font-weight: bold;` from the paragraph's styles, listing it as `font-weight: 700`. Custom properties, like our `--color: red`, are properties. As such, they are accessible via `get()`.

You'll note that custom properties retain the value as written in the stylesheet, whereas computed styles will be listed as the computed value — [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) was listed as an [`rgb()`](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) value and the [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) returned was `700` even though we use a [named color](../web-css/Web-CSS-Reference-Values-named-color--b3c5a26326.md) and the `bold` keyword.

### CSSUnitValue and CSSKeywordValue

The power of the CSS Typed OM is that values are separate from units; parsing and concatenating string values may become a thing of the past. Every CSS property in a style map has a value. If the value is a keyword, the object returned is a [`CSSKeywordValue`](Web-API-CSSKeywordValue--bfc7ba42ad.md). If the value is numeric, a [`CSSUnitValue`](Web-API-CSSUnitValue--933ef64299.md) is returned.

`CSSKeywordValue` is a class that defines keywords like `inherit`, `initial`, `unset`, and other strings you don't quote, such as `auto` and `grid`. This subclass gives you a `value` property via [cssKeywordValue.value](https://developer.mozilla.org/en-US/docs/Web/API/cssKeywordValue/value).

`CSSUnitValue` is returned if the value is a unit type. It is a class that defines numbers with units of measurement like `20px`, `40%`, `200ms`, or `7`. It is returned with two properties: a `value` and a `unit`. With this type we can access the numeric value — [cssUnitValue.value](https://developer.mozilla.org/en-US/docs/Web/API/cssUnitValue/value) — and its unit — [cssUnitValue.unit](https://developer.mozilla.org/en-US/docs/Web/API/cssUnitValue/unit).

Let's write a plain paragraph, apply no styles, and inspect a few of its CSS properties by returning a table with the unit and value:

```html
<p>
  This is a paragraph with some content. Open up this example in the playground,
  and change some features. Try adding some CSS, such as a width for this
  paragraph, or adding a CSS property to the ofInterest array.
</p>
<table id="regurgitation">
  <thead>
    <tr>
      <th>Property</th>
      <th>Value</th>
      <th>Unit</th>
    </tr>
  </thead>
</table>
```

For each property of interest, we list the name of the property, use `.get(propertyName).value` to return the value, and, if the object returned by the `get()` is a `CSSUnitValue`, list the unit type we retrieve with `.get(propertyName).unit`.

```js
// Get the element we're inspecting
const myElement = document.querySelector("p");

// Get the table we'll be populating
const stylesTable = document.querySelector("#regurgitation");

// Retrieve all computed styles with computedStyleMap()
const allComputedStyles = myElement.computedStyleMap();

// Array of properties we're interested in
const ofInterest = [
  "padding-top",
  "margin-bottom",
  "font-size",
  "font-stretch",
  "transition-duration",
  "animation-iteration-count",
  "width",
  "height",
];

// Iterate through our properties of interest
for (const value of ofInterest) {
  // Create a row
  const row = document.createElement("tr");

  // Add the name of the property
  const cssProperty = document.createElement("td");
  cssProperty.appendChild(document.createTextNode(value));
  row.appendChild(cssProperty);

  // Add the unitless value
  const cssValue = document.createElement("td");

  // Shrink long floats to 1 decimal point
  let propVal = allComputedStyles.get(value).value;
  propVal = propVal % 1 ? propVal.toFixed(1) : propVal;
  cssValue.appendChild(document.createTextNode(propVal));
  row.appendChild(cssValue);

  // Add the type of unit
  const cssUnit = document.createElement("td");
  cssUnit.appendChild(
    document.createTextNode(allComputedStyles.get(value).unit),
  );
  row.appendChild(cssUnit);

  // Add the row to the table
  stylesTable.appendChild(row);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide)

For those of you using a non-supporting browser, the above output should look something like this:

| Property                                 | Value | Unit        |
| ---------------------------------------- | ----- | ----------- |
| [padding-top](../web-css/Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md)               | 0     | `px`        |
| [margin-bottom](../web-css/Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)             | 16    | `px`        |
| [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)                 | 16    | `px`        |
| [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch)              | 100   | `percent`   |
| [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md)       | 0     | `s`         |
| [animation-iteration-count](../web-css/Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md) | 1     | _number_    |
| [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md)                     | auto  | _undefined_ |
| [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md)                    | auto  | _undefined_ |

You'll note the [&lt;length&gt;](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) unit returned is `px`, the [&lt;percentage&gt;](../web-css/Web-CSS-Reference-Values-percentage--0da59b43b6.md) unit returned is `percent`, the [&lt;time&gt;](../web-css/Web-CSS-Reference-Values-time--1949f1bf15.md) unit is `s` for 'seconds', and the unitless [&lt;number&gt;](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) unit is `number`.

We didn't declare a [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) or a [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) for the paragraph, both of which default to `auto` and therefore return a [`CSSKeywordValue`](Web-API-CSSKeywordValue--bfc7ba42ad.md) instead of a [`CSSUnitValue`](Web-API-CSSUnitValue--933ef64299.md). `CSSKeywordValue`s do not have a unit property, so in these cases our `get().unit` returns `undefined`.

Had the `width` or `height` been defined in a `<length>` or `<percent>`, the [`CSSUnitValue`](Web-API-CSSUnitValue--933ef64299.md) unit would have been `px` or `percent` respectively.

There are other types available:

- An [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) will return a [CSSImageValue](Web-API-CSSImageValue--1c55720565.md).
- A [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) would return a [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue).
- A [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) returns a `CSSTransformValue`.
- A [custom property](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md) returns a [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md).

You can use a `CSSUnitValue` or `CSSKeywordValue` to create other objects.

## CSSStyleValue

The `CSSStyleValue` interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) is the base class of all CSS values accessible through the Typed OM API, including [CSSImageValue](Web-API-CSSImageValue--1c55720565.md), [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md), [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md), [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue), [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md), and [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md).

It has two methods:

- [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md)
- [CSSStyleValue.parseAll()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parseAll_static)

As noted above, `StylePropertyMapReadOnly.get('--customProperty')` returns a [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md). We can parse `CSSUnparsedValue` object instances with the inherited [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md) and [CSSStyleValue.parseAll()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parseAll_static) methods.

Let's examine a CSS example with several custom properties, transforms, `calc()`s, and other features. We'll take a look at what their types are by employing short JavaScript snippets outputting to [console.log()](Web-API-console-log_static--e8f16ac90e.md):

```css
:root {
  --main-color: hsl(198 43% 42%);
  --black: hsl(0 0% 16%);
  --white: hsl(0 0% 97%);
  --unit: 1.2rem;
}

button {
  --main-color: hsl(198 100% 66%);
  display: inline-block;
  padding: var(--unit) calc(var(--unit) * 2);
  width: calc(30% + 20px);
  background: no-repeat 5% center url("magic-wand.png") var(--main-color);
  border: 4px solid var(--main-color);
  border-radius: 2px;
  font-size: calc(var(--unit) * 2);
  color: var(--white);
  cursor: pointer;
  transform: scale(0.95);
}
```

Let's add the class to a button (a button which does nothing).

```html
<button>Styled Button</button>
```

```html hidden
<p>
  There is nothing to see here. Please open your browser console to see the
  output!
</p>
```

We grab our `StylePropertyMapReadOnly` with the following JavaScript:

```js
const allComputedStyles = document.querySelector("button").computedStyleMap();
```

The following examples reference `allComputedStyles`:

### CSSUnparsedValue

The [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) represents [custom properties](../web-css/Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md):

```js
// CSSUnparsedValue
const unit = allComputedStyles.get("--unit");

console.log(unit); // CSSUnparsedValue {0: " 1.2rem", length: 1}
console.log(unit[0]); // " 1.2rem"
```

When we invoke `get()`, a custom property of type `CSSUnparsedValue` is returned. Note the space before the `1.2rem`. To get a unit and value, we need a `CSSUnitValue`, which we can retrieve using the `CSSStyleValue.parse()` method on the `CSSUnparsedValue`.

```js
const parsedUnit = CSSNumericValue.parse(unit);
console.log(parsedUnit); // CSSUnitValue {value: 1.2, unit: "rem"}
console.log(parsedUnit.unit); // "rem"
console.log(parsedUnit.value); // 1.2
```

### CSSMathSum

Although the [`<button>`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is an inline element by default, we've added [`display: inline-block;`](../web-css/Web-CSS-Guides-Display--e14f15843d.md) to enable sizing. In our CSS we have `width: calc(30% + 20px);`, which is a [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) function to define the width.

When we `get()` the `width`, we get a [`CSSMathSum`](Web-API-CSSMathSum--a00f97c593.md) returned. [CSSMathSum.values](https://developer.mozilla.org/en-US/docs/Web/API/CSSMathSum/values) is a [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md) with 2 `CSSUnitValues`.

The value of [CSSMathValue.operator](Web-API-CSSMathValue-operator--893cc6324a.md) is `sum`:

```js
const btnWidth = allComputedStyles.get("width");

console.log(btnWidth); // CSSMathSum
console.log(btnWidth.values); // CSSNumericArray {0: CSSUnitValue, 1: CSSUnitValue, length: 2}
console.log(btnWidth.operator); // 'sum'
```

### CSSTransformValue with CSSScale

The [`display: inline-block;`](../web-css/Web-CSS-Guides-Display--e14f15843d.md) also enables transforming. In our CSS we have `transform: scale(0.95);`, which is a [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) function.

```js
const transform = allComputedStyles.get("transform");

console.log(transform); // CSSTransformValue {0: CSSScale, 1: CSSTranslate, length: 2, is2D: true}
console.log(transform.length); // 1
console.log(transform[0]); // CSSScale {x: CSSUnitValue, y: CSSUnitValue, z: CSSUnitValue, is2D: true}
console.log(transform[0].x); // CSSUnitValue {value: 0.95, unit: "number"}
console.log(transform[0].y); // CSSUnitValue {value: 0.95, unit: "number"}
console.log(transform[0].z); // CSSUnitValue {value: 1, unit: "number"}
console.log(transform.is2D); // true
```

When we `get()` the `transform` property, we get a [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md). We can query the length (or number) of transform functions with the `length` property.

Seen as we have a length of `1`, which represents a single transform function, we log the first object and get a `CSSScale` object. We get `CSSUnitValues` when we query the `x`, `y`, and `z` scaling. The readonly `CSSScale.is2D` property is `true` in this scenario.

Had we added `translate()`, `skew()`, and `rotate()` transform functions, the length would have been `4`, each with their own `x`, `y`, `z` values, and each with an `.is2D` property. For example, had we included `transform: translate3d(1px, 1px, 3px)`, the `.get('transform')` would have returned a `CSSTranslate` with `CSSUnitValues` for `x`, `y`, and `z`, and the readonly `.is2D` property would have been `false`.

### CSSImageValue

Our button has one background image: a magic wand.

```js
const bgImage = allComputedStyles.get("background-image");

console.log(bgImage); // CSSImageValue
console.log(bgImage.toString()); // url("magic-wand.png")
```

When we `get()` the `'background-image'`, a [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) is returned. While we used the CSS [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand property, the inherited [Object.prototype.toString()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) method, shows we returned only the image, `'url("magic-wand.png")'`.

Notice that the value returned is the absolute path to the image — this is returned even if the original `url()` value was relative. Had the background image been a gradient or multiple background images, `.get('background-image')` would have returned a `CSSStyleValue`. The `CSSImageValue` is returned only if there is a single image, and only if that single image declaration is a URL.

Finally, we put all this together in one live sample. Remember to use your browser's console to inspect the output.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API/Guide)

## Summary

This should get you started with understanding the CSS Typed OM. Take a look at all the [CSS Typed OM](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) interfaces to learn more.

## See also

- [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)
