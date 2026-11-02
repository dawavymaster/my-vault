---
title: MDN — Loading and running WebAssembly code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1aaeee4cec5fc49dafe23e40874fb4ab1052a5c637da9d7cc2f485d400ae7731
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 711
---

# MDN — Loading and running WebAssembly code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [MessagePort: postMessage() method](../web-api/Web-API-MessagePort-postMessage--0762cebfde.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: open() method](../web-api/Web-API-XMLHttpRequest-open--b9a270df80.md) · [XMLHttpRequest: response property](../web-api/Web-API-XMLHttpRequest-response--22db6a9413.md) · [XMLHttpRequest: responseType property](../web-api/Web-API-XMLHttpRequest-responseType--0a5b7d740f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Loading_and_running) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/loading_and_running/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/loading_and_running/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

To use WebAssembly in JavaScript, you first need to pull your module into memory before compilation/instantiation. This article provides a reference for the different mechanisms that can be used to fetch WebAssembly bytecode, as well as how to compile/instantiate then run it.

## What are the options?

WebAssembly is not yet integrated with `<script type='module'>` or `import` statements, thus there is not a path to have the browser fetch modules for you using imports.

The older [`WebAssembly.compile`](WebAssembly-Reference-JavaScript_interface-compile_static--1be1a6c492.md)/[`WebAssembly.instantiate`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) methods require you to create an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing your WebAssembly module binary after fetching the raw bytes, and then compile/instantiate it. This is analogous to `new Function(string)`, except that we are substituting a string of characters (JavaScript source code) with an array buffer of bytes (WebAssembly source code).

The newer [`WebAssembly.compileStreaming`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md)/[`WebAssembly.instantiateStreaming`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) methods are a lot more efficient — they perform their actions directly on the raw stream of bytes coming from the network, cutting out the need for the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) step.

So how do we get those bytes into an array buffer and compiled? The following sections explain.

## Using Fetch

[Fetch](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) is a convenient, modern API for fetching network resources.

The quickest, most efficient way to fetch a Wasm module is using the newer [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, which can take a `fetch()` call as its first argument, and will handle fetching, compiling, and instantiating the module in one step, accessing the raw byte code as it streams from the server:

```js
WebAssembly.instantiateStreaming(fetch("simple.wasm"), importObject).then(
  (results) => {
    // Do something with the results!
  },
);
```

If we used the older [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) method, which doesn't work on the direct stream, we'd need an extra step of converting the fetched byte code to an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), like so:

```js
fetch("module.wasm")
  .then((response) => response.arrayBuffer())
  .then((bytes) => WebAssembly.instantiate(bytes, importObject))
  .then((results) => {
    // Do something with the results!
  });
```

### Aside on instantiate() overloads

The [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) function has two overload forms — the one shown above takes the byte code to compile as an argument and returns a Promise that resolves to an object containing both the compiled module object and an instantiated instance of it. The object looks like this:

```js
({
  module: Module, // The newly compiled WebAssembly.Module object,
  instance: Instance, // A new WebAssembly.Instance of the module object
});
```

> [!NOTE]
> Usually we only care about the instance, but it's useful to have the module in case we want to cache it, share it with another worker or window via [`postMessage()`](../web-api/Web-API-MessagePort-postMessage--0762cebfde.md), or create more instances.

> [!NOTE]
> The second overload form takes a [`WebAssembly.Module`](WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) object as an argument, and returns a promise directly containing the instance object as the result. See the [Second overload example](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md).

### Running your WebAssembly code

Once you've got your WebAssembly instance available in your JavaScript, you can then start using features of it that have been exported via the [`WebAssembly.Instance.exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) property. Your code might look something like this:

```js
WebAssembly.instantiateStreaming(fetch("myModule.wasm"), importObject).then(
  (obj) => {
    // Call an exported function:
    obj.instance.exports.exported_func();

    // or access the buffer contents of an exported memory:
    const dv = new DataView(obj.instance.exports.memory.buffer);

    // or access the elements of an exported table:
    const table = obj.instance.exports.table;
    console.log(table.get(0)());
  },
);
```

> [!NOTE]
> For more information on how exporting from a WebAssembly module works, have a read of [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md), and [Understanding WebAssembly text format](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md).

## Using XMLHttpRequest

[`XMLHttpRequest`](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) is somewhat older than Fetch, but can still be happily used to get a typed array. Again, assuming our module is called `simple.wasm`:

1. Create a new [XMLHttpRequest()](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) instance, and use its [open()](../web-api/Web-API-XMLHttpRequest-open--b9a270df80.md) method to open a request, setting the request method to `GET`, and declaring the path to the file we want to fetch.
2. The key part of this is to set the response type to `'arraybuffer'` using the [responseType](../web-api/Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) property.
3. Next, send the request using [XMLHttpRequest.send()](../web-api/Web-API-XMLHttpRequest-send--52f4080449.md).
4. We then use the [load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event) event handler to invoke a function when the response has finished downloading — in this function we get the array buffer from the [response](../web-api/Web-API-XMLHttpRequest-response--22db6a9413.md) property, and then feed that into our [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) method as we did with Fetch.

The final code looks like this:

```js
const request = new XMLHttpRequest();
request.open("GET", "simple.wasm");
request.responseType = "arraybuffer";
request.send();

request.onload = () => {
  const bytes = request.response;
  WebAssembly.instantiate(bytes, importObject).then((results) => {
    results.instance.exports.exported_func();
  });
};
```

> [!NOTE]
> You can see an example of this in action in [xhr-wasm.html](https://mdn.github.io/webassembly-examples/js-api-examples/xhr-wasm.html).
