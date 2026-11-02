---
title: MDN — WebAssembly Imported global string constants
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Imported_string_constants
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1964954be0eb9317113a6384341b15544c632e274a1d09b4b3b0aec38233b37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 754
---

# MDN — WebAssembly Imported global string constants

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) · [WebAssembly.Module() constructor](WebAssembly-Reference-JavaScript_interface-Module-Module--f0af266761.md) · [WebAssembly.compileStreaming()](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md) · [WebAssembly.compile()](WebAssembly-Reference-JavaScript_interface-compile_static--1be1a6c492.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly.instantiate()](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Imported_string_constants) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/imported_string_constants/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/imported_string_constants/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

WebAssembly imported global string constants make working with JavaScript strings inside Wasm modules easier by removing the need for a lot of the boilerplate associated with traditional string imports.

This article explains how imported global string constants work.

## The problem with traditional string imports

Let's start by exploring how string imports have traditionally worked in WebAssembly. In a Wasm module, you could import a couple of strings from a namespace called `"string_constants"` with the following snippet:

```wat
(global (import "string_constants" "string_constant_1") externref)
(global (import "string_constants" "string_constant_2") externref)
```

In your JavaScript, you would then provide the strings to import in an `importObject`:

```js
importObject = {
  // …
  string_constants: {
    string_constant_1: "hello ",
    string_constant_2: "world!",
    // …
  },
};
```

Before compiling/instantiating the module to make use of its functions:

```js
WebAssembly.instantiateStreaming(fetch("my-module.wasm"), importObject).then(
  (obj) => obj.instance.exports.exported_func(),
);
```

This is sub-optimal for several reasons:

1. The download size is increased for each new string imported, and this increase is more than just the strings themselves — for every string you need the definition of the imported global in the Wasm module, and the definition of the value on the JavaScript side. For a Wasm module with thousands of imported strings, this can really add up.
2. All these bytes also take time to parse before the Wasm module can be instantiated.
3. For Wasm module optimization, it is an added inconvenience to have to modify an accompanying JavaScript file along with the Wasm module, for example when removing unused string constants at compile time.

Import names can be any unicode string you like, so developers often set the entire string as the import name for convenience (for example, when debugging). This would result in our above Wasm snippet being rewritten like so:

```wat
(global (import "string_constants" "hello ") externref)
(global (import "string_constants" "world!") externref)
```

And the accompanying `importObject` like this:

```js
importObject = {
  // …
  string_constants: {
    "hello ": "hello ",
    "world!": "world!",
    // …
  },
};
```

Looking at the above code, it makes sense to let the browser automate away some of this boilerplate, and that's exactly what the imported global string constants feature does.

## Using imported global string constants

Now we'll look at how imported global string constants are used.

### JavaScript API

Imported global string constants are enabled by including the `compileOptions.importedStringConstants` property when calling methods to compile and/or instantiate a module. Its value is an import namespace for imported global string constants that the Wasm engine will populate automatically:

```js
WebAssembly.compile(bytes, {
  importedStringConstants: "string_constants",
});
```

That's it! No lists of strings required in the import object.

The `compileOptions` object is available to the following functions:

- [`WebAssembly.compile()`](WebAssembly-Reference-JavaScript_interface-compile_static--1be1a6c492.md)
- [`WebAssembly.compileStreaming()`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md)
- [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md)
- [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md)
- [`WebAssembly.validate()`](WebAssembly-Reference-JavaScript_interface-validate_static--77218678b4.md)
- The [`WebAssembly.Module()`](WebAssembly-Reference-JavaScript_interface-Module-Module--f0af266761.md) constructor

### WebAssembly module features

Over in your WebAssembly module, you can now import string literals, specifying the same namespace you specified in `importedStringConstants` over in the JavaScript:

```wat
(global $h (import "string_constants" "hello ") externref)
(global $w (import "string_constants" "world!") externref)
```

The Wasm engine then looks at all the imported globals in the `string_constants` namespace, and creates a string equal to each specified import name.

### A note on namespace choices

The above example uses `"string_constants"` as the imported global string namespace for illustrative purposes. In production, however, it is best practice to use the empty string (`""`) to save on module file size. The namespace is repeated for every string literal, and real-world modules can have thousands of them, so the saving can be significant.

If you are already using the `""` namespace for some other purpose, you should consider using a single-character namespace for your strings such as `"s"`, `"'"`, or `"#"`.

The namespace choice is generally made by the authors of the toolchain that will generate the Wasm modules. Once you have a `.wasm` file and want to embed it in your JavaScript, you can't freely choose this namespace anymore; you have to use what the `.wasm` file expects.

## Imported global string example

You can see an example that uses imported global strings [running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/instantiate/) — open your browser's JavaScript console to see the example output. This example defines a function inside a Wasm module that concatenates two imported strings together and prints the result to the console, exports it, then calls the exported function from JavaScript.

The JavaScript for the example is shown below. You can see how we've used `importedStringConstants` to enable imported global strings:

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

The text representation of our WebAssembly module code looks like this — notice how it imports two strings in the specified namespace, which are later used in the `$concat` function:

```wat
(module
  (global $h (import "string_constants" "hello ") externref)
  (global $w (import "string_constants" "world!") externref)
  (func $concat (import "wasm:js-string" "concat")
    (param externref externref) (result (ref extern)))
  (func $log (import "m" "log") (param externref))
  (func (export "main")
    (call $log (call $concat (global.get $h) (global.get $w))))
)
```

> [!NOTE]
> This example also uses a JavaScript String builtin. See [WebAssembly JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md) for more information on these, and a complete walkthrough of the above example.
