---
title: MDN — Signature (functions)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Signature/Function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c0ceaf4900d9dd09bfc48312083d40a95278e879bffd1d1cd0da47d7c76fb30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — Signature (functions)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Glossary-Function--85371a7081.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Method](Glossary-Method--98e0a4bee4.md) · [Object](Glossary-Object--3d53027861.md) · [Parameter](Glossary-Parameter--bc04a9af2d.md) · [Type](Glossary-Type--0230e2b07a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Signature/Function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/signature/function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/signature/function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **function signature** (or _type_ signature, or _method_ signature) defines input and output of [functions](Glossary-Function--85371a7081.md) or [methods](Glossary-Method--98e0a4bee4.md).

A signature can include:

- [parameters](Glossary-Parameter--bc04a9af2d.md) and their [types](Glossary-Type--0230e2b07a.md)
- a return value and type
- [exceptions](https://developer.mozilla.org/en-US/docs/Glossary/Exception) that might be thrown or passed back
- information about the availability of the method in an [object-oriented](https://developer.mozilla.org/en-US/docs/Glossary/OOP) program (such as the keywords `public`, `static`, or `prototype`).

## In depth

### Signatures in JavaScript

[JavaScript](Glossary-JavaScript--f7bd363848.md) is a _loosely typed_ or a _dynamic_ language. That means you don't have to declare the type of a variable ahead of time. The type will get determined automatically while the program is being processed. A signature in JavaScript can still give you some information about the method:

```js
MyObject.prototype.myFunction(value);
```

- The method is installed on an [object](Glossary-Object--3d53027861.md) called `MyObject`.
- The method is installed on the `prototype` of `MyObject` (thus it is an [instance method](Glossary-Method--98e0a4bee4.md)) as opposed to being a [static method](https://developer.mozilla.org/en-US/docs/Glossary/static%20method).
- The name of the method is `myFunction`.
- The method accepts one parameter, which is called `value` and is not further defined.

### Signatures in Java

In [Java](https://developer.mozilla.org/en-US/docs/Glossary/Java), signatures are used to identify methods and classes at the level of the virtual machine code. You have to declare types of variables in your code in order to be able to run the Java code. Java is _strictly typed_ and will check any parameters at compilation time if they are correct.

```java
public static void main(String[] args)
```

- The `public` keyword is an access modifier and indicates that this method can be called by any object.
- The `static` keyword indicates that this method is a class method as opposed to being an instance method.
- The `void` keyword indicates that this method has no return value.
- The name of the method is `main`.
- The method accepts one parameter of type String Array. It is named `args`.

## See also

- [Java internal type signatures](https://en.wikipedia.org/wiki/Type_signature#Java) on Wikipedia
