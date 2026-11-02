---
title: 'MDN — funcref: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd083c26ffe259a29664b423394ffa522aa7e691bc586705d633d3e3f64fa059
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 529
---

# MDN — funcref: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [Array.prototype.map()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly.Instance](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [mul: Wasm numeric instruction](WebAssembly-Reference-Numeric-mul--9211e922c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/funcref/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/funcref/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.funcref`

## Reference text

The **`funcref`** value type references a function defined in Wasm, enabling higher-order functions to be used across the Wasm and JavaScript language boundaries.

[MDN InteractiveExample — Wat Demo: funcref](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref)

```wat interactive-example
(module
  ;; Import forEach() function, which takes an externref and a funcref as params
  (import "js" "forEach" (func $forEach (param externref) (param funcref)))
  ;; Define double() function, which doubles a value, and returns the result
  (func $double (export "double") (param f64) (result f64)
    (f64.mul (local.get 0) (f64.const 2))
  )
  ;; Export doubleArray() function, which takes an externref param, then
  ;; calls the forEach() function, passing it the externref and the double()
  ;; function as params
  (func (export "doubleArray")
    (param $arr externref)
    (call $forEach
      (local.get $arr)
      (ref.func $double)
    )
  )
)
```

```js interactive-example
// Define an array of numbers
const arr = [1, 4, 9, 16, 64];

// Define a forEach function, which runs a callback function on each element of an array
const importObj = {
  js: {
    forEach(array, callback) {
      array.forEach((value) => {
        const result = callback(value);
        console.log(result);
      });
    },
  },
};

// Compile and instantiate the wasm module, importing the importObj namespace
// in the process
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), importObj).then(
  ({ instance }) => {
    // Run the exported doubleArray() function, passing it our array
    instance.exports.doubleArray(arr);
  },
);
```

## Syntax

```wat
;; Define imported function callback parameter
(param funcref)
```

## Description

The `funcref` type is used to create a reference to a function created in Wasm, which can then be passed into a function imported from JavaScript. A typical use of this is to enable Wasm functions to be passed into JavaScript functions as callbacks.

## Examples

### Basic `funcref` usage

In this example, we import a custom JavaScript `map()` function into a Wasm module, which accepts an array and a callback function as parameters. The callback function parameter is given a funcref type, meaning it can then be defined inside Wasm and passed into the JavaScript function.

#### JavaScript

First of all, we grab references to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, which we will output our results into, and an array, which we will later pass into an exported WebAssembly function call.

```html hidden live-sample___basic-usage
<p></p>
```

```js live-sample___basic-usage
const output = document.querySelector("p");
const arr = [1, 4, 9, 16, 64];
```

Next, we create an import object and define a function called `map()` inside it, which takes two parameters, an array and a callback function. Inside, we create a new array (`result`) by passing every value inside the array into the callback function via the built-in JavaScript [`Array.map()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) function. Finally, we set the result as the value of the output element's `textContent`.

```js live-sample___basic-usage
const importObj = {
  js: {
    map(array, callback) {
      const result = array.map((value) => callback(value));
      output.textContent = result;
    },
  },
};
```

The last step in our JavaScript is to compile and instantiate the Wasm module using [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md), importing the `importObj` namespace in the process. When the result is returned, we invoke the Wasm `doubleArray()` function available on the WebAssembly [`Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) object, passing it the `arr` array as a parameter.

```js live-sample___basic-usage
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), importObj).then(
  ({ instance }) => {
    instance.exports.doubleArray(arr);
  },
);
```

#### Wasm

In our Wasm module, we first import the `map()` function from the imported `js` namespace, giving it a reference name of `$map`. The first `param` is given an `externref` type (which represents the array parameter), and the second is given a `funcref` type (which represents the callback parameter).

Next, we define a function called `double()`, which both takes and returns a floating point number parameter. The function body multiplies the parameter by 2, using the [`mul`](WebAssembly-Reference-Numeric-mul--9211e922c5.md) instruction.

Finally, we define the exported `doubleArray()` function. Its has a single defined `param` — `$arr` — with an `externref` type, which makes sense, as we are calling it from JavaScript and providing the value there. Inside, we call the imported `map()` function, passing it the `$arr` `externref` and the `double()` function as its parameters.

```wat live-sample___basic-usage
(module
  (import "js" "map" (func $map (param externref) (param funcref)))
  (func $double (export "double") (param f64) (result f64)
    (f64.mul (local.get 0) (f64.const 2))
  )
  (func (export "doubleArray")
    (param $arr externref)
    (call $map
      (local.get $arr)
      (ref.func $double)
    )
  )
)
```

#### Result

The rendered output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref)

The original array has all its values multiplied by `2`, and the resulting new array is output in our `<p>` element. This makes sense: We call the exported `doubleArray()` function from JavaScript. The Wasm module then handles calling our JavaScript `map()` function, passing it the array and the Wasm-defined `double()` callback function so it can apply the callback to each array value via `Array.map()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/funcref)

## See also

- [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
