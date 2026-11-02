---
title: MDN — import.defer()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/defer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28546045f0b1288cd5e83db379342288131077b4c09e95bc5422fd3a42832e23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
upstream_status:
- experimental
---

# MDN — import.defer()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) · [import defer](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/defer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import/defer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import/defer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.import.defer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/defer)

The **`import.defer()`** syntax behaves like regular [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) syntax, except that it results in a [deferred module namespace object](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md). The module and its dependencies are fetched and linked up front, but their synchronous evaluation is deferred until the namespace's properties are accessed.

For more information about deferred evaluation, including its interaction with top-level `await`, see the [`import defer`](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md) declaration form.

## Syntax

```js-nolint
import.defer(moduleName)
import.defer(moduleName, options)
```

`import.defer()` is special syntax (a "meta property"), not a method on an `import` object.

### Parameters

See [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md).

### Return value

Returns a promise that fulfills with a [deferred module namespace object](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md) after the module graph is loaded and linked, and any eagerly evaluated [top-level `await` dependencies](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md) have finished evaluating.

Like regular [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md), the promise rejects if the module or its dependencies cannot be loaded, parsed, or linked. It also rejects if an eagerly evaluated module throws. Errors from evaluation that remains deferred are instead thrown synchronously by the namespace operation that triggers evaluation.

## Examples

### Using import.defer()

> [!NOTE]
> It's guaranteed that awaiting the resulting promise never accidentally calls an exported `then` method—a gotcha associated with the [regular module namespace object](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)—because the deferred module namespace object never exposes a property called `then`.

```js
const ts = await import.defer("typescript");

function compilePath(path) {
  // Evaluation of the typescript module subgraph starts here
  const program = ts.createProgram([path], {});
}
```

Never immediately destructure the returned namespace, because it triggers evaluation:

```js example-bad
const { createProgram } = await import.defer("typescript");
// The typescript module has now been evaluated.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/defer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import/defer)

## See also

- [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) guide
- [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
- [import defer](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md)
