---
title: MDN — import.meta
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 931ca41faac3c1b0a54788e6e60002d44e06eb0761638b1778f09f6fcb172b35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 486
---

# MDN — import.meta

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: location property](../web-api/Web-API-Window-location--ecdb89d87d.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) · [import.meta.resolve()](Web-JavaScript-Reference-Operators-import-meta-resolve--fbd51084da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import.meta/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import.meta/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.import_meta`

## Reference text

The **`import.meta`** meta-property exposes context-specific metadata to a JavaScript module. It contains information about the module, such as the module's URL.

## Syntax

```js-nolint
import.meta
```

### Value

The `import.meta` object is created by the host environment, as an extensible [`null`-prototype](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) object where all properties are writable, configurable, and enumerable. The spec doesn't specify any properties to be defined on it, but hosts usually implement the following properties:

- `url`
  - : The full URL to the module, includes query parameters and/or hash (following the `?` or `#`). In browsers, this is either the URL from which the script was obtained (for external scripts), or the URL of the containing document (for inline scripts). In Node.js, this is the file path (including the `file://` protocol).
- [`resolve`](Web-JavaScript-Reference-Operators-import-meta-resolve--fbd51084da.md)
  - : Resolves a module specifier to a URL using the current module's URL as base.

## Description

The `import.meta` syntax consists of the keyword `import`, a dot, and the identifier `meta`. Because `import` is a [reserved word](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), not an identifier, this is not a [property accessor](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md), but a special expression syntax.

The `import.meta` meta-property is available in JavaScript modules; using `import.meta` outside of a module (including [direct `eval()`](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) within a module) is a syntax error.

## Examples

### Passing query parameters

Using query parameters in the `import` specifier allows module-specific argument passing, which may be complementary to reading parameters from the application-wide [`window.location`](../web-api/Web-API-Window-location--ecdb89d87d.md) (or on Node.js, through `process.argv`). For example, with the following HTML:

```html
<script type="module">
  import "./index.mjs?someURLInfo=5";
</script>
```

The `index.mjs` module is able to retrieve the `someURLInfo` parameter through `import.meta`:

```js
// index.mjs
new URL(import.meta.url).searchParams.get("someURLInfo"); // 5
```

The same applies when a module imports another:

```js
// index.mjs
import "./index2.mjs?someURLInfo=5";

// index2.mjs
new URL(import.meta.url).searchParams.get("someURLInfo"); // 5
```

The ES module implementation in Node.js supports resolving module specifiers containing query parameters (or the hash), as in the latter example. However, you cannot use queries or hashes when the module is specified through the CLI command (like `node index.mjs?someURLInfo=5`), because the CLI entrypoint uses a more CommonJS-like resolution mode, treating the path as a file path rather than a URL. To pass parameters to the entrypoint module, use CLI arguments and read them through `process.argv` instead (like `node index.mjs --someURLInfo=5`).

### Resolving a file relative to the current one

In Node.js CommonJS modules, there's a `__dirname` variable that contains the absolute path to the folder containing current module, which is useful for resolving relative paths. However, ES modules cannot have contextual variables except for `import.meta`. Therefore, to resolve a relative file you can use `import.meta.url`. Note that this uses URLs rather than filesystem paths.

Before (CommonJS):

```js
const fs = require("fs/promises");
const path = require("path");

const filePath = path.join(__dirname, "someFile.txt");
fs.readFile(filePath, "utf8").then(console.log);
```

After (ES modules):

```js
import fs from "node:fs/promises";

const fileURL = new URL("./someFile.txt", import.meta.url);
fs.readFile(fileURL, "utf8").then(console.log);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta)

## See also

- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
- [export](Web-JavaScript-Reference-Statements-export--73a3c36598.md)
