---
title: MDN — import.source()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 842893d81bbb34b8e548d6aca90066889bab374eaf1e0cb909084de279789eea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
upstream_status:
- experimental
---

# MDN — import.source()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) · [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) · [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) · [WebAssembly.Module](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) · [WebAssembly.instantiate()](../webassembly/WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import/source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import/source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.import.import_source`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/source)

The **`import.source()`** syntax behaves like regular [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) syntax, except that it results in an object that represents the module's compiled source code. The module is fetched and compiled, but its dependencies are not loaded and it is not linked or evaluated. It can be imperatively evaluated later, such as by using [dynamic import](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) or [`WebAssembly.instantiate()`](../webassembly/WebAssembly-Reference-JavaScript_interface-instantiate_static--89aed16b37.md).

To use `import.source()`, the target module must be of a kind that supports source phase imports. Currently, only WebAssembly modules support source phase imports, and result in [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md) objects. JavaScript module source objects will be added by the [ECMAScript Module Phase Imports](https://github.com/tc39/proposal-esm-phase-imports) proposal.

For more information about the semantics of source phase imports, see the [`import source`](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) declaration form.

## Syntax

```js-nolint
import.source(moduleName)
import.source(moduleName, options)
```

`import.source()` is special syntax (a "meta property"), not a method on an `import` object.

### Parameters

See [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md).

### Return value

Returns a promise that fulfills with an [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) object representing the module's compiled source after the module is loaded and compiled successfully.

Like regular [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md), the promise rejects if the module cannot be loaded or parsed. It also rejects with a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) if the module type does not support source phase imports. The import does not load dependencies, link, or evaluate the module, so errors from those later steps are not reported.

## Examples

### Using import.source()

```js
const myModuleSource = await import.source("./my-module.wasm");

const instance = await WebAssembly.instantiate(myModuleSource, {
  env: { log: console.log },
});
const { exports } = instance;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/source)

## See also

- [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) guide
- [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
- [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md)
- [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md)
