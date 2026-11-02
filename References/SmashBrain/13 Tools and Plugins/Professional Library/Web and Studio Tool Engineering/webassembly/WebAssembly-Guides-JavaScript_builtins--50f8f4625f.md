---
title: MDN — WebAssembly JavaScript builtins
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/JavaScript_builtins
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fcfda2a6450f345b3a22753e1934fbb75b048489ef5b4e5d1c71d1a5360d33b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1544
---

# MDN — WebAssembly JavaScript builtins

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How do you set up a local testing server?](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md) · [Response: arrayBuffer() method](../web-api/Web-API-Response-arrayBuffer--cfafdc0bb5.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [console: log() static method](../web-api/Web-API-console-log_static--e8f16ac90e.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/JavaScript_builtins) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/javascript_builtins/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/javascript_builtins/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

WebAssembly JavaScript builtins are Wasm equivalents of JavaScript operations that provide a way to use JavaScript features inside Wasm modules without having to import JavaScript glue code to provide a bridge between JavaScript and WebAssembly values and calling conventions.

This article explains how builtins work and which ones are available, then provides a usage example.

## Problems with importing JavaScript functions

For many JavaScript features, regular imports work OK. However, importing glue code for primitives such as [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), and [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) comes with significant performance overheads. In such cases, WebAssembly and most languages that target it expect a tight sequence of inline operations rather than an indirect function call, which is how regular imported functions work.

Specifically, importing functions from JavaScript to WebAssembly modules creates performance problems for the following reasons:

- Existing APIs require a conversion to handle differences around the [`this`](../web-javascript/Web-JavaScript-Reference-Operators-this--623ce96d45.md) value, which WebAssembly function `import` calls leave as `undefined`.
- Certain primitives use JavaScript operators such as [`===`](../web-javascript/Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) and [`<`](../web-javascript/Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) that cannot be imported.
- Most JavaScript functions are extremely permissive of the types of values they accept, and it's desirable to leverage WebAssembly's type system to remove those checks and coercions wherever possible.

Considering these problems, creating built-in definitions that adapt existing JavaScript functionality such as [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) primitives to WebAssembly is simpler and better for performance than importing it and relying on indirect function calls.

## Available WebAssembly JavaScript builtins

The below sections detail the available builtins. Other builtins are likely to be supported in the future.

### String operations

The available [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) builtins are:

- [`"wasm:js-string" "cast"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-cast)
  - : Throws an error if the provided value is not a string. Roughly equivalent to:

    ```js
    if (typeof obj !== "string") throw new WebAssembly.RuntimeError();
    ```

- [`"wasm:js-string" "compare"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-compare)
  - : Compares two string values and determines their order. Returns `-1` if the first string is [less than](../web-javascript/Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) the second, `1` if the first string is [greater than](../web-javascript/Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md) the second, and `0` if the strings are [strictly equal](../web-javascript/Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md).
- [`"wasm:js-string" "concat"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-concat)
  - : Equivalent to [String.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/concat).
- [`"wasm:js-string" "charCodeAt"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-charcodeat)
  - : Equivalent to [String.prototype.charCodeAt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/charCodeAt).
- [`"wasm:js-string" "codePointAt"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-codepointat)
  - : Equivalent to [String.prototype.codePointAt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/codePointAt).
- [`"wasm:js-string" "equals"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-equals)
  - : Compares two string values for [strict equality](../web-javascript/Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md), returning `1` if they are equal, and `0` if not.
    > [!NOTE]
    > The `"equals"` function is the only string builtin that doesn't throw for `null` inputs, so Wasm modules don't need to check for `null` values before calling it. All the other functions have no reasonable way to handle `null` inputs, so they throw for them.
- [`"wasm:js-string" "fromCharCode"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-fromcharcode)
  - : Equivalent to [String.fromCharCode()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-fromCharCode--9836a0e8b1.md).
- [`"wasm:js-string" "fromCharCodeArray"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-fromcharcodearray)
  - : Creates a string from a Wasm array of `i16` values.
- [`"wasm:js-string" "fromCodePoint"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-fromcodepoint)
  - : Equivalent to [String.fromCodePoint()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-fromCodePoint--3e27831ec8.md).
- [`"wasm:js-string" "intoCharCodeArray"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-intocharcodearray)
  - : Writes a string's char codes into a Wasm array of `i16` values.
- [`"wasm:js-string" "length"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-length)
  - : Equivalent to [String.prototype.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/length).
- [`"wasm:js-string" "substring"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-substring)
  - : Equivalent to [String.prototype.substring()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/substring).
- [`"wasm:js-string" "test"`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-test)
  - : Returns `0` if the provided value is not a string, or `1` if it is a string. Roughly equivalent to:

    ```js
    typeof obj === "string";
    ```

## How do you use builtins?

Builtins work in a similar way to functions imported from JavaScript, except that you are using standard Wasm function equivalents for performing JavaScript operations that are defined in a reserved namespace (`wasm:`). This being the case, browsers can predict and generate optimal code for them. This section summarizes how to use them.

### JavaScript API

Builtins are enabled at compile-time by specifying the `compileOptions.builtins` property as an argument when calling methods to compile and/or instantiate a module. Its value is an array of strings that identify the sets of builtins you want to enable:

```js
WebAssembly.compile(bytes, { builtins: ["js-string"] });
```

The `compileOptions` object is available to the following functions:

- [`WebAssembly.compile()`](WebAssembly-Reference-JavaScript_interface-compile_static--1be1a6c492.md)
- [`WebAssembly.compileStreaming()`](WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md)
- [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md)
- [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md)
- [`WebAssembly.validate()`](WebAssembly-Reference-JavaScript_interface-validate_static--77218678b4.md)
- The [`WebAssembly.Module()`](WebAssembly-Reference-JavaScript_interface-Module-Module--f0af266761.md) constructor

### WebAssembly module features

Over in your WebAssembly module, you can now import builtins as specified in the `compileOptions` object from the `wasm:` namespace (in this case, the [`concat()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-concat--b937f86be7.md) function; see also the [equivalent built-in definition](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-concat)):

```wat
(func $concat (import "wasm:js-string" "concat")
    (param externref externref) (result (ref extern)))
```

## Feature detecting builtins

When using builtins, type checks will be stricter than when they are not present — certain rules are imposed on the builtin imports.

Therefore, to write feature detection code for builtins you can define a module that's _invalid_ with the feature present, and _valid_ without it. You then return `true` when validation fails, to indicate support. A basic module that will achieve this is as follows:

```wat
(module
  (function (import "wasm:js-string" "cast")))
```

Without builtins, the module is valid, because you can import any function with any signature you want (in this case: no parameters and no return values). With builtins, the module is invalid, because the now-special-cased `"wasm:js-string" "cast"` function must have a specific signature (an `externref` parameter and a non-nullable `(ref extern)` return value).

You can then try validating this module with the [`validate()`](WebAssembly-Reference-JavaScript_interface-validate_static--77218678b4.md) method, but note how the result is negated with the `!` operator — remember that builtins are supported if the module is _invalid_:

```js
const compileOptions = {
  builtins: ["js-string"],
};

fetch("module.wasm")
  .then((response) => response.arrayBuffer())
  .then((bytes) => WebAssembly.validate(bytes, compileOptions))
  .then((result) => console.log(`Builtins available: ${!result}`));
```

The above module code is so short that you could just validate the literal bytes rather than downloading the module. A feature detection function could look like so:

```js
function JsStringBuiltinsSupported() {
  let bytes = new Uint8Array([
    0, 97, 115, 109, 1, 0, 0, 0, 1, 4, 1, 96, 0, 0, 2, 23, 1, 14, 119, 97, 115,
    109, 58, 106, 115, 45, 115, 116, 114, 105, 110, 103, 4, 99, 97, 115, 116, 0,
    0,
  ]);
  return !WebAssembly.validate(bytes, { builtins: ["js-string"] });
}
```

> [!NOTE]
> In many cases there are alternatives to feature detecting builtins. Another option could be to provide regular imports alongside the builtins, and supporting browsers will just ignore the fallbacks.

## Builtins example

Let's work through a basic but complete example to show how builtins are used. This example will define a function inside a Wasm module that concatenates two strings together and prints the result to the console, then export it. We will then call the exported function from JavaScript.

The example we'll be referring to uses the [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) function on the webpage to handle the compilation and instantiation; you can find this and other examples on our `webassembly-examples` repo — see [`js-builtin-examples`](https://github.com/mdn/webassembly-examples/tree/main/js-builtin-examples).

You can build up the example by following the steps below. In addition, you can [see it running live](https://mdn.github.io/webassembly-examples/js-builtin-examples/instantiate/) — open your browser's JavaScript console to see the example output.

### JavaScript

The JavaScript for the example is shown below. To test this locally, include it in an HTML page using a method of your choosing (for example, inside [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) tags, or in an external `.js` file referenced via `<script src="">`).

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

The JavaScript:

- Defines an `importObject` that specifies a function `"log"` at a namespace `"m"` to import into the Wasm module during instantiation. It's the [console.log()](../web-api/Web-API-console-log_static--e8f16ac90e.md) function.
- Defines a `compileOptions` object that includes:
  - the `builtins` property to enable string builtins.
  - the `importedStringConstants` property to enable [imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md).
- Uses [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) to fetch the Wasm module (`log-concat.wasm`), converts the response to an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) using [Response.arrayBuffer](../web-api/Web-API-Response-arrayBuffer--cfafdc0bb5.md), then compiles and instantiates the Wasm module using [`WebAssembly.instantiate()`](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md).
- Calls the `main()` function exported from the Wasm module.

### Wasm module

The text representation of our WebAssembly module code looks like this:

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

This code:

- Imports two global string constants, `"hello "` and `"world!"`, with the `"string_constants"` namespace as specified in the JavaScript. They are given names of `$h` and `$w`.
- Imports the [`concat`](https://github.com/WebAssembly/js-string-builtins/blob/main/proposals/js-string-builtins/Overview.md#wasmjs-string-concat) builtin from the `wasm:` namespace, giving it a name of `$concat` and specifying that it has two parameters and a return value.
- Imports the imported `"log"` function from the `"m"` namespace, as specified in the JavaScript `importObject` object, giving it a name of `$log` and specifying that it has a parameter. We decided to include a regular import as well as a builtin in the example, to show you how the two approaches compare.
- Defines a function that will be exported with the name `"main"`. This function calls `$log`, passing it a `$concat` call as a parameter. The `$concat` call is passed the `$h` and `$w` global string constants as parameters.

To get your local example working:

1. Save the WebAssembly module code shown above into a text file called `log-concat.wat`, in the same directory as your HTML/JavaScript.
2. Compile it into a WebAssembly module (`log-concat.wasm`) using the `wasm-as` tool, which is part of the [Binaryen library](https://github.com/WebAssembly/binaryen) (see the [build instructions](https://github.com/WebAssembly/binaryen?tab=readme-ov-file#building)). You'll need to run `wasm-as` with reference types and garbage collection (GC) enabled for these examples to compile successfully:

   ```sh
   wasm-as --enable-reference-types -–enable-gc log-concat.wat
   ```

   Or you can use the `-all` flag in place of `--enable-reference-types -–enable-gc`:

   ```sh
   wasm-as -all log-concat.wat
   ```

3. Load your example HTML page in a [supporting browser](WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md) using a [local HTTP server](../learn_web_development/Learn_web_development-Howto-Tools_and_setup-set_up_a_local_testin--5a4a9d9eca.md).

The result should be a blank webpage, with `"hello world!"` logged to the JavaScript console, generated by an exported Wasm function. The logging was done using a function imported from JavaScript, while the concatenation of the two original strings was done by a builtin.
