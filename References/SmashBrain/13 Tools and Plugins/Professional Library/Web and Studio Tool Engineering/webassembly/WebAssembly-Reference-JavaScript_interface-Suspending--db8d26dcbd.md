---
title: MDN — WebAssembly.Suspending
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c35031216cfdd73c2bade3a9fb9002a4e4884d2bcf287573a232599f68c35cb5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 612
---

# MDN — WebAssembly.Suspending

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: setTimeout() method](../web-api/Web-API-Window-setTimeout--cb825d9220.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/suspending/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/suspending/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Suspending`

## Reference text

The **`WebAssembly.Suspending`** object represents a suspending function — an asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) JavaScript function that, when imported into a Wasm module and called from inside, will result in execution being suspended until the promise resolves.

> [!NOTE]
> The only purpose of `WebAssembly.Suspending` is to mark which imported functions are suspending functions when passing them into a Wasm module imports object.

## Constructor

- [`WebAssembly.Suspending()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending/Suspending)
  - : Creates a new `Suspending` object instance.

## Description

The `Suspending` interface — along with its counterpart [`WebAssembly.promising()`](WebAssembly-Reference-JavaScript_interface-promising_static--7cc5ea0c8b.md) method — enables WebAssembly modules to interact with asynchronous JavaScript host functions.

To use this functionality, you first need to wrap `Promise`-based functions inside a `WebAssembly.Suspending()` constructor call when importing them:

```js
function someAsyncFunction() {
  return fetch("https://example.com").then((result) => {
    // ...
  });
}

const importObj = {
  someAsyncFunction: new WebAssembly.Suspending(someAsyncFunction),
};
```

This creates a suspending function. No changes are necessary to use it inside the Wasm module: when it is called, execution is suspended until the `Promise` resolves, then resumed with the resolving value available on the stack. However, when exporting a Wasm function that relies on the suspending imported function back to the JavaScript host, you need to wrap the export in a `WebAssembly.promising()` call:

```js
WebAssembly.instantiateStreaming(fetch("module.wasm"), { importObj }).then(
  (result) => {
    const fromWasm = WebAssembly.promising(
      result.instance.exports.exportedFunc,
    );
    fromWasm().then((result) => {
      // ...
    });
  },
);
```

This effectively turns the export into a promise, which resolves once the imported JavaScript function resolves and allows the exported Wasm function's execution to complete.

## Examples

### Integrating a promise into a Wasm application

This example shows how to import a JavaScript `Promise`-based function into a Wasm module, call it inside an exported Wasm function, and then call the exported function from the JavaScript host to obtain a result.

#### HTML

In our markup we include a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element to start the application, and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to output the obtained result into.

```html live-sample___jspi
<button>Run application</button>
<hr />
<p></p>
```

#### Wasm

Our Wasm module first imports a `double()` function, which takes an [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) parameter and returns an `i32` result. It then defines an exported `add()` function, which also takes and returns an `i32`. The `add()` function pushes a constant onto the stack and feeds that into the imported `double()` function, then [adds](WebAssembly-Reference-Numeric-add--573812512a.md) the result to its parameter.

```wat live-sample___jspi
(module
  (import "importObj" "double" (func $double (param i32) (result i32)))
  (func (export "add") (param i32) (result i32)
    (i32.const 20)
    call $double
    (local.get 0)

    i32.add ;; add the two values
  )
)
```

#### JavaScript

In our script, we first grab references to the `<p>` and `<button>` elements:

```js live-sample___jspi
const outputElem = document.querySelector("p");
const btn = document.querySelector("button");
```

Next, we define our `double()` function — this takes a single number as a parameter and returns a `Promise` that resolves with a value equal to the input number doubled after a three-second [timeout](../web-api/Web-API-Window-setTimeout--cb825d9220.md).

```js live-sample___jspi
function double(num) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      const result = num * 2;
      resolve(result);
    }, 3000);
  });
}
```

When defining the module import object, we wrap our `double()` function in a `new WebAssembly.Suspending()` constructor call, to indicate to the browser that when this function is called inside the Wasm module, execution should be suspended until the promise resolves.

```js live-sample___jspi
const importObj = {
  double: new WebAssembly.Suspending(double),
};
```

When the button is clicked, we compile and instantiate the module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method. When the result is returned, we wrap the exported `add()` function in a `WebAssembly.promising()` call, saving the returned promise in a `fromWasm` value.

We then call `fromWasm(10)` to call `add()` with a parameter of `10`. When the promise resolves, we output the result to the `<p>` element.

```js live-sample___jspi
btn.addEventListener("click", () => {
  WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { importObj }).then(
    (result) => {
      const fromWasm = WebAssembly.promising(result.instance.exports.add);
      fromWasm(10).then((result) => {
        outputElem.textContent = result;
      });
    },
  );
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending)

Press the button to start the application. After three seconds, the value `50` should be written to the paragraph. This is because the exported `add()` function pushes a constant value of `20` onto the stack, then calls the imported `double()` function, which doubles the input number after three seconds, pushing the value `40` onto the stack. That value is then added to the `add()` function's parameter, which is `10`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending)

## See also

- [`WebAssembly.promising()`](WebAssembly-Reference-JavaScript_interface-promising_static--7cc5ea0c8b.md)
- [WebAssembly](WebAssembly--3cc64514d3.md) overview
