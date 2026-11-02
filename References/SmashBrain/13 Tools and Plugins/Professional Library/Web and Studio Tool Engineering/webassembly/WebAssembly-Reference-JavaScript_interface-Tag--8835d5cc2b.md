---
title: MDN — WebAssembly.Tag
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3dbbc7e74bd40b695ed352c1fa9c18ea30ca9adf1ca5fd9c2d0e283fde4f0fb2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — WebAssembly.Tag

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [try...catch](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [WebAssembly exception handling instructions](WebAssembly-Reference-Exception_handling--07fa247445.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/tag/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/tag/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Tag`

## Reference text

The **`WebAssembly.Tag`** object represents a WebAssembly exception _type_ that can be thrown in a Wasm module.

## Constructor

- [`WebAssembly.Tag()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag/Tag)
  - : Creates a new `WebAssembly.Tag` object instance.

## Instance methods

- [`Tag.prototype.type()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag/type)
  - : Returns the object defining the data-types array for the tag (as set in its constructor).

## Description

WebAssembly modules can define exception types using the [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) module definition. Exceptions of those types can then be thrown using the [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction, and caught and handled using [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) blocks containing [catch clauses](WebAssembly-Reference-Exception_handling--07fa247445.md).

If wished, you can define a Wasm exception type in the JavaScript host using the [`WebAssembly.Tag()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag/Tag) constructor, before importing it into the Wasm module to use there.

One of the main advantages of defining Wasm exception types in JavaScript is that you need the exception type available when handling an exception in JavaScript. Having it defined in JavaScript saves you having to export it from the Wasm module.

So for example, you can start by constructing an error tag type like this:

```js
const myErrorTag = new WebAssembly.Tag({ parameters: ["i32"] });
```

You can then import it into a Wasm module like this:

```js
const env = {
  my_error: myErrorTag,
};

WebAssembly.instantiateStreaming(fetch("module.wasm"), { env }).then(/* ... */);
```

Inside the Wasm module, you'd import the error tag and throw an exception of that type somewhere in your code:

```wat
(tag $my_error (import "env" "my_error") (param i32))

(func $throw (param $value i32)

  ...

  (i32.const 42)     ;; error code payload
  (throw $my_error)  ;; throw exception type $my_error

  ...

)

(export "throw" (func $throw))
```

Back in the JavaScript, you could then try running the exported `throw()` function in a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) statement. If the function throws, the error propagated to the `catch` block will be a [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) object instance.

```js
WebAssembly.instantiateStreaming(fetch("module.wasm"), { env }).then(
  (result) => {
    try {
      // Cause function to throw
      result.instance.exports.throw(-1);
    } catch (e) {
      if (e instanceof WebAssembly.Exception && e.is(myErrorTag)) {
        const errorCode = e.getArg(myErrorTag, 0); // 0 = first payload value
        console.log("Error code:", errorCode); // 42
      } else {
        throw e; // throw other errors
      }
    }
  },
);
```

You can check whether it has the same exception type we defined earlier (`myErrorTag`) using [`Exception.prototype.is()`](WebAssembly-Reference-JavaScript_interface-Exception-is--40e17e0cc6.md), and then access the exception's payload using [`Exception.prototype.getArg()`](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md).

> [!NOTE]
> You can't access the values of an exception with a new tag that just happens to have the same parameters; it's a different tag!
> This ensures that WebAssembly modules can keep exception information internal if required.
> Code can still catch and rethrow exceptions that it does not understand.

## Examples

For a working example of handling a Wasm exception in JavaScript, see the [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction reference page.

### Basic usage

This code snippet creates a new `Tag` instance:

```js
const tagToImport = new WebAssembly.Tag({ parameters: ["i32", "f32"] });
```

The snippet below shows how we might import it into a Wasm module during instantiation:

```js
const importObject = {
  extmod: {
    exttag: tagToImport,
  },
};

WebAssembly.instantiateStreaming(fetch("example.wasm"), importObject).then(
  (obj) => {
    // …
  },
);
```

The WebAssembly module might then import the tag as shown below:

```wat
(module
  (import "extmod" "exttag" (tag $tagname (param i32 f32)))
)
```

If the tag was used to throw an exception that propagated to JavaScript, we could use the tag to inspect its values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
