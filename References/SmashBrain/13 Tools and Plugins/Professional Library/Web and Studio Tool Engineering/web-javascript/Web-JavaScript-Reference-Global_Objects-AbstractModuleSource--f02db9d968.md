---
title: MDN — AbstractModuleSource
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AbstractModuleSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21c56ea4c03e6dc4ec380ee2da660ed1af14bb2e1e50f0d5deb726792e733215
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — AbstractModuleSource

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md) · [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) · [WebAssembly.Module](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AbstractModuleSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/abstractmodulesource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/abstractmodulesource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AbstractModuleSource`
- spec-urls: `https://tc39.es/proposal-source-phase-imports/#sec-module-source-objects`

## Reference text

An **_AbstractModuleSource_** object represents the compiled source of a module obtained with [`import source`](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md) or [`import.source()`](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md). There is no directly visible `AbstractModuleSource` constructor.

## Description

The `AbstractModuleSource` constructor (often referred to as `%AbstractModuleSource%` to indicate its "intrinsicness", since it does not correspond to any global exposed to a JavaScript program) serves as the superclass of all module source subclasses, providing a common interface of utility methods. This constructor is not directly exposed: there is no global `AbstractModuleSource` property. It is only accessible through `Object.getPrototypeOf(moduleSourceObject.constructor)` and similar.

### AbstractModuleSource objects

- [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)

JavaScript module source objects will be added by the [ECMAScript Module Phase Imports](https://github.com/tc39/proposal-esm-phase-imports) proposal.

## Constructor

This object cannot be instantiated directly — attempting to construct it with `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

```js
import source modSource from "./module.wasm";

new (Object.getPrototypeOf(modSource.constructor))();
// TypeError: Abstract class AbstractModuleSource not directly constructable
```

Instead, obtain a module source object using `import source`, `import.source()`, or a concrete module type's API, such as `WebAssembly.Module()`. These mechanisms do not call the abstract constructor.

## Instance properties

These properties are defined on `AbstractModuleSource.prototype` and shared by all `AbstractModuleSource` subclass instances.

- [AbstractModuleSource.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. `AbstractModuleSource.prototype.constructor` is the hidden `AbstractModuleSource` constructor function, but each module source subclass also defines its own `constructor` property.
- `AbstractModuleSource.prototype[Symbol.toStringTag]`
  - : The initial value of the [`AbstractModuleSource.prototype[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is a getter that returns a string based on the constructor's identity, such as `"WebAssembly.Module"` or `"ModuleSource"`. It returns `undefined` if the `this` value is not an instance of one of the module source subclasses. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AbstractModuleSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AbstractModuleSource)

## See also

- [`WebAssembly.Module`](../webassembly/WebAssembly-Reference-JavaScript_interface-Module--ad5806d96c.md)
- [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md)
- [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md)
