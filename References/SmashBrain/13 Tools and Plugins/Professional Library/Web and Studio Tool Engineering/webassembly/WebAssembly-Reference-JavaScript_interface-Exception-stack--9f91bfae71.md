---
title: MDN — WebAssembly.Exception.prototype.stack
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/stack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 587f5eac182398619447f3c21e835038379db59a11ce77f52d0412059985ca30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — WebAssembly.Exception.prototype.stack

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [WebAssembly.Exception](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) · [WebAssembly.Exception constructor](WebAssembly-Reference-JavaScript_interface-Exception-Exception--62711f9113.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/stack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/stack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/stack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instance-property`
- browser-compat: `webassembly.api.Exception.stack`

## Reference text

The **`stack`** read-only property of the [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) object _may_ contain a stack trace.

## Value

A string containing the stack trace, or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if no trace has been assigned.

The stack trace string lists the locations of each operation on the stack in WebAssembly format.
This is a human-readable string indicating the URL, name of the function type called, function index, and its offset in the module binary.
It has approximately this format (see [stack trace conventions](https://webassembly.github.io/spec/web-api/index.html#conventions) in the specification for more information):

```plain
${url}:wasm-function[${funcIndex}]:${pcOffset}
```

## Description

Exceptions from WebAssembly code do not include a stack trace by default.

If WebAssembly code needs to provide a stack trace, it must call a JavaScript function to create the exception, passing the `options.traceStack=true` parameter in the [constructor](WebAssembly-Reference-JavaScript_interface-Exception-Exception--62711f9113.md).
The virtual machine can then attach a stack trace to the exception object returned by the constructor.

> [!NOTE]
> Stack traces are not normally sent from WebAssembly code to improve performance.
> The ability to add stack traces to these exceptions is provided for developer tooling, and is not generally recommended for broader use.

## Examples

This example demonstrate how to throw an exception from WebAssembly that includes a stack trace.

Consider the following WebAssembly code, which is assumed to be compiled to a file named `example.wasm`.
This imports a tag, which it refers to as `$tagname` internally, and imports a function that it refers to as `$throwExnWithStack`.
It exports the method `run` that can be called by external code to call `$throwExnWithStack`.

```wat
(module
  ;; import tag that will be referred to here as $tagname
  (import "extmod" "exttag" (tag $tagname (param i32)))

  ;; import function that will be referred to here as $throwExnWithStack
  (import "extmod" "throwExnWithStack" (func $throwExnWithStack (param i32)))

  ;; call $throwExnWithStack passing 42 as parameter
  (func (export "run")
    i32.const 42
    call $throwExnWithStack
  )
)
```

The JavaScript code below defines a new tag `tag` and the function `throwExceptionWithStack()`.
These are passed to the WebAssembly module in the `importObject` when it is instantiated.

Once the module is instantiated, the code calls the exported WebAssembly `run()` method, which will immediately throw an exception.
The stack is then logged from the `catch` statement.

```js
const tag = new WebAssembly.Tag({ parameters: ["i32"] });

function throwExceptionWithStack(param) {
  // Note: We declare the exception with "{traceStack: true}"
  throw new WebAssembly.Exception(tag, [param], { traceStack: true });
}

// Note: importObject properties match the WebAssembly import statements.
const importObject = {
  extmod: {
    exttag: tag,
    throwExnWithStack: throwExceptionWithStack,
  },
};

WebAssembly.instantiateStreaming(fetch("example.wasm"), importObject)
  .then((obj) => {
    console.log(obj.instance.exports.run());
  })
  .catch((e) => {
    console.log(`stack: ${e.stack}`);
  });

// Log output (something like):
// stack: throwExceptionWithStack@http://<url>/main.js:76:9
// @http://<url>/example.wasm:wasm-function[3]:0x73
// @http://<url>/main.js:82:38
```

The most significant part of this code is the line where the exception is created:

```js
new WebAssembly.Exception(tag, [param], { traceStack: true });
```

Passing in `{traceStack: true}` tells the WebAssembly virtual machine that it should attach a stack trace to the returned `WebAssembly.Exception`.
Without this, the stack would be `undefined`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/stack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/stack)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
