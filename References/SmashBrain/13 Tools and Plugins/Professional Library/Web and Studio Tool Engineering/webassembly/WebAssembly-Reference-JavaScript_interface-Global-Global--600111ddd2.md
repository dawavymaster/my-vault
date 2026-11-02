---
title: MDN — WebAssembly.Global() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Global/Global
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e5c80a82912cc20f3923f5f25d543072a1660450a626235c519c77eea42ad54
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — WebAssembly.Global() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Global/Global) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/global/global/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/global/global/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-constructor`
- browser-compat: `webassembly.api.Global.Global`

## Reference text

A **`WebAssembly.Global()`** constructor creates a new `Global` object representing a global variable instance, accessible from both JavaScript and importable/exportable across one or more [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) instances.
This allows dynamic linking of multiple modules.

## Syntax

```js-nolint
new WebAssembly.Global(descriptor, value)
```

### Parameters

- `descriptor`
  - : An object containing two properties:
    - `value`
      - : A string representing the data type of the global. This can be any one of:
        - `i32`: A 32-bit integer.
        - `i64`: A 64-bit integer. (In JavaScript, this is represented as a [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md))
        - `f32`: A 32-bit floating point number.
        - `f64`: A 64-bit floating point number.
        - [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
        - [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
    - `mutable`
      - : A boolean value that determines whether the global is mutable or not. By default, this is `false`.

- `value`
  - : The value the variable contains. This can be any value, as long as its type matches the variable's data type.
    If no value is specified:
    - a typed `0` value is used if `descriptor.value` is `i32`, `i64`, `f32`, or `f64`
    - a reference to `undefined` is used if `descriptor.value` is `externref`
    - `null` is used if `descriptor.value` is `funcref`

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if any of these conditions is met:
    - `descriptor` is not an object.
    - `descriptor.value` is missing or not a valid value type (such as `"v128"`).
    - `value` is specified but cannot be converted to the WebAssembly type named by `descriptor.value`.

## Examples

### Creating a new Global instance

The following example shows a new global instance being created using the `WebAssembly.Global()` constructor.
It is being defined as a mutable `i32` type, with a value of 0.

The value of the global is then changed, first to `42` using the `Global.value` property, and then to 43 using the `incGlobal()` function exported out of the `global.wasm` module (this adds 1 to whatever value is given to it and then returns the new value).

```js
const output = document.getElementById("output");

function assertEq(msg, got, expected) {
  const result =
    got === expected
      ? `SUCCESS! Got: ${got}\n`
      : `FAIL!\nGot: ${got}\nExpected: ${expected}\n`;
  output.innerText += `Testing ${msg}: ${result}`;
}

assertEq("WebAssembly.Global exists", typeof WebAssembly.Global, "function");

const global = new WebAssembly.Global({ value: "i32", mutable: true }, 0);

WebAssembly.instantiateStreaming(fetch("global.wasm"), { js: { global } }).then(
  ({ instance }) => {
    assertEq(
      "getting initial value from wasm",
      instance.exports.getGlobal(),
      0,
    );
    global.value = 42;
    assertEq(
      "getting JS-updated value from wasm",
      instance.exports.getGlobal(),
      42,
    );
    instance.exports.incGlobal();
    assertEq("getting wasm-updated value from JS", global.value, 43);
  },
);
```

> [!NOTE]
> You can see the example [running live on GitHub](https://mdn.github.io/webassembly-examples/js-api-examples/global.html);
> see also the [source code](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/global.html).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Global/Global)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Global/Global)

## See also

- [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) definition
- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
