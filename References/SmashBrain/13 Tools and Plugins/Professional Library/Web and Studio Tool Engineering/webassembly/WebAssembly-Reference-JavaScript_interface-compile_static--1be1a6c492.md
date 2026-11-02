---
title: MDN — WebAssembly.compile()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compile_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 799fc380b8b10a5501524578d48ba0dfddd54ed578041aead2367fae0a58b7c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 431
---

# MDN — WebAssembly.compile()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) · [JavaScript typed arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compile_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/compile_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/compile_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-function`
- browser-compat: `webassembly.api.compile_static`

## Reference text

The **`WebAssembly.compile()`** static method compiles WebAssembly binary code into a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object.
This function is useful if it is necessary to compile a module before it can be instantiated (otherwise, the [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) function should be used).

> [!NOTE]
> Webpages that have strict [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) might block WebAssembly from compiling and executing modules.
> For more information on allowing WebAssembly compilation and execution, see the [script-src CSP](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md).

## Syntax

```js-nolint
WebAssembly.compile(bufferSource)
WebAssembly.compile(bufferSource, compileOptions)
```

### Parameters

- `bufferSource`
  - : A [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) or [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
    containing the binary code of the Wasm module you want to compile.
- `compileOptions` *[optional]*
  - : An object containing compilation options. Properties can include:
    - `builtins` *[optional]*
      - : An array of one or more strings that enables the usage of [JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) in the compiled Wasm module. The strings define the builtins you want to enable. Currently the only available value is `"js-string"`, which enables JavaScript string builtins.
    - `importedStringConstants` *[optional]*
      - : A string specifying a namespace for [imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md). This property needs to be specified if you wish to use imported global string constants in the Wasm module.

### Return value

A `Promise` that resolves to a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object
representing the compiled module.

### Exceptions

- If `bufferSource` is not a [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) or [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md),
  the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If compilation fails, the promise rejects with a
  [`WebAssembly.CompileError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/CompileError).

## Examples

### Using compile

The following example compiles the loaded simple.wasm byte code using the
`compile()` function and then sends it to a [worker](../web-api/Web-API-Web_Workers_API--375311b38e.md) using [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).

```js
const worker = new Worker("wasm_worker.js");

fetch("simple.wasm")
  .then((response) => response.arrayBuffer())
  .then((bytes) => WebAssembly.compile(bytes))
  .then((mod) => worker.postMessage(mod));
```

> [!NOTE]
> You'll probably want to use
> [`WebAssembly.compileStreaming()`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md) in most cases, as it is more efficient
> than `compile()`.

### Enabling JavaScript builtins and global string imports

This example enables JavaScript string builtins and imported global string constants when compiling the Wasm module with `compile()`, before instantiating it with [`instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) then running the exported `main()` function (which logs `"hello world!"` to the console). [See it running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/compile/).

```js
const importObject = {
  // Regular import
  m: {
    log: console.log,
  },
};

const compileOptions = {
  builtins: ["js-string"], // Enable JavaScript string builtins
  importedStringConstants: "string_constants", // Enable imported global string constants
};

fetch("log-concat.wasm")
  .then((response) => response.arrayBuffer())
  .then((bytes) => WebAssembly.compile(bytes, compileOptions))
  .then((module) => WebAssembly.instantiate(module, importObject))
  .then((instance) => instance.exports.main());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compile_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compile_static)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
