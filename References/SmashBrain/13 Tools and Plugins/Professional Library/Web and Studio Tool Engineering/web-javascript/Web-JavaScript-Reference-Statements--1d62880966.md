---
title: MDN — Statements and declarations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d636db91da4e2d6ece2c77b173194b5d26b1915d0363a26b5aa29ed2d3c61d63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1226
---

# MDN — Statements and declarations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `javascript.statements`

## Reference text

JavaScript code is built from statements and declarations, which can contain expressions. This reference groups the constructs used to control execution and declare bindings. A statement can span multiple lines, and a line can contain multiple statements.

## Statements and declarations by category

For an alphabetical listing see the sidebar on the left.

### Control flow

- [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md)
  - : Specifies the value to be returned by a function.
- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md)
  - : Terminates the current loop, switch, or label statement and transfers program control to the statement following the terminated statement.
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md)
  - : Terminates execution of the statements in the current iteration of the current or labeled loop, and continues execution of the loop with the next iteration.
- [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)
  - : Throws a user-defined exception.
- [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else)
  - : Executes a statement if a specified condition is true. If the condition is false, another statement can be executed.
- [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md)
  - : Evaluates an expression, matching the expression's value to a case clause, and executes statements associated with that case.
- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)
  - : Marks a block of statements to try, and specifies a response, should an exception be thrown.

### Declaring variables

- [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
  - : Declares a variable, optionally initializing it to a value.
- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
  - : Declares a block-scoped variable, optionally initializing it to a value.
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
  - : Declares a block-scoped variable that cannot be re-assigned, which must be initialized at declaration.
- [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md)
  - : Declares a variable like `const` that is _synchronously disposed_.
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)
  - : Declares a variable like `const` that is _asynchronously disposed_.

### Functions and classes

- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
  - : Declares a function with the specified parameters.
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
  - : Generator Functions enable writing [iterators](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) more easily.
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
  - : Declares an async function with the specified parameters.
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
  - : Asynchronous Generator Functions enable writing async [iterators](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) more easily.
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
  - : Declares a class.

### Iterations

- [do...while](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/do///while)
  - : Creates a loop that executes a specified statement until the test condition evaluates to false. The condition is evaluated after executing the statement, resulting in the specified statement executing at least once.
- [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
  - : Creates a loop that consists of three optional expressions, enclosed in parentheses and separated by semicolons, followed by a statement executed in the loop.
- [for...in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///in)
  - : Iterates over the enumerable properties of an object, in arbitrary order. For each distinct property, statements can be executed.
- [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of)
  - : Iterates over iterable objects (including [arrays](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), array-like objects, [iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md)), invoking a custom iteration hook with statements to be executed for the value of each distinct property.
- [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of)
  - : Iterates over async iterable objects, array-like objects, [iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md), invoking a custom iteration hook with statements to be executed for the value of each distinct property.
- [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md)
  - : Creates a loop that executes a specified statement as long as the test condition evaluates to true. The condition is evaluated before executing the statement.

### Others

- [Empty](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/Empty)
  - : An empty statement is used to provide no statement, although the JavaScript syntax would expect one.
- [Block](Web-JavaScript-Reference-Statements-block--f69bd40e47.md)
  - : A block statement is used to group zero or more statements. The block is delimited by a pair of curly braces.
- [Expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md)
  - : An expression statement evaluates an expression and discards its result. It allows the expression to perform side effects, such as executing a function or updating a variable.
- [debugger](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/debugger)
  - : Invokes any available debugging functionality. If no debugging functionality is available, this statement has no effect.
- [export](Web-JavaScript-Reference-Statements-export--73a3c36598.md)
  - : Used to export functions to make them available for imports in external modules, and other scripts.
- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
  - : Used to import functions exported from an external module, another script.
- [import defer](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md)
  - : Loads a module as a namespace, deferring synchronous evaluation until the returned namespace's properties are accessed.
- [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md)
  - : Results in an object representing the module's compiled source, without loading its dependencies, linking it, or evaluating it.
- [label](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
  - : Provides a statement with an identifier that you can refer to using a `break` or `continue` statement.
- [with](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/with) *[deprecated]*
  - : Extends the scope chain for a statement.

## What are statements, declarations, and expressions?

All JavaScript programs are composed of a sequence of top-level constructs, using one of the syntaxes listed above. These are known as [_statements_](https://tc39.es/ecma262/multipage/ecmascript-language-statements-and-declarations.html#prod-Statement) and [_declarations_](https://tc39.es/ecma262/multipage/ecmascript-language-statements-and-declarations.html#prod-Declaration). In MDN docs, we often colloquially refer to both as _statements_, but they are technically two disjoint sets of grammars.

The following are declarations:

- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md)
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)
- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)
- [export](Web-JavaScript-Reference-Statements-export--73a3c36598.md) (Note: it can only appear at the top-level of a [module](Web-JavaScript-Guide-Modules--92a75f8890.md))
- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md) (Note: it can only appear at the top-level of a [module](Web-JavaScript-Guide-Modules--92a75f8890.md))

Everything else in the [list above](#statements_and_declarations_by_category) is a statement.

The terms "statement" and "declaration" have a precise meaning in the formal syntax of JavaScript that affects where they may be placed in code. For example, in most control-flow structures, the body only accepts statements — such as the two arms of an [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md):

```js-nolint
if (condition)
  statement1;
else
  statement2;
```

If you use a declaration instead of a statement, it would be a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError). For example, a [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md) declaration is not a statement, so you can't use it in its bare form as the body of an `if` statement.

```js-nolint example-bad
if (condition)
  let i = 0; // SyntaxError: Lexical declaration cannot appear in a single-statement context
```

On the other hand, [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md) is a statement, so you can use it on its own as the `if` body.

```js-nolint example-good
if (condition)
  var i = 0;
```

You can see declarations as "[binding](https://developer.mozilla.org/en-US/docs/Glossary/binding) identifiers to values", and statements as "carrying out actions". The fact that `var` is a statement instead of a declaration is a special case, because it doesn't follow normal lexical scoping rules and may create side effects — in the form of creating global variables, mutating existing `var`-defined variables, and defining variables that are visible outside of its block (because `var`-defined variables aren't block-scoped).

As another example, [labels](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md) can only be attached to statements.

```js-nolint example-bad
label: const a = 1; // SyntaxError: Lexical declaration cannot appear in a single-statement context
```

> [!NOTE]
> There's a legacy grammar that allows [function declarations to have labels](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md), but it's only standardized for compatibility with web reality.

To get around this, you can wrap the declaration in braces — this makes it part of a [block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md).

```js example-good
label: {
  const a = 1;
}

if (condition) {
  let i = 0;
}
```

In JavaScript, statements and declarations produce values, but these values are almost never observable (other than [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)). Their purpose is to manipulate the surrounding environment and produce side effects—creating variable bindings, outputting things, modifying variable values, etc. The values they use come from evaluating [_expressions_](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-Expression).

Expressions are not top-level constructs; they can only be used in specific slots inside statements and declarations, such as `if (expression)`, `const x = expression`, etc. The [expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md) syntax allows most expressions to be used as statements, but that's just a statement with a single expression slot.

You can map out JavaScript syntax structures using just statements, declarations, and expressions:

- Statements can contain statements, declarations, and expressions (like `if (expression) statement` and block statements `{ statement; declaration }`)
- Declarations can contain statements, declarations, and expressions (like `function x() { statement; declaration }` and `const x = expression`)
- Expressions can contain statements, declarations, and expressions (like `() => { statement; declaration }` and `console.log(expression)`)

In the reference documentation for each piece of syntax, we describe all its "slots" and say whether each slot is a statement, declaration, or expression.

_Operators_ is another important concept in JavaScript grammar, but they do not work like building blocks. See [What are operators?](Web-JavaScript-Reference-Operators--acb6be4d83.md) for more information.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements)

## See also

- [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
