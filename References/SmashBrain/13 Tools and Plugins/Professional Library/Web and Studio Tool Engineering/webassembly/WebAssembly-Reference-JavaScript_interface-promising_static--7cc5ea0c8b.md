---
title: MDN — WebAssembly.promising()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/promising_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1d08daf9f0ee927700573d2ff86077b85b17f1a9dbfb0498e8b2567eb67d4e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — WebAssembly.promising()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly.Suspending](WebAssembly-Reference-JavaScript_interface-Suspending--db8d26dcbd.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/promising_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/promising_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/promising_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-function`
- browser-compat: `webassembly.api.promising_static`

## Reference text

The **`WebAssembly.promising()`** static method is used to wrap an exported Wasm function that relies on an asynchronous operation (that is, an imported suspending function created via the [`WebAssembly.Suspending()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending/Suspending) constructor), turning it into a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

See [`WebAssembly.Suspending`](WebAssembly-Reference-JavaScript_interface-Suspending--db8d26dcbd.md) for an explanation of how this functionality works.

## Syntax

```js-nolint
WebAssembly.promising(function)
```

### Parameters

- `function`
  - : A reference to an exported Wasm function, typically available on the [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) object available in the fulfilled value of a method such as [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md).

### Return value

A function that wraps the original function passed into the `promising()` call, and can itself be called. The wrapper function takes the same arguments as the wrapped function, and returns a promise that fulfills with the wrapped function's results.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The referenced `function` is not callable.

## Examples

### Basic usage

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

See [`WebAssembly.Suspending`](WebAssembly-Reference-JavaScript_interface-Suspending--db8d26dcbd.md) for a full working example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/promising_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/promising_static)

## See also

- [`WebAssembly.Suspending`](WebAssembly-Reference-JavaScript_interface-Suspending--db8d26dcbd.md)
- [`WebAssembly.Suspending()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Suspending/Suspending) constructor
- [WebAssembly](WebAssembly--3cc64514d3.md) overview
