---
title: MDN — WebAssembly.compileStreaming()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compileStreaming_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07e12a80f29f22131ca46b3aa6b5381fb68313f5c09cbb5cc60c1ccb6f779fd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 524
---

# MDN — WebAssembly.compileStreaming()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Response](../web-api/Web-API-Response--3be930f95e.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [WebAssembly](WebAssembly--3cc64514d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compileStreaming_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/compilestreaming_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/compilestreaming_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-function`
- browser-compat: `webassembly.api.compileStreaming_static`

## Reference text

The **`WebAssembly.compileStreaming()`** static method compiles a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) directly from a streamed underlying source.
This function is useful if it is necessary to compile a module before it can be instantiated (otherwise, the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) function should be used).

> [!NOTE]
> Webpages that have strict [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) might block WebAssembly from compiling and executing modules.
> For more information on allowing WebAssembly compilation and execution, see the [script-src CSP](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md).

## Syntax

```js-nolint
WebAssembly.compileStreaming(source)
WebAssembly.compileStreaming(source, compileOptions)
```

### Parameters

- `source`
  - : A [`Response`](../web-api/Web-API-Response--3be930f95e.md) object or a promise that will fulfill with one, representing the underlying source of a Wasm module you want to stream and compile.
- `compileOptions` *[optional]*
  - : An object containing compilation options. Properties can include:
    - `builtins` *[optional]*
      - : An array of strings that enables the usage of [JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) in the compiled Wasm module. The strings define the builtins you want to enable. Currently the only available value is `"js-string"`, which enables JavaScript string builtins.
    - `importedStringConstants` *[optional]*
      - : A string specifying a namespace for [imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md). This property needs to be specified if you wish to use imported global string constants in the Wasm module.

### Return value

A `Promise` that resolves to a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object representing the compiled module.

### Exceptions

- If `source` is not a [`Response`](../web-api/Web-API-Response--3be930f95e.md) or `Promise` resolving to a `Response`, the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If compilation fails, the promise rejects with a [`WebAssembly.CompileError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/CompileError).
- If the `source` is a `Promise` that rejects, the promise rejects with the error.
- If the response has an incorrect MIME type (instead of `application/wasm`), the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If consuming the response body fails, the promise rejects with the error.

## Examples

### Compile streaming

The following example (see our [compile-streaming.html](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/compile-streaming.html) demo on GitHub, and [view it live](https://mdn.github.io/webassembly-examples/js-api-examples/compile-streaming.html) also) directly streams a Wasm module from an underlying source then compiles it to a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object. Because the `compileStreaming()` function accepts a promise for a [`Response`](../web-api/Web-API-Response--3be930f95e.md) object, you can directly pass it a `Promise` from calling [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md), without waiting for the promise to fulfill.

```js
const importObject = {
  my_namespace: { imported_func: (arg) => console.log(arg) },
};

WebAssembly.compileStreaming(fetch("simple.wasm"))
  .then((module) => WebAssembly.instantiate(module, importObject))
  .then((instance) => instance.exports.exported_func());
```

The resulting module instance is then instantiated using
[`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md), and the exported function invoked.

### Enabling JavaScript builtins and global string imports

This example enables JavaScript string builtins and imported global string constants when compiling the Wasm module with `compileStreaming()`, before instantiating it with [`instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) then running the exported `main()` function (which logs `"hello world!"` to the console). [See it running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/compile-streaming/).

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

WebAssembly.compileStreaming(fetch("log-concat.wasm"), compileOptions)
  .then((module) => WebAssembly.instantiate(module, importObject))
  .then((instance) => instance.exports.main());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compileStreaming_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/compileStreaming_static)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
