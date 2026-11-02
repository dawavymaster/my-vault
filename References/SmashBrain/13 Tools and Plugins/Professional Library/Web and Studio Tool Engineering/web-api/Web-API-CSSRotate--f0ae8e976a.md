---
title: MDN — CSSRotate
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b33daf5248790990e9dbab8d1cfb95e1e9672c4e1577e9c4db49b9b8348bb4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 401
---

# MDN — CSSRotate

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRotate: CSSRotate() constructor](Web-API-CSSRotate-CSSRotate--ec68df851e.md) · [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md) · [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrotate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrotate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSRotate`

## Reference text

*[worker availability: see upstream page]*

The **`CSSRotate`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents the value of a rotation function in the [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property in CSS.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate)

## Constructor

- [CSSRotate()](Web-API-CSSRotate-CSSRotate--ec68df851e.md)
  - : Creates a new `CSSRotate` object.

## Instance properties

_Also inherits properties from its parent interface, [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)._

- [angle](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/angle)
  - : Represents the angle of rotation.
- [x](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/x)
  - : Represents the x-coordinate of the rotation axis vector.
- [y](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/y)
  - : Represents the y-coordinate of the rotation axis vector.
- [z](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate/z)
  - : Represents the z-coordinate of the rotation axis vector.

## Instance methods

_Also inherits methods from its parent interface, [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)._

## Description

The **`CSSRotate`** interface is used to represent rotation functions in a list of [transform-function](../web-css/Web-CSS-Reference-Values-transform-function--b633cc70ef.md)s defined for a CSS [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property.
This includes rotations declared with: [rotate()](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md), [rotate3d()](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md), [rotateX()](../web-css/Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md), [rotateY()](../web-css/Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md), or [rotateZ()](../web-css/Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md).

The list itself is represented by a [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) object that can be iterated to get the objects representing each of the functions (and may include objects representing other transforms).

A rotation is defined by an axis vector (`x`, `y`, `z`) and an `angle` of rotation around that axis.
The 2-argument constructor form is shorthand for a rotation around the z-axis: it sets the axis to `(0, 0, 1)`, which is why a 2D CSS [rotate()](../web-css/Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) is equivalent to `rotate3d(0, 0, 1, angle)`.
The 4-argument form lets you specify any axis, for an arbitrary 3D rotation.

## Examples

### Basic usage

This example constructs a `CSSRotate` and logs its structure and properties.

```js
const rotate = new CSSRotate(CSS.deg(45));

console.log(rotate); // CSSRotate {x: CSSUnitValue, y: CSSUnitValue, z: CSSUnitValue, angle: CSSUnitValue, is2D: true}
console.log(rotate.angle.value, rotate.angle.unit); // 45 "deg"
console.log(rotate.x.value, rotate.y.value, rotate.z.value); // 0 0 1
console.log(rotate.toString()); // "rotate(45deg)"
```

### Incrementing a rotation

This example demonstrates how `CSSRotate` might be used.

Note that there is hidden logging code that isn't relevant to the example.

#### HTML

First we define the elements for the box to rotate, and the button we use to rotate it.

```html
<div id="increment-box"></div>
<button id="increment-button">Rotate 15°</button>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

The CSS for the box we will rotate is shown below.
Note that the box is initially rotated by 15 degrees.

```css
#increment-box {
  width: 100px;
  height: 100px;
  margin-bottom: 1rem;
  background-color: #6666dd;
  transform: rotate(15deg);
  transition: transform 0.3s ease;
}
```

```css hidden
#log {
  height: 80px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The code first gets a handle to the box we're rotating, then uses [computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md) to get and log the initial transform angle.

```js
const incrementBox = document.getElementById("increment-box");

let angle = incrementBox.computedStyleMap().get("transform")[0].angle.value;
log(`initial angle: ${angle}deg`);
```

Then we get the button and add a handler to rotate it 15 degrees each time the button is clicked.
Note that we use `CSSRotate` to define the rotation, add it to a [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md), and then set that as the style for the box.

```js
const incrementButton = document.getElementById("increment-button");
incrementButton.addEventListener("click", () => {
  angle = (angle + 15) % 360;
  const rotate = new CSSRotate(CSS.deg(angle));

  incrementBox.attributeStyleMap.set(
    "transform",
    new CSSTransformValue([rotate]),
  );
  log(`angle: ${angle}deg`);
});
```

#### Result

This example starts with a box already rotated `15deg` in CSS.
Click the button to rotate it.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRotate)

## See also

- [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [CSSTranslate](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate)
- [CSSScale](https://developer.mozilla.org/en-US/docs/Web/API/CSSScale)
- [CSSSkew](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkew)
- [CSSSkewX](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewX)
- [CSSSkewY](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewY)
- [CSSPerspective](https://developer.mozilla.org/en-US/docs/Web/API/CSSPerspective)
- [CSSMatrixComponent](https://developer.mozilla.org/en-US/docs/Web/API/CSSMatrixComponent)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
