---
title: MDN — WebAssembly.Exception constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/Exception
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6db737aa7de3da84a6475b8114947c91cd0e1bc73d7e2fd68565ba910c5d9a5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — WebAssembly.Exception constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [WebAssembly.Exception](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/Exception) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/exception/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/exception/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-constructor`
- browser-compat: `webassembly.api.Exception.Exception`

## Reference text

The **`WebAssembly.Exception()`** constructor is used to create a new [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) object instance.

## Syntax

```js-nolint
new Exception(tag, payload)
new Exception(tag, payload, options)
```

### Parameters

- `tag`
  - : A [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) instance defining the data types expected for each of the values in the `payload`.
- `payload`
  - : An array of one or more data fields comprising the payload of the exception.
    The elements must match the data types of the corresponding elements in the `tag`.
    If the number of data fields in the payload and their types don't match, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception is thrown.
- `options` *[optional]* [Upstream template: non-standard_inline]
  - : An object with the following optional fields:
    - `traceStack` *[optional]* [Upstream template: non-standard_inline]
      - : `true` if the `Exception` may have a stack trace attached to its [`stack`](WebAssembly-Reference-JavaScript_interface-Exception-stack--9f91bfae71.md) property, otherwise `false`.
        Defaults to `false`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `payload` and `tag` sequences do not have the same number of elements and/or the elements are not of matching types.

## Description

The `Exception()` constructor accepts a [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md), an array of values, and an `options` object as arguments.
The tag uniquely defines the _type_ of an exception, including the order of its arguments and their data types.
The same tag that was used to create the `Exception` is required to access the arguments of a thrown exception (using [`Exception.prototype.getArg()`](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md)).

## Examples

### Basic usage

You would not normally use this constructor to manually create a Wasm exception. Instead, a `WebAssembly.Exception` object is normally created when handling Wasm exceptions, for example:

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

For a working example, see the [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction reference page.

### Manual usage

This example shows manual creation of a `WebAssembly.Exception` instance.

```js
// Create tag and use it to create an exception
const tag = new WebAssembly.Tag({ parameters: ["i32", "f32"] });
const exception = new WebAssembly.Exception(tag, [42, 42.3]);
```

> [!NOTE]
> The [`stack` example](WebAssembly-Reference-JavaScript_interface-Exception-stack--9f91bfae71.md) shows the creation of an exception that uses the `options` parameter.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/Exception)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/Exception)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
