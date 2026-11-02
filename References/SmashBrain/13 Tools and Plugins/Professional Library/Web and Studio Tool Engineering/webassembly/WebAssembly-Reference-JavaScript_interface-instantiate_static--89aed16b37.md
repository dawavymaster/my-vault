---
title: MDN — WebAssembly.instantiate()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiate_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 460fc981e91f124426be4b90f8e5c51328d92b0ae26553fb4418edebbef513aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 800
---

# MDN — WebAssembly.instantiate()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [JavaScript typed arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Caching](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Caching--4fbe387757.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiate_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instantiate_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instantiate_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-function`
- browser-compat: `webassembly.api.instantiate_static`

## Reference text

The **`WebAssembly.instantiate()`** static method allows you to
compile and instantiate WebAssembly code. This function has two overloads:

- The primary overload takes the WebAssembly binary code, in the form of a [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) or
  [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), and performs both compilation and instantiation in one
  step. The returned `Promise` resolves to both a compiled
  [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) and its first [`WebAssembly.Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md).
- The secondary overload takes an already-compiled [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)
  and returns a `Promise` that resolves to an `Instance` of that
  `Module`. This overload is useful if the `Module` has already
  been compiled.

> [!WARNING]
> This method is not the most efficient way of fetching and
> instantiating Wasm modules. If at all possible, you should use the newer
> [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method instead, which fetches,
> compiles, and instantiates a module all in one step, directly from the raw bytecode,
> so doesn't require conversion to an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md).

## Syntax

```js-nolint
// Taking Wasm binary code
WebAssembly.instantiate(bufferSource)
WebAssembly.instantiate(bufferSource, importObject)
WebAssembly.instantiate(bufferSource, importObject, compileOptions)

// Taking a module object instance
WebAssembly.instantiate(module)
WebAssembly.instantiate(module, importObject)
WebAssembly.instantiate(module, importObject, compileOptions)
```

### Parameters

- `bufferSource`
  - : A [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) or
    [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the binary code of the Wasm module you want to
    compile.
- `module`
  - : The [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object to be instantiated.
- `importObject` *[optional]*
  - : An object containing the values to be imported into the newly-created
    `Instance`, such as functions or [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) objects.
    There must be one matching property for each declared import of the compiled module or
    else a [`WebAssembly.LinkError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/LinkError) is thrown.
- `compileOptions` *[optional]*
  - : An object containing compilation options. Properties can include:
    - `builtins` *[optional]*
      - : An array of strings that enables the usage of [JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) in the compiled Wasm module. The strings define the builtins you want to enable. Currently the only available value is `"js-string"`, which enables JavaScript string builtins.
    - `importedStringConstants` *[optional]*
      - : A string specifying a namespace for [imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md). This property needs to be specified if you wish to use imported global string constants in the Wasm module.

### Return value

If a `bufferSource` is passed, returns a `Promise` that resolves to a `ResultObject` which contains two
fields:

- `module`: A [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object representing the compiled WebAssembly module. This `Module` can be instantiated again, shared via [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md), or [cached](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Caching--4fbe387757.md).
- `instance`: A [`WebAssembly.Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) object that contains all the [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md).

If a `module` is passed, returns a `Promise` that resolves to a [`WebAssembly.Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) object.

### Exceptions

- If either of the parameters are not of the correct type or structure,
  the promise rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- If the operation fails, the promise rejects with a
  [`WebAssembly.CompileError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/CompileError), [`WebAssembly.LinkError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/LinkError), or
  [`WebAssembly.RuntimeError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/RuntimeError), depending on the cause of the failure.

## Examples

> [!NOTE]
> You'll probably want to use [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) in most cases, as it is more efficient than `instantiate()`.

### First overload example

After fetching some WebAssembly bytecode using fetch, we compile and instantiate the
module using the `WebAssembly.instantiate()` function, importing a
JavaScript function into the WebAssembly Module in the process. We then call an [Exported WebAssembly function](WebAssembly-Guides-Exported_functions--d8faa5084c.md)
that is exported by the `Instance`.

```js
const importObject = {
  my_namespace: {
    imported_func(arg) {
      console.log(arg);
    },
  },
};

fetch("simple.wasm")
  .then((response) => response.arrayBuffer())
  .then((bytes) => WebAssembly.instantiate(bytes, importObject))
  .then((result) => result.instance.exports.exported_func());
```

> [!NOTE]
> You can also find this example at [index.html](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/index.html)
> on GitHub ([view it live also](https://mdn.github.io/webassembly-examples/js-api-examples/)).

### Second overload example

The following example (see our [index-compile.html](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/index-compile.html)
demo on GitHub, and [view it live](https://mdn.github.io/webassembly-examples/js-api-examples/index-compile.html) also)
compiles the loaded simple.wasm byte code using the
[`WebAssembly.compileStreaming()`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md) method and then sends it to a [worker](../web-api/Web-API-Web_Workers_API--375311b38e.md) using
[postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).

```js
const worker = new Worker("wasm_worker.js");

WebAssembly.compileStreaming(fetch("simple.wasm")).then((mod) =>
  worker.postMessage(mod),
);
```

In the worker (see
[`wasm_worker.js`](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/wasm_worker.js))
we define an import object for the module to use, then set up an event handler to
receive the module from the main thread. When the module is received, we create an
instance from it using the `WebAssembly.instantiate()` method and invoke an
exported function from inside it.

```js
const importObject = {
  my_namespace: {
    imported_func(arg) {
      console.log(arg);
    },
  },
};

onmessage = (e) => {
  console.log("module received from main thread");
  const mod = e.data;

  WebAssembly.instantiate(mod, importObject).then((instance) => {
    instance.exports.exported_func();
  });
};
```

### Enabling JavaScript builtins and global string imports

This example enables JavaScript string builtins and imported global string constants when compiling and instantiating the Wasm module with `instantiate()`, before running the exported `main()` function (which logs `"hello world!"` to the console). [See it running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/instantiate/).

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
  .then((bytes) => WebAssembly.instantiate(bytes, importObject, compileOptions))
  .then((result) => result.instance.exports.main());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiate_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/instantiate_static)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
