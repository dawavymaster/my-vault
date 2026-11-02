---
title: 'MDN — SyntaxError: await is only valid in async functions, async generators
  and modules'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_await
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d159183dbf2fd37a18db5a0865bd8cf0e0d13ef619fe3b53f4811b1d905e0bbe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — SyntaxError: await is only valid in async functions, async generators and modules

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [Using promises](Web-JavaScript-Guide-Using_promises--2d66f58d30.md) · [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) · [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Bad_await) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_await/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/bad_await/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "await is only valid in async functions, async generators and modules" occurs when an [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) expression is used outside of [async functions](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) or [modules](Web-JavaScript-Guide-Modules--92a75f8890.md) or other async contexts.

## Message

```plain
SyntaxError: await is only valid in async functions and the top level bodies of modules (V8-based)
SyntaxError: await is only valid in async functions, async generators and modules (Firefox)
SyntaxError: Unexpected identifier (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError).

## What went wrong?

JavaScript execution is never blocking: an `await` can never block the execution of the program. Instead, it pauses the execution of the surrounding async task, while allowing other tasks to continue running. Therefore, `await` cannot be used in sync tasks, such as functions, generator functions, or top level of scripts. It is not always apparent whether the current file is a script or a module — see the [Modules guide](Web-JavaScript-Guide-Modules--92a75f8890.md) for more information.

## Examples

### Top-level await

You cannot use `await` at the top level of a script:

```html example-bad
<script>
  await fetch("https://example.com");
  // SyntaxError: await is only valid in async functions, async generators and modules
</script>
```

Instead, make the script a module:

```html example-good
<script type="module">
  await fetch("https://example.com");
</script>
```

### Async callbacks

You cannot use `await` in a sync callback:

```js-nolint example-bad
urls.forEach((url) => {
  await fetch(url);
  // SyntaxError: await is only valid in async functions, async generators and modules
});
```

Instead, make the callback async. See more explanation in the [Using promises guide](Web-JavaScript-Guide-Using_promises--2d66f58d30.md).

```js example-good
Promise.all(
  urls.map(async (url) => {
    await fetch(url);
  }),
);
```

## See also

- [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)
