---
title: MDN — WebAssembly.Instance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2bda7d4f5dfa03e32bfb285c4820ef61b045e93c3d99a53e8948a04101bf315d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — WebAssembly.Instance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [WebAssembly.Instance() constructor](WebAssembly-Reference-JavaScript_interface-Instance-Instance--f8e01243e5.md) · [WebAssembly.Module](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/instance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Instance`

## Reference text

A **`WebAssembly.Instance`** object is a stateful, executable instance of a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md). `Instance` objects contain all the [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md) that allow calling into WebAssembly code from JavaScript.

## Constructor

- [`WebAssembly.Instance()`](WebAssembly-Reference-JavaScript_interface-Instance-Instance--f8e01243e5.md)
  - : Creates a new `Instance` object.

## Instance properties

- [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports)
  - : Returns an object containing as its members all the functions exported from the WebAssembly module instance, to allow them to be accessed and used by JavaScript. Read-only.

## Examples

### Synchronously instantiating a WebAssembly module

The `WebAssembly.Instance()` constructor function can be called to synchronously instantiate a given [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object, for example:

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
  .then((bytes) => {
    const mod = new WebAssembly.Module(bytes);
    const instance = new WebAssembly.Instance(mod, importObject);
    instance.exports.exported_func();
  });
```

The preferred way to get an `Instance` is asynchronously, for example using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) function like this:

```js
const importObject = {
  my_namespace: {
    imported_func(arg) {
      console.log(arg);
    },
  },
};

WebAssembly.instantiateStreaming(fetch("simple.wasm"), importObject).then(
  (obj) => obj.instance.exports.exported_func(),
);
```

This also demonstrates how the `exports` property is used to access exported functions.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
