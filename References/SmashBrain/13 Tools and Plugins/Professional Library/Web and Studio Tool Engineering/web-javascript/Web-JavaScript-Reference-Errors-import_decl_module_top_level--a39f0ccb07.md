---
title: 'MDN — SyntaxError: import declarations may only appear at top level of a module'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/import_decl_module_top_level
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f68bd7231978d751a3a840cabc1da0af50a6190fafad1c1ae5c4a674527166df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 394
---

# MDN — SyntaxError: import declarations may only appear at top level of a module

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using Web Workers](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) · [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/import_decl_module_top_level) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/import_decl_module_top_level/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/import_decl_module_top_level/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "import declarations may only appear at top level of a module" occurs when an import declaration is not at the top level of a module. This might be because the import declaration is nested in other constructs (functions, blocks, etc.), or more often because the current file is not treated as a module.

## Message

```plain
SyntaxError: Cannot use import statement outside a module (V8-based)
SyntaxError: import declarations may only appear at top level of a module (Firefox)
SyntaxError: Unexpected identifier 'x'. import call expects one or two arguments. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

You may have an `import` declaration that's nested in another construct, such as a function or a block. The `import` declaration must be at the top level of the module. If you want to conditionally import a module, or lazily import it on demand, use [dynamic import](Web-JavaScript-Reference-Operators-import--300ba3cd57.md) instead.

If the `import` is already at the top level of the code, it may be because the file is not interpreted as a module. Runtimes require external hints to determine whether a file is a module or not, and here are several ways to provide such hints:

- If the file is directly loaded from HTML, make sure the [`<script>`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) tag has the `type="module"` attribute.
- If the file is run in Node, make sure either the file has the `.mjs` extension, or the closest `package.json` file has the `"type": "module"` field.
- If the file is run as a [worker](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md), make sure you call the `Worker()` constructor with the `type: "module"` option.
- Import this file from another module.

One other cause might be when you are writing `import` with a compiler (such as TypeScript) and you accidentally ran the source file. Since `import` declarations usually appear at the very start of the program, they are the first thing the parser sees and then complains about. Make sure to compile the source file and execute the compiled file instead.

## Examples

### Conditional imports

You cannot use `import` inside other constructs, like you might do in Python.

```js example-bad
if (writeOutput) {
  import fs from "fs"; // SyntaxError
}
```

Either move the `import` to the top level, or use dynamic import.

```js example-good
if (writeOutput) {
  import("fs").then((fs) => {
    // use fs
  });
}
```

### Importing in a non-module script

If you are loading the script from HTML, make sure to add the `type="module"` attribute to the `<script>` tag.

```html
<script type="module" src="main.js"></script>
```

If for some reason you cannot migrate the script to a module, you can use dynamic import.

```js example-good
async function main() {
  const myModule = await import("./my-module.js");
  // use myModule
}

main();
```

## See also

- [Using modules](Web-JavaScript-Guide-Modules--92a75f8890.md)
- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
- [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
