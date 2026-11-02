---
title: 'MDN — console: dir() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/console/dir_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a2356c78380493c0837c44d58234e7ba50810fea2fca9abfffc440b1892e620
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — console: dir() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/console/dir_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/dir_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/dir_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.console.dir_static`

## Reference text

*[worker availability: see upstream page]*

The **`console.dir()`** static method displays a list of the properties of the specified JavaScript object. In browser consoles, the output is presented as a hierarchical listing with disclosure triangles that let you see the contents of child objects.

Unlike other logging methods, `console.dir()` does not attempt to pretty-print the object. For example, if you pass a DOM element to `console.dir()`, it will not be displayed like in the element inspector, but will instead show a list of properties.

[Source image: A screenshot of the Firefox console where console.dir(document.location) is run. We can see the URL of the page, followed by a block of properties. If the property is a function or an object, a disclosure triangle is prepended.](https://developer.mozilla.org/en-US/docs/Web/API/console/dir_static/console-dir.png)

In runtimes like [Node](https://developer.mozilla.org/en-US/docs/Glossary/Node.js) and [Deno](https://developer.mozilla.org/en-US/docs/Glossary/Deno), where console output goes to the terminal and is therefore not interactive, the `options` parameter provides a way to customize the way the object is presented.

## Syntax

```js-nolint
console.dir(object)
console.dir(object, options)
```

### Parameters

- `object`
  - : A JavaScript object whose properties should be printed.
- `options` *[optional]*
  - : An object with the following properties, all optional:
    - `colors` [Upstream template: non-standard_inline] *[optional]*
      - : A boolean value: if `true`, style the properties of the object according to their type. Defaults to `true`.
    - `depth` [Upstream template: non-standard_inline] *[optional]*
      - : A number representing the number of nesting levels to print when an object contains other objects or arrays. The value `null` means: print all levels. Defaults to 2.
    - `showHidden` [Upstream template: non-standard_inline] *[optional]*
      - : A boolean value: if `true`, print the object's non-enumerable and symbol properties. Defaults to `false`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/dir_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/dir_static)

## See also

- [Microsoft Edge's documentation for `console.dir()`](https://learn.microsoft.com/en-us/microsoft-edge/devtools/console/api#dir)
- [Node.js documentation for `console.dir()`](https://nodejs.org/docs/latest/api/console.html#consoledirobj-options)
- [Google Chrome's documentation for `console.dir()`](https://developer.chrome.com/docs/devtools/console/api/#dir)
