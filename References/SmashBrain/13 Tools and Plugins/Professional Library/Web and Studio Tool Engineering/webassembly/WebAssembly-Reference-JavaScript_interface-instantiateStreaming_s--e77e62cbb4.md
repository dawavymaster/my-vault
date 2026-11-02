---
title: MDN — WebAssembly.instantiateStreaming()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiateStreaming_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7a8f572731a5ea945d87fcd1f7aa0d81a038312058c84df80ba51472e5d908b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 601
---

# MDN — WebAssembly.instantiateStreaming()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Response](../web-api/Web-API-Response--3be930f95e.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiateStreaming_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instantiatestreaming_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instantiatestreaming_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-function`
- browser-compat: `webassembly.api.instantiateStreaming_static`

## Reference text

The **`WebAssembly.instantiateStreaming()`** static method compiles
and instantiates a WebAssembly module directly from a streamed underlying source. This
is the most efficient, optimized way to load Wasm code.

> [!NOTE]
> Webpages that have strict [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) might block WebAssembly from compiling and executing modules.
> For more information on allowing WebAssembly compilation and execution, see the [script-src CSP](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md).

## Syntax

```js-nolint
WebAssembly.instantiateStreaming(source)
WebAssembly.instantiateStreaming(source, importObject)
WebAssembly.instantiateStreaming(source, importObject, compileOptions)
```

### Parameters

- `source`
  - : A [`Response`](../web-api/Web-API-Response--3be930f95e.md)
    object or a promise that will fulfill with one, representing the underlying source of
    a Wasm module you want to stream, compile, and instantiate.
- `importObject` *[optional]*
  - : An object containing the values to be imported into the newly-created
    `Instance`, such as functions or [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) objects.
    There must be one matching property for each declared import of the compiled module or
    else a
    [`WebAssembly.LinkError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/LinkError)
    is thrown.
- `compileOptions` *[optional]*
  - : An object containing compilation options. Properties can include:
    - `builtins` *[optional]*
      - : An array of strings that enables the usage of [JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) in the compiled Wasm module. The strings define the builtins you want to enable. Currently the only available value is `"js-string"`, which enables JavaScript string builtins.
    - `importedStringConstants` *[optional]*
      - : A string specifying a namespace for [imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md). This property needs to be specified if you wish to use imported global string constants in the Wasm module.

### Return value

A `Promise` that resolves to a `ResultObject` which contains two
fields:

- `module`: A [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object representing the
  compiled WebAssembly module. This `Module` can be instantiated again or
  shared via [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).
- `instance`: A [`WebAssembly.Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) object that contains all
  the [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md).

### Exceptions

- If any of the parameters are not of the correct type or structure, the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If the response has an incorrect MIME type (instead of `application/wasm`), the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If the operation fails, the promise rejects with a
  [`WebAssembly.CompileError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/CompileError), [`WebAssembly.LinkError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/LinkError), or
  [`WebAssembly.RuntimeError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/RuntimeError), depending on the cause of the failure.

## Examples

### Instantiating streaming

The following example (see our [instantiate-streaming.html](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/instantiate-streaming.html)
demo on GitHub, and [view it live](https://mdn.github.io/webassembly-examples/js-api-examples/instantiate-streaming.html) also)
directly streams a Wasm module from an underlying source then
compiles and instantiates it, the promise fulfilling with a `ResultObject`.
Because the `instantiateStreaming()` function accepts a promise for a [`Response`](../web-api/Web-API-Response--3be930f95e.md)
object, you can directly pass it a [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md)
call, and it will pass the response into the function when it fulfills.

```js
const importObject = {
  my_namespace: { imported_func: (arg) => console.log(arg) },
};

WebAssembly.instantiateStreaming(fetch("simple.wasm"), importObject).then(
  (obj) => obj.instance.exports.exported_func(),
);
```

The `ResultObject`'s instance member is then accessed, and the contained
exported function invoked.

> [!NOTE]
> For this to work, `.wasm` files should be returned
> with an `application/wasm` MIME type by the server.

### Enabling JavaScript builtins and global string imports

This example enables JavaScript string builtins and imported global string constants when compiling and instantiating the Wasm module with `instantiateStreaming()`, before running the exported `main()` function (which logs `"hello world!"` to the console). [See it running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/instantiate-streaming/).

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

WebAssembly.instantiateStreaming(
  fetch("log-concat.wasm"),
  importObject,
  compileOptions,
).then((result) => result.instance.exports.main());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiateStreaming_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiateStreaming_static)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
