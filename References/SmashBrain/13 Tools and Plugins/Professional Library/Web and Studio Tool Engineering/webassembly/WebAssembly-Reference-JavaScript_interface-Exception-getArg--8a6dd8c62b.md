---
title: MDN — WebAssembly.Exception.prototype.getArg()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/getArg
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30b79cbedca59a672c574a1d2c9a46fabf090ddcc4b3c40784b2214b23a829e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — WebAssembly.Exception.prototype.getArg()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [WebAssembly.Exception](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/getArg) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/getarg/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/exception/getarg/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instance-method`
- browser-compat: `webassembly.api.Exception.getArg`

## Reference text

The **`getArg()`** method of the [`Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) object can be used to get the value of a specified item in the exception's data arguments.

## Syntax

```js-nolint
getArg(exceptionTag, index)
```

### Parameters

- `exceptionTag`
  - : A [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) that must match the tag associated with this exception.
- `index`
  - : The index of the value in the data arguments to return.

### Return value

The value of the argument at `index`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The tags don't match; the exception was not created with the tag passed to the method.
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : The value of the `index` parameter is greater than or equal to the number of fields in the data.

## Description

The `getArg()` method accepts a [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) as a parameter and will only succeed if the thrown `Exception` was created using the same tag, otherwise it will throw a `TypeError`.
This ensures that the exception can only be read if the calling code has access to the tag.
Tags that are neither imported into nor exported from the WebAssembly code are internal, and their associated exceptions cannot be queried using this method.

> [!NOTE]
> It is not enough that the tag has an identical sequence of data types — it must have the same _identity_ (be the same tag) as was used to create the exception.

## Examples

### Getting exception values from an imported tag

Consider the following WebAssembly code, which is assumed to be compiled to a file called `example.wasm`.
This imports a tag, which it refers to internally as `$tagname`, and exports a method `run` that can be called by external code to throw an exception using the tag.

```wat
(module
  ;; import tag that will be referred to here as $tagname
  (import "extmod" "exttag" (tag $tagname (param i32)))

  ;; $throwException function throws i32 param as a $tagname exception
  (func $throwException (param i32)
    local.get 0
    throw $tagname
  )

  ;; Exported function "run" that calls $throwException
  (func (export "run")
    i32.const 1
    call $throwException
  )
)
```

The code below calls [`WebAssembly.instantiateStreaming`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) to import the `example.wasm` file, passing in an import object (`importObject`) that includes a new [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) named `tagToImport`.
The import object defines an object with properties that match the `import` statement in the WebAssembly code.

Once the file is instantiated, the code calls the exported WebAssembly `run()` method, which will immediately throw an exception.

```js
const tagToImport = new WebAssembly.Tag({ parameters: ["i32"] });

// Note: the import object properties match the import statement in WebAssembly code!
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
    console.log(`getArg 0 : ${e.getArg(tagToImport, 0)}`);
  });

/* Log output
example.js:40 WebAssembly.Exception: wasm exception
example.js:41 getArg 0 : 1
*/
```

The code catches the exception and uses `getArg()` to print the value at the first index.
In this case, the value is `1`.

### Getting exception values from an exported tag

The process for using an exported tag is very similar to that shown in the previous section.
Here is the same WebAssembly module, simply replacing the import with an export.

```wat
(module
  ;; Export tag giving it external name: "exptag"
  (tag $tagname (export "exptag") (param i32))

  (func $throwException (param i32)
    local.get 0
    throw $tagname
  )

  (func (export "run")
    i32.const 1
    call $throwException
  )
)
```

The JavaScript is similar too. In this case, we have no imports; instead, we get the exported tag and use that to get the argument.
We also test that we have the right tag using the [`is()` method](WebAssembly-Reference-JavaScript_interface-Exception-is--40e17e0cc6.md).

```js
let tagExportedFromWasm;

WebAssembly.instantiateStreaming(fetch("example.wasm"))
  .then((obj) => {
    // Import the tag using its name from the WebAssembly module
    tagExportedFromWasm = obj.instance.exports.exptag;
    console.log(obj.instance.exports.run());
  })
  .catch((e) => {
    console.error(e);
    // If the tag is correct, get the value
    if (e.is(tagExportedFromWasm)) {
      console.log(`getArg 0 : ${e.getArg(tagExportedFromWasm, 0)}`);
    }
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/getArg)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Exception/getArg)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
