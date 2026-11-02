---
title: MDN — import source
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import/source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 276e57eec0f9936d9be96ce95108c1ba0f536f2ece9493079b222bef00b6031b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1226
upstream_status:
- experimental
---

# MDN — import source

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) · [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) · [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import/source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/import/source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/import/source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.statements.import.import_source`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import/source)

The **`import source`** declaration is similar to the regular [`import`](Web-JavaScript-Reference-Statements-import--c86a159b3c.md) declaration, except that it results in an object that represents the module's compiled source code. The module is fetched and compiled, but its dependencies are not loaded and it is not linked or evaluated. It can be imperatively evaluated later, such as by using [dynamic import](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) or [`WebAssembly.instantiate()`](../webassembly/WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md).

To use `import source`, the target module must be of a kind that supports source phase imports. Currently, only WebAssembly modules support source phase imports, and result in [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) objects. JavaScript module source objects will be added by the [ECMAScript Module Phase Imports](https://github.com/tc39/proposal-esm-phase-imports) proposal.

## Syntax

```js-nolint
import source x from "module-name";
```

- `x`
  - : Name that will refer to the module source object. Must be a valid JavaScript identifier.
- `module-name`
  - : The module to import from. Handled the same way as the [`module-name`](Web-JavaScript-Reference-Statements-import--c86a159b3c.md) in regular `import` declarations.

[Import attributes](Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md) are also supported, using a `with` clause after the module specifier.

`source` is not a reserved word. For example, `import source from "./module.js"` is still a regular default import whose local binding is named `source`.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the target module does not support source phase imports.

## Description

By default, the `import` declaration performs many tasks at once: resolving the module specifier, fetching the module source code, parsing (potentially discovering transitive dependencies), linking, and evaluating it. This form of eager evaluation is not always desirable, especially when the module source code is intended to be evaluated in some other context, such as a worker thread.

The _import phase modifier_ allows the module import process to stop at a particular phase. By adding `source` after `import`, the source code is parsed and compiled but remains unlinked and unevaluated. The source import does not load the module's transitive dependencies.

Traditionally, the only way to run a part of the pipeline was to manually implement the entirety of it. For example, with WebAssembly, you first use [`fetch()`](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) to retrieve the module's binary bytes, and later compile them using [`WebAssembly.compile()`](../webassembly/WebAssembly-Reference-JavaScript_interface-compile_static--1be1a6c492.md), or compile the response stream using [`WebAssembly.compileStreaming()`](../webassembly/WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md), into a `WebAssembly.Module` object.

```js
const myModuleSource = await WebAssembly.compileStreaming(
  fetch("./my-module.wasm"),
);
```

This kind of manual workflow is problematic for several reasons:

- It involves too much low-level manipulation, which may be inconsistent with the default module loader's behavior, such as caching, HTTP header settings, and module specifier resolution.
- It is imperative, making it difficult to reason about the module's dependencies and their evaluation order, especially for bundlers or other analysis tools.
- Userland evaluation of the raw source code is incompatible with strict [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) settings.

Using source phase imports avoids these problems.

```js
import source myModuleSource from "./my-module.wasm";
```

The object obtained from this import is an instance of a subclass of [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md). Each module type that supports source phase imports defines its own subclass. For WebAssembly, the subclass is [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md). This object is cached for the specific module so that later source imports of the same specifier return the exact same object.

Unlike [`import defer`](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md), using source import also defers linking. Linking up front lets the module loader resolve dependencies, catching missing dependencies or invalid imports before the module is used. Leaving the module unlinked avoids loading dependencies you may not need and allows you to control how it is instantiated. For example, you can instantiate a source-imported WebAssembly module multiple times with different imports, or send it to a worker for instantiation there.

Unlike [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md), the source-imported module is fetched and compiled up front without evaluating it. `import source` also enjoys most benefits of a static declaration, such as better static analysis.

Note that only the "default import" syntax is supported. You cannot use `import source { property } from "./my-module.wasm"`, etc.

### Importing WebAssembly source

For WebAssembly, you supply the imported values when instantiating the module:

```js
import source myModuleSource from "./my-module.wasm";

const instance = await WebAssembly.instantiate(myModuleSource, {
  env: { log: console.log },
});
const { exports } = instance;
```

Unlike an ordinary WebAssembly module import, this creates a new instance with the imports you provide, rather than using the cached instance linked by the module loader. Its `exports` object is not a JavaScript module namespace object. For example, WebAssembly globals are exposed as `WebAssembly.Global` objects through `instance.exports`, whereas the ESM integration exposes their values to JavaScript importers.

> [!NOTE]
> Support for source phase imports of WebAssembly does not imply support for ordinary WebAssembly module imports. A host may support `import source mod from "./mod.wasm"` while rejecting `import * as ns from "./mod.wasm"`.

Source imports use the host's module loader, including its compilation settings. They are not necessarily equivalent to calling `WebAssembly.compileStreaming()` with default options. For example, [Node.js enables JavaScript string builtins for Wasm imports](https://nodejs.org/api/esm.html#javascript-string-builtins) and rejects reserved import and export names. Use the direct WebAssembly compilation APIs when you need custom compilation options.

### Importing JavaScript source

For JavaScript (assuming the proposed `import(moduleSource)` support, also in [ECMAScript Module Phase Imports](https://github.com/tc39/proposal-esm-phase-imports)):

```js
import * as namespace from "./my-module.js";

// Is equivalent to:

import source myModuleSource from "./my-module.js";

const namespace = await import(myModuleSource);
```

### Caching semantics

The modifier applies to an import, not to the module itself. If another part of the application imports the same module without `source`, the module is evaluated as usual. Both forms share the same module state, and the module's code executes at most once. Changing the import phase does not create a separate module in the cache:

```js
import * as x from "foo";
import source xSource from "foo";

console.log((await import(xSource)) === x); // true
```

> [!NOTE]
> This cached instance is reused when you use `import()`, but not when you manually instantiate WebAssembly. Each call to `WebAssembly.instantiate(modSource, imports)` or `new WebAssembly.Instance(modSource, imports)` creates a new instance and runs its initialization, including any start function. In contrast, `WebAssembly.compileStreaming()` only compiles; it does not execute the module or use the ESM module cache.

In contrast, [import attributes](Web-JavaScript-Reference-Statements-import-with--0ba78b3ade.md) can affect module identity. For example, in a host that supports text modules, these two declarations request different module types:

```js
import * as mod from "./module.js";
import text from "./module.js" with { type: "text" };
```

The two imports are considered to be from different modules that happen to share the same string specifier (on the web, they will be requested with different HTTP headers). The supported attributes and their effects on loading and module identity are defined by the host.

## Examples

### Instantiating a module with different imports

Suppose `counter.wasm` imports an immutable `i32` global named `initial` from `env`, initializes an internal counter from it, and exports a function named `increment`. You can reuse its compiled source with different imports and independent internal counters:

```js
import source counterSource from "./counter.wasm";

const first = await WebAssembly.instantiate(counterSource, {
  env: { initial: 0 },
});
const second = await WebAssembly.instantiate(counterSource, {
  env: { initial: 100 },
});

console.log(first.exports.increment()); // 1
console.log(first.exports.increment()); // 2
console.log(second.exports.increment()); // 101
```

Each instance has its own internal state, although explicitly imported memories, tables, or other mutable objects can be shared between instances. You can also [send the compiled source to a worker](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) for instantiation there.

### Exporting a module source

There is no `export source` syntax (see [`export`](Web-JavaScript-Reference-Statements-export--73a3c36598.md) for more information). You can import a module source and then export its binding without instantiating or evaluating the module:

```js
// -- sources.js --
import source counterSource from "./counter.wasm";

export { counterSource };
```

```js
// -- main.js --
import { counterSource } from "./sources.js";

const instance = new WebAssembly.Instance(counterSource, {
  env: { initial: 0 },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import/source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import/source)

## See also

- [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) guide
- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
- [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md)
- [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md)
