---
title: MDN — JavaScript
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 430344c865b8a74ca06815255682ed0a32433e7fa1e3ddac9a11a74ffa25bfec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 999
---

# MDN — JavaScript

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [API](../glossary/Glossary-API--8158c5fcfb.md) · [Asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) · [Core learning modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) · [JavaScript frameworks and libraries](../learn_web_development/Learn_web_development-Core-Frameworks_libraries--528708d615.md) · [Dynamic scripting with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md) · [Advanced JavaScript objects](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**JavaScript** (**JS**) is a lightweight interpreted (or [just-in-time compiled](https://developer.mozilla.org/en-US/docs/Glossary/Just_In_Time_Compilation)) programming language with [first-class functions](https://developer.mozilla.org/en-US/docs/Glossary/First-class%20Function). While it is most well-known as the scripting language for Web pages, [many non-browser environments](https://en.wikipedia.org/wiki/JavaScript#Other_usage) also use it, such as [Node.js](https://developer.mozilla.org/en-US/docs/Glossary/Node.js), [Apache CouchDB](https://couchdb.apache.org/) and [Adobe Acrobat](https://opensource.adobe.com/dc-acrobat-sdk-docs/acrobatsdk/). JavaScript is a [prototype-based](https://developer.mozilla.org/en-US/docs/Glossary/Prototype-based_programming), [garbage-collected](https://developer.mozilla.org/en-US/docs/Glossary/Garbage_collection), [dynamic](https://developer.mozilla.org/en-US/docs/Glossary/Dynamic_typing) language, supporting multiple paradigms such as imperative, functional, and object-oriented.

JavaScript's dynamic capabilities include runtime object construction, variable parameter lists, function variables, dynamic script creation (via [`eval`](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)), object introspection (via [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) and [`Object` utilities](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)), and source-code recovery (JavaScript functions store their source text and can be retrieved through [`toString()`](Web-JavaScript-Reference-Global_Objects-Function-toString--08eb0aaeec.md)).

This section is dedicated to the JavaScript language itself, and not the parts that are specific to Web pages or other host environments. For information about [APIs](../glossary/Glossary-API--8158c5fcfb.md) that are specific to Web pages, please see [Web APIs](https://developer.mozilla.org/en-US/docs/Web/API) and [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM).

The standards for JavaScript are the [ECMAScript Language Specification](https://tc39.es/ecma262/) (ECMA-262) and the [ECMAScript Internationalization API specification](https://tc39.es/ecma402/) (ECMA-402). As soon as one browser implements a feature, we try to document it. This means that cases where some [proposals for new ECMAScript features](https://github.com/tc39/proposals) have already been implemented in browsers, documentation and examples in MDN articles may use some of those new features. Most of the time, this happens between the [stages](https://tc39.es/process-document/) 3 and 4, and is usually before the spec is officially published.

Do not confuse JavaScript with the [Java programming language](https://en.wikipedia.org/wiki/Java_(programming_language)) — **JavaScript is _not_ "Interpreted Java"**. Both "Java" and "JavaScript" are trademarks or registered trademarks of Oracle in the U.S. and other countries. However, the two programming languages have very different syntax, semantics, and use.

JavaScript documentation of core language features (pure [ECMAScript](Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md), for the most part) includes the following:

- The [JavaScript guide](Web-JavaScript-Guide--4706ca351b.md)
- The [JavaScript reference](Web-JavaScript-Reference--e79955d7b9.md)

For more information about JavaScript specifications and related technologies, see [JavaScript technologies overview](Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md).

## Beginner's tutorials

Our [learn web development core modules](../learn_web_development/Learn_web_development-Core--4b4607be08.md) contain modern, up-to-date tutorials covering JavaScript fundamentals.

- [Your first website: Adding interactivity](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md)
  - : This article provides a brief tour of what JavaScript is and how to use it, aimed at people who are completely new to web development.
- [Dynamic scripting with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting--fd7e44438f.md)
  - : This module focuses on the essentials of the core JavaScript language, plus some key surrounding topics — learning these topics will give you a solid basis to work from.
- [JavaScript frameworks and libraries](../learn_web_development/Learn_web_development-Core-Frameworks_libraries--528708d615.md)
  - : JavaScript frameworks are an essential part of modern front-end web development, providing developers with tried and tested tools for building scalable, interactive web applications. Many modern companies use frameworks as a standard part of their tooling, so many front-end development jobs now require framework experience. This set of articles provides a comfortable starting point to help you begin learning frameworks.

## JavaScript guides

### Fundamental language guides

- [JavaScript Guide](Web-JavaScript-Guide--4706ca351b.md)
  - : A much more detailed guide to the JavaScript language, aimed at those with previous programming experience either in JavaScript or another language.

### Intermediate

- [Advanced JavaScript objects](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md)
  - : The object-oriented nature of JavaScript is important to understand if you want to go further with your knowledge of the language and write more efficient code, therefore we've provided this module to help you.
- [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md)
  - : In this module, we take a look at [asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) JavaScript, why it is important, and how it can be used to effectively handle potential blocking operations, such as fetching resources from a server.
- [Client-side web APIs](../learn_web_development/Learn_web_development-Extensions-Client-side_APIs--5f9c9967e0.md)
  - : Explores what APIs are, and how to use some of the most common APIs you'll come across often in your development work.
- [JavaScript language overview](Web-JavaScript-Guide-Language_overview--93d7ec5042.md)
  - : An overview of the basic syntax and semantics of JavaScript for those coming from other programming languages to get up to speed.
- [JavaScript data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
  - : Overview of available data structures in JavaScript.
- [Equality comparisons and sameness](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md)
  - : JavaScript provides three different value comparison operations: strict equality using `===`, loose equality using `==`, and the [Object.is()](Web-JavaScript-Reference-Global_Objects-Object-is--660fcdd650.md) method.
- [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md)
  - : How different methods that visit a group of object properties one-by-one handle the enumerability and ownership of properties.
- [Closures](Web-JavaScript-Guide-Closures--8690251b62.md)
  - : A closure is the combination of a function and the lexical environment within which that function was declared.

### Advanced

- [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
  - : Explanation of the widely misunderstood and underestimated prototype-based inheritance.
- [Memory Management](Web-JavaScript-Guide-Memory_management--5a65ce8083.md)
  - : Memory life cycle and garbage collection in JavaScript.

## Reference

Browse the complete [JavaScript reference](Web-JavaScript-Reference--e79955d7b9.md) documentation.

- [Standard objects](Web-JavaScript-Reference-Global_Objects--d8cea0e755.md)
  - : Get to know standard built-in objects: [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md), [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md), [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md), [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md), [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md), [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md), [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md), and others.
- [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
  - : Learn more about the behavior of JavaScript's operators [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md), [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md), [new](Web-JavaScript-Reference-Operators-new--d988be5629.md), [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md), the [operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), and more.
- [Statements and declarations](Web-JavaScript-Reference-Statements--1d62880966.md)
  - : Learn how [do-while](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/do///while), [for-in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///in), [for-of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of), [try-catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch), [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md), [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), [if-else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else), [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md), and more JavaScript statements and keywords work.
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
  - : Learn how to work with JavaScript's functions to develop your applications.
- [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md)
  - : JavaScript classes are the most appropriate way to do object-oriented programming.
