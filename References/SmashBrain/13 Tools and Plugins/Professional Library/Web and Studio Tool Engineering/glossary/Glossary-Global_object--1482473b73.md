---
title: MDN — Global object
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Global_object
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8f671cb47c1097ff56d5ad95a26709b8f47dffa5ca02008f99fed73b1737c6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — Global object

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object](Glossary-Object--3d53027861.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: window property](../web-api/Web-API-Window-window--7e6ad3ede4.md) · [Worker](../web-api/Web-API-Worker--631c914a06.md) · [WorkerGlobalScope](../web-api/Web-API-WorkerGlobalScope--22f2def4ea.md) · [globalThis](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Global_object) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/global_object/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/global_object/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **global object** in JavaScript is an [object](Glossary-Object--3d53027861.md) which represents the [global scope](https://developer.mozilla.org/en-US/docs/Glossary/global%20scope).

> [!NOTE]
> _Globally available objects_, which are objects in the [global scope](https://developer.mozilla.org/en-US/docs/Glossary/global%20scope), are sometimes also referred to as global objects, but strictly speaking, there is only one global object per environment.

In each JavaScript environment, there's always a global object defined. The global object's interface depends on the execution context in which the script is running. For example:

- In a web browser, any code which the script doesn't specifically start up as a background task has a [Window](../web-api/Web-API-Window--0813be973f.md) as its global object. This is the vast majority of JavaScript code on the Web.
- Code running in a [Worker](../web-api/Web-API-Worker--631c914a06.md) has a [WorkerGlobalScope](../web-api/Web-API-WorkerGlobalScope--22f2def4ea.md) object as its global object.
- Scripts running under [Node.js](https://developer.mozilla.org/en-US/docs/Glossary/Node.js) have an object called [`global`](https://nodejs.org/api/globals.html#globals_global) as their global object.

The [`globalThis`](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) global property allows one to access the global object regardless of the current environment.

[`var`](../web-javascript/Web-JavaScript-Reference-Statements-var--473f77edc4.md) statements and [function declarations](../web-javascript/Web-JavaScript-Reference-Statements-function--10e92f578e.md) at the top level of a script create properties of the global object. On the other hand, [let](../web-javascript/Web-JavaScript-Reference-Statements-let--3f91581b25.md) and [const](../web-javascript/Web-JavaScript-Reference-Statements-const--96a2e8d097.md) declarations never create properties of the global object.

The properties of the global object are automatically added to the [global scope](https://developer.mozilla.org/en-US/docs/Glossary/global%20scope).

In JavaScript, the global object always holds a reference to itself:

```js
console.log(globalThis === globalThis.globalThis); // true (everywhere)
console.log(window === window.window); // true (in a browser)
console.log(self === self.self); // true (in a browser or a Web Worker)
console.log(frames === frames.frames); // true (in a browser)
console.log(global === global.global); // true (in Node.js)
```

## See also

- Related glossary terms:
  - [global scope](https://developer.mozilla.org/en-US/docs/Glossary/global%20scope)
  - [object](Glossary-Object--3d53027861.md)
- [globalThis](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md)
- [Window](../web-api/Web-API-Window--0813be973f.md)
- [WorkerGlobalScope](../web-api/Web-API-WorkerGlobalScope--22f2def4ea.md)
- [Window.window](../web-api/Web-API-Window-window--7e6ad3ede4.md)
- [Window.self](https://developer.mozilla.org/en-US/docs/Web/API/Window/self)
- [Window.frames](https://developer.mozilla.org/en-US/docs/Web/API/Window/frames)
- [WorkerGlobalScope.self](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/self)
- [`global`](https://nodejs.org/api/globals.html#globals_global)
