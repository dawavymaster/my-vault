---
title: MDN — WebAssembly.Module
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Module
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2dab66b9933c6932abe6e3ff58f4d0c5d828a3ce74944770001c9829cd28d7c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — WebAssembly.Module

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [AbstractModuleSource](../web-javascript/Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) · [import.source()](../web-javascript/Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md) · [import source](../web-javascript/Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) · [WebAssembly](WebAssembly--3cc64514d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Module) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/module/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/module/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Module`

## Reference text

A **`WebAssembly.Module`** object contains stateless WebAssembly code that has already been compiled by the browser — this can be efficiently [shared with Workers](../web-api/Web-API-Worker-postMessage--ae9f29577b.md), and instantiated multiple times.

`WebAssembly.Module` is a subclass of the hidden [AbstractModuleSource](../web-javascript/Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) class, in environments that support `AbstractModuleSource`.

> [!NOTE]
> The `WebAssembly.Module` object is unrelated to the [`Module`](https://emscripten.org/docs/api_reference/module.html) object used in Emscripten.

## Constructor

- [`WebAssembly.Module()`](WebAssembly-Reference-JavaScript_interface-Module-Module--f0af266761.md)
  - : Creates a new `Module` object.

## Static methods

- [`WebAssembly.Module.customSections()`](WebAssembly-Reference-JavaScript_interface-Module-customSections_--298d129eb0.md)
  - : Given a `Module` and string, returns a copy of the contents of all custom sections in the module with the given string name.
- [`WebAssembly.Module.exports()`](WebAssembly-Reference-JavaScript_interface-Module-exports_static--8c5f93cc91.md)
  - : Given a `Module`, returns an array containing descriptions of all the declared exports.
- [`WebAssembly.Module.imports()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Module/imports_static)
  - : Given a `Module`, returns an array containing descriptions of all the declared imports.

## Examples

### Sending a compiled module to a worker

The following example compiles the loaded `simple.wasm` byte code using the [`WebAssembly.compileStreaming()`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md) method and sends the resulting `Module` instance to a [worker](../web-api/Web-API-Web_Workers_API--375311b38e.md) using [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).

See the `index-compile.html` [source code](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/index-compile.html) or [view it live](https://mdn.github.io/webassembly-examples/js-api-examples/index-compile.html).

```js
const worker = new Worker("wasm_worker.js");

WebAssembly.compileStreaming(fetch("simple.wasm")).then((mod) =>
  worker.postMessage(mod),
);
```

The worker function [`wasm_worker.js`](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/wasm_worker.js) defines an import object for the module to use. The function then sets up an event handler to receive the module from the main thread. When the module is received, we create an instance from it using the [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) method and invoke an exported function from inside it.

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

### Obtaining the module using `import source`

In environments that support source phase imports, you can obtain a `WebAssembly.Module` object using the [`import source`](../web-javascript/Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) statement or the [`import.source()`](../web-javascript/Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md) operator. Both avoid the need to call `fetch()` or `WebAssembly.compileStreaming()`, relying instead on the default module loader machinery.

```js
import source modSource from "./simple.wasm";

const worker = new Worker("wasm_worker.js");
worker.postMessage(modSource);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Module)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Module)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
