---
title: MDN — import.meta.resolve()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta/resolve
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 090f93073ac47295133530cdb883f0746510912272e601ecec5836f89786a6fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 899
---

# MDN — import.meta.resolve()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ServiceWorker](../web-api/Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerContainer: register() method](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md) · [SharedWorker](../web-api/Web-API-SharedWorker--7e151cc5c5.md) · [URL: URL() constructor](../web-api/Web-API-URL-URL--35028ff790.md) · [Worker: Worker() constructor](../web-api/Web-API-Worker-Worker--4ec6c69720.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta/resolve) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import.meta/resolve/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/import.meta/resolve/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.import_meta.resolve`

## Reference text

**`import.meta.resolve()`** is a built-in function defined on the [`import.meta`](Web-JavaScript-Reference-Operators-import-meta--e59b573cba.md) object of a JavaScript module that resolves a module specifier to a URL using the current module's URL as base.

## Syntax

```js-nolint
import.meta.resolve(moduleName)
```

### Parameters

- `moduleName`
  - : A string that specifies a potentially importable module. This may be a relative path (such as `"./lib/helper.js"`), a bare name (such as `"my-module"`), or an absolute URL (such as `"https://example.com/lib/helper.js"`).

### Return value

Returns a string corresponding to the path that would be imported if the argument were passed to [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md).

## Description

`import.meta.resolve()` allows a script to access the _module specifier resolution_ algorithm for a name, like this:

```js
// Script at https://example.com/main.js

const helperPath = import.meta.resolve("./lib/helper.js");
console.log(helperPath); // "https://example.com/lib/helper.js"
```

Note that `import.meta.resolve()` only performs resolution and does not attempt to load or import the resulting path. Therefore, its return value is the same _regardless of whether the returned path corresponds to a file that exists, and regardless of whether that file contains valid code for a module_. This allows `import.meta.resolve()` to be a _synchronous_ operation.

It is different from [dynamic import](Web-JavaScript-Reference-Operators-import--300ba3cd57.md), because although both accept a module specifier as the first argument, `import.meta.resolve()` returns the path that _would be imported_ without making any attempt to access that path. Therefore, the following two are effectively the same code:

```js
// Approach 1
console.log(await import("./lib/helper.js"));

// Approach 2
const helperPath = import.meta.resolve("./lib/helper.js");
console.log(await import(helperPath));
```

However, even if `"./lib/helper.js"` cannot be successfully imported, the second snippet will not encounter an error until it attempts to perform the import on line 2.

### Bare module names

You can pass a bare module name (also known as a bare module specifier) to `import.meta.resolve()`, as long as module resolution is defined for the name. For example, you can define this using an [import map](Web-JavaScript-Guide-Modules--92a75f8890.md) inside a browser:

```html
<!-- index.html -->
<script type="importmap">
  {
    "imports": {
      "my-module": "./modules/my-module/index.js"
    }
  }
</script>

<script type="module">
  const moduleEntryPath = import.meta.resolve("my-module");
  console.log(moduleEntryPath);
</script>
```

Again, since this snippet does not try to import `moduleEntryPath` — neither does the import map — it prints the resolved URL regardless of whether `./modules/my-module/index.js` actually exists.

### Comparison with new URL()

The [`URL()`](../web-api/Web-API-URL-URL--35028ff790.md) constructor accepts a second _base URL_ argument. When the first argument is a relative path and the base URL is [`import.meta.url`](Web-JavaScript-Reference-Operators-import-meta--e59b573cba.md), the effect is similar to `import.meta.resolve()`.

```js
const helperPath = new URL("./lib/helper.js", import.meta.url).href;
console.log(helperPath);
```

This is also a useful replacement syntax when targeting older browsers. However, there are some differences:

- `import.meta.resolve()` returns a string, while `new URL()` returns a `URL` object. It is possible to use [`href`](https://developer.mozilla.org/en-US/docs/Web/API/URL/href) or [`toString()`](https://developer.mozilla.org/en-US/docs/Web/API/URL/toString) on the constructed `URL`, but this may still not produce the exact same result in some JavaScript environments or when using tools like bundlers to statically analyze the code.
- `import.meta.resolve()` is aware of additional resolution configurations, such as resolving bare module names using import maps, as described above. `new URL()` is not aware of import maps and treats bare module names as relative paths (i.e., `new URL("my-module", import.meta.url)` means `new URL("./my-module", import.meta.url)`).

Some tools recognize `new URL("./lib/helper.js", import.meta.url).href` as a dependency on `"./lib/helper.js"` (similar to an import), and take this into account for features like bundling, rewriting imports for moved files, "go to source" functionality, etc. However, since `import.meta.resolve()` is less ambiguous and specifically designed to indicate a module path resolution dependency, you should use `import.meta.resolve(moduleName)` instead of `new URL(moduleName, import.meta.url)` for these use cases wherever possible.

### Not an ECMAScript feature

`import.meta.resolve()` is not specified or documented as part of the [ECMAScript specification](Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md) for JavaScript modules. Instead, the specification defines [the `import.meta` object](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-ImportMeta) but [leaves all its properties as "host-defined"](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-hostgetimportmetaproperties). The WHATWG HTML standard picks up where the ECMAScript standard leaves off, and [defines `import.meta.resolve`](https://html.spec.whatwg.org/multipage/webappapis.html#hostgetimportmetaproperties) using its [module specifier resolution](https://html.spec.whatwg.org/multipage/webappapis.html#resolve-a-module-specifier).

This means that `import.meta.resolve()` is not required to be implemented by all conformant JavaScript implementations. However, `import.meta.resolve()` may also be available in non-browser environments:

- Deno implements [compatibility with browser behavior](https://docs.deno.com/api/node/module/#ImportMeta.methods).
- Node.js also implements [the `import.meta.resolve()` function](https://nodejs.org/docs/latest/api/esm.html#importmetaresolvespecifier), but adds an additional `parent` parameter if you use the `--experimental-import-meta-resolve` flag.

## Examples

### Resolve a path for the Worker() constructor

`import.meta.resolve()` is particularly valuable for APIs that take a path to a script file as an argument, such as the [`Worker()`](../web-api/Web-API-Worker-Worker--4ec6c69720.md) constructor:

```js
// main.js
const workerPath = import.meta.resolve("./worker.js");
const worker = new Worker(workerPath, { type: "module" });
worker.addEventListener("message", console.log);
```

```js
// worker.js
self.postMessage("hello!");
```

This is also useful to calculate paths for other workers, such as [service workers](../web-api/Web-API-ServiceWorker--f41532192a.md) and [shared workers](../web-api/Web-API-SharedWorker--7e151cc5c5.md). However, if you are using a relative path to calculate the URL of a service worker, keep in mind that the directory of the resolved path determines its [registration scope](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope) by default (although a different scope can be specified [during registration](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta/resolve)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta/resolve)

## See also

- [`import`](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
- [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
- [`import.meta`](Web-JavaScript-Reference-Operators-import-meta--e59b573cba.md)
