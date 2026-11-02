---
title: MDN — WebAssembly.Exception.prototype.is()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/is
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ed7cf7169eb8e6bc8d0e5f4a0adc436c1449e766ccbc7c1b3ecbb52294f9f1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — WebAssembly.Exception.prototype.is()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [WebAssembly.Exception](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) · [WebAssembly.Exception.prototype.getArg()](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/is) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/is/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/is/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instance-method`
- browser-compat: `webassembly.api.Exception.is`

## Reference text

The **`is()`** method of the [`Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) object can be used to test if the `Exception` matches a given tag.

The method might be used to test that a tag is correct before passing it to [`Exception.prototype.getArg()`](WebAssembly-Reference-JavaScript_interface-Exception-getArg--8a6dd8c62b.md) to get the passed values.
It can be used on tags created in JavaScript and those created in WebAssembly code and exported to JavaScript.

## Syntax

```js-nolint
is(tag)
```

### Parameters

- `tag`
  - : A [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) that can be checked to verify the type of the exception.

### Return value

A boolean value — `true` if the specified tag matches the exception, and `false` otherwise.

To return `true`, it is not enough for the tag to have an identical sequence of data types — it must have the same _identity_ (be the same tag) as was used to create the exception.

## Examples

The code below shows how to use `is()` to verify that a tag matches an [`Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md).

```js
// Create tag and use it to create an exception
const tag1 = new WebAssembly.Tag({ parameters: ["i32", "f64"] });
const exception1 = new WebAssembly.Exception(tag1, [42, 42.3]);

// Verify that "tag1" matches this exception
console.log(`Tag1: ${exception1.is(tag1)}`);
```

This will log `Tag1: true` to the console.

We can also demonstrate that this exception will not match another tag even if the tag is created with the same parameters.

```js
// Create a new tag (with same parameters) and verify it does not match the exception
const tag2 = new WebAssembly.Tag({ parameters: ["i32", "f64"] });
console.log(`Tag2: ${exception1.is(tag2)}`);
```

This will log `Tag2: false` to the console.

For a full working example, see the [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction reference page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/is)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/is)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
