---
title: MDN — WebAssembly.Exception
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1b494bd8a1e439d3376891e5dc83d208c5dfa6af0efd3c57987d3379dd14703
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 654
---

# MDN — WebAssembly.Exception

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [try...catch](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [WebAssembly.Exception constructor](WebAssembly-Reference-JavaScript_interface-Exception-Exception--62711f9113.md) · [WebAssembly.Exception.prototype.getArg()](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Exception`

## Reference text

*[worker availability: see upstream page]*

The **`WebAssembly.Exception`** object represents a runtime exception thrown in a Wasm module.

## Constructor

- [`WebAssembly.Exception()`](WebAssembly-Reference-JavaScript_interface-Exception-Exception--62711f9113.md)
  - : Creates a new `WebAssembly.Exception` object instance.

## Instance methods

- [`Exception.prototype.is()`](WebAssembly-Reference-JavaScript_interface-Exception-is--40e17e0cc6.md)
  - : Tests whether the exception matches a particular tag.

- [`Exception.prototype.getArg()`](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md)
  - : Returns the data fields of an exception that matches a specified tag.

## Instance properties

- [`Exception.prototype.stack`](WebAssembly-Reference-JavaScript_interface-Exception-stack--9f91bfae71.md)
  - : Returns the stack trace for the exception.

## Description

When handling Wasm exceptions from the JavaScript host, caught exceptions will have a `WebAssembly.Exception` object type.

For example, you could start by constructing an error tag type using the [`WebAssembly.Tag()`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Tag/Tag) constructor, like this:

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

You could then try running an exported Wasm function in a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) statement. If the function throws, the error propagated to the `catch` block will be a `WebAssembly.Exception` object instance.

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

JavaScript and other client code can only access WebAssembly exception values, and vice versa, when the associated tag is shared (you can't just use another tag that happens to define the same data types).
Without the matching tag, exceptions can be caught and re-thrown, but they can't be inspected.

In order to make exception-throwing faster, exceptions thrown from WebAssembly generally do not include a stack trace.
WebAssembly code that needs to provide a stack trace must call a JavaScript function to create the exception, passing `options.traceStack=true` parameter in the constructor.
The constructor may then return an exception with a stack trace attached to the [`stack`](WebAssembly-Reference-JavaScript_interface-Exception-stack--9f91bfae71.md) property.

## Examples

This example shows how to define a tag and import it into a module, then use it to throw an exception that is caught in JavaScript.

Consider the following WebAssembly code, which is assumed to be compiled to a file **example.wasm**.

- The module imports a tag that is referred to as `$tagname` internally and that has a single `i32` parameter.
  The tag expects the tag to be passed using module `extmod` and tag `exttag`.
- The `$throwException` function throws an exception using the `throw` instruction, taking the `$tagname` and the parameter argument.
- The module exports the function `run()` that throws an exception with the value "42".

```wat
(module
  ;; import tag that will be referred to here as $tagname
  (import "extmod" "exttag" (tag $tagname (param i32)))

  ;; $throwException function throws i32 param as a $tagname exception
  (func $throwException (param $errorValueArg i32)
    local.get $errorValueArg
    throw $tagname
  )

  ;; Exported function "run" that calls $throwException
  (func (export "run")
    i32.const 42
    call $throwException
  )
)
```

The code below calls [`WebAssembly.instantiateStreaming`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) to import the **example.wasm** file, passing in an "import object" (`importObject`) that includes a new [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) named `tagToImport`.
The import object defines an object with properties that match the `import` statement in the WebAssembly code.

Once the file is instantiated, the code calls the exported WebAssembly `run()` method, which will immediately throw an exception.

```js
const tagToImport = new WebAssembly.Tag({ parameters: ["i32"] });

// Note: import object properties match the WebAssembly import statement!
const importObject = {
  extmod: {
    exttag: tagToImport,
  },
};

WebAssembly.instantiateStreaming(fetch("example.wasm"), importObject)
  .then((obj) => {
    console.log(obj.instance.exports.run());
  })
  .catch((e) => {
    console.error(e);
    // Check we have the right tag for the exception
    // If so, use getArg() to inspect it
    if (e.is(tagToImport)) {
      console.log(`getArg 0 : ${e.getArg(tagToImport, 0)}`);
    }
  });

/* Log output
example.js:40 WebAssembly.Exception: wasm exception
example.js:41 getArg 0 : 42
*/
```

The exception is caught in JavaScript using the `catch` block.
We can see it is of type `WebAssembly.Exception`, but if we didn't have the right tag we couldn't do much else.

However, because we have a tag, we use [`Exception.prototype.is()`](WebAssembly-Reference-JavaScript_interface-Exception-is--40e17e0cc6.md) to check that it's the right one, and because it is correct, we call [`Exception.prototype.getArg()`](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md) to read the value of "42".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
