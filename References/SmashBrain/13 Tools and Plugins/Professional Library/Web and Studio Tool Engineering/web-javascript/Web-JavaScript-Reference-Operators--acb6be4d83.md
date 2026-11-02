---
title: MDN — Expressions and operators
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3e86cd43fafa294fad4f2c2fba271642588785f54cb94069bdca34ebb9185e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1390
---

# MDN — Expressions and operators

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- browser-compat: `javascript.operators`

## Reference text

This chapter documents all the JavaScript language operators, expressions and keywords.

## Expressions and operators by category

For an alphabetical listing see the sidebar on the left.

### Primary expressions

Basic keywords and general expressions in JavaScript. These expressions have the highest precedence (higher than [operators](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)).

- [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md)
  - : The `this` keyword refers to a special property of an execution context.
- [Literals](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
  - : Basic `null`, boolean, number, and string literals.
- [\[\]](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
  - : Array initializer/literal syntax.
- [{}](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
  - : Object initializer/literal syntax.
- [function](Web-JavaScript-Reference-Operators-function--a458c48745.md)
  - : The `function` keyword defines a function expression.
- [class](Web-JavaScript-Reference-Operators-class--61131ef869.md)
  - : The `class` keyword defines a class expression.
- [function*](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
  - : The `function*` keyword defines a generator function expression.
- [async function](Web-JavaScript-Reference-Operators-async_function--2250bead35.md)
  - : The `async function` defines an async function expression.
- [async function*](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
  - : The `async function*` keywords define an async generator function expression.
- [/ab+c/i](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)
  - : Regular expression literal syntax.
- [`string`](Web-JavaScript-Reference-Template_literals--6996f824dc.md)
  - : Template literal syntax.
- [( )](Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md)
  - : Grouping operator.

### Left-hand-side expressions

Left values are the destination of an assignment.

- [Property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)
  - : Member operators provide access to a property or method of an object (`object.property` and `object["property"]`).
- [?.](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md)
  - : The optional chaining operator returns `undefined` instead of causing an error if a reference is [nullish](https://developer.mozilla.org/en-US/docs/Glossary/Nullish) ([`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) or [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).
- [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)
  - : The `new` operator creates an instance of a constructor.
- [new.target](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/new/target)
  - : In constructors, `new.target` refers to the constructor that was invoked by [new](Web-JavaScript-Reference-Operators-new--d988be5629.md).
- [import.meta](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/import/meta)
  - : An object exposing context-specific metadata to a JavaScript module.
- [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md)
  - : The `super` keyword calls the parent constructor or allows accessing properties of the parent object.
- [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
  - : The `import()` syntax allows loading a module asynchronously and dynamically into a potentially non-module environment.
- [import.defer()](Web-JavaScript-Reference-Operators-import-defer--f784e82a0d.md)
  - : The `import.defer()` syntax loads a module dynamically, deferring synchronous evaluation until the returned namespace's properties are accessed.
- [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md)
  - : The `import.source()` syntax results in an object representing the module's compiled source, without loading its dependencies, linking it, or evaluating it.

### Increment and decrement

Postfix/prefix increment and postfix/prefix decrement operators.

- [A++](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
  - : Postfix increment operator.
- [A--](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
  - : Postfix decrement operator.
- [++A](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
  - : Prefix increment operator.
- [--A](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
  - : Prefix decrement operator.

### Unary operators

A unary operation is an operation with only one operand.

- [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
  - : The `delete` operator deletes a property from an object.
- [void](Web-JavaScript-Reference-Operators-void--ce5ef28def.md)
  - : The `void` operator evaluates an expression and discards its return value.
- [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)
  - : The `typeof` operator determines the type of a given object.
- [+](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)
  - : The unary plus operator converts its operand to Number type.
- [-](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
  - : The unary negation operator converts its operand to Number type and then negates it.
- [~](Web-JavaScript-Reference-Operators-Bitwise_NOT--96cd29d6ab.md)
  - : Bitwise NOT operator.
- [!](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md)
  - : Logical NOT operator.
- [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)
  - : Pause and resume an async function and wait for the promise's fulfillment/rejection.

### Arithmetic operators

Arithmetic operators take numerical values (either literals or variables) as their operands and return a single numerical value.

- [**](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)
  - : Exponentiation operator.
- [*](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)
  - : Multiplication operator.
- [/](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
  - : Division operator.
- [%](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
  - : Remainder operator.
- [+](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) (Plus)
  - : Addition operator.
- [-](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)
  - : Subtraction operator.

### Relational operators

A comparison operator compares its operands and returns a boolean value based on whether the comparison is true.

- [&lt;](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) (Less than)
  - : Less than operator.
- [&gt;](Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md) (Greater than)
  - : Greater than operator.
- [&lt;=](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)
  - : Less than or equal operator.
- [&gt;=](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md)
  - : Greater than or equal operator.
- [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
  - : The `instanceof` operator determines whether an object is an instance of another object.
- [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)
  - : The `in` operator determines whether an object has a given property.

> [!NOTE]
> `=>` is [not an operator](#what_are_operators), but the notation for [Arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md).

### Equality operators

The result of evaluating an equality operator is always of type boolean based on whether the comparison is true.

- [==](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)
  - : Equality operator.
- [!=](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md)
  - : Inequality operator.
- [===](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)
  - : Strict equality operator.
- [!==](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md)
  - : Strict inequality operator.

### Bitwise shift operators

Operations to shift all bits of the operand.

- [&lt;&lt;](Web-JavaScript-Reference-Operators-Left_shift--b53e1893e2.md)
  - : Bitwise left shift operator.
- [&gt;&gt;](Web-JavaScript-Reference-Operators-Right_shift--6448527141.md)
  - : Bitwise right shift operator.
- [&gt;&gt;&gt;](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md)
  - : Bitwise unsigned right shift operator.

### Binary bitwise operators

Bitwise operators treat their operands as a set of 32 bits (zeros and ones) and return standard JavaScript numerical values.

- [&amp;](Web-JavaScript-Reference-Operators-Bitwise_AND--9009e28799.md)
  - : Bitwise AND.
- [|](Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md)
  - : Bitwise OR.
- [^](Web-JavaScript-Reference-Operators-Bitwise_XOR--a4c5a64d70.md)
  - : Bitwise XOR.

### Binary logical operators

Logical operators implement boolean (logical) values and have [short-circuiting](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) behavior.

- [&amp;&amp;](Web-JavaScript-Reference-Operators-Logical_AND--c681e78866.md)
  - : Logical AND.
- [||](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md)
  - : Logical OR.
- [??](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)
  - : Nullish Coalescing Operator.

### Conditional (ternary) operator

- [(condition ? ifTrue : ifFalse)](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md)
  - : The conditional operator returns one of two values based on the logical value of the condition.

### Assignment operators

An assignment operator assigns a value to its left operand based on the value of its right operand.

- [=](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md)
  - : Assignment operator.
- [*=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Multiplication_assignment)
  - : Multiplication assignment.
- [/=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Division_assignment)
  - : Division assignment.
- [%=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Remainder_assignment)
  - : Remainder assignment.
- [+=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Addition_assignment)
  - : Addition assignment.
- [-=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Subtraction_assignment)
  - : Subtraction assignment
- [&lt;&lt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Left_shift_assignment)
  - : Left shift assignment.
- [&gt;&gt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Right_shift_assignment)
  - : Right shift assignment.
- [&gt;&gt;&gt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Unsigned_right_shift_assignment)
  - : Unsigned right shift assignment.
- [&amp;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_AND_assignment)
  - : Bitwise AND assignment.
- [^=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_XOR_assignment)
  - : Bitwise XOR assignment.
- [|=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_OR_assignment)
  - : Bitwise OR assignment.
- [**=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Exponentiation_assignment)
  - : Exponentiation assignment.
- [&amp;&amp;=](Web-JavaScript-Reference-Operators-Logical_AND_assignment--355229133b.md)
  - : Logical AND assignment.
- [||=](Web-JavaScript-Reference-Operators-Logical_OR_assignment--2265ee7ad3.md)
  - : Logical OR assignment.
- [??=](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md)
  - : Nullish coalescing assignment.
- [`[a, b] = arr`, `{ a, b } = obj`](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)
  - : Destructuring allows you to assign the properties of an array or object to variables using syntax that looks similar to array or object literals.

### Yield operators

- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
  - : Pause and resume a generator function.
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
  - : Delegate to another generator function or iterable object.

### Spread syntax

- [...obj](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)
  - : Spread syntax allows an iterable, such as an array or string, to be expanded in places where zero or more arguments (for function calls) or elements (for array literals) are expected. In an object literal, the spread syntax enumerates the properties of an object and adds the key-value pairs to the object being created.

### Comma operator

- [,](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md)
  - : The comma operator allows multiple expressions to be evaluated in a single statement and returns the result of the last expression.

## What are operators?

As the [What are statements, declarations, and expressions?](Web-JavaScript-Reference-Statements--1d62880966.md) section explains, an expression is a fundamental building block that evaluates to a value. Statements, declarations, and expressions can all define specific slots where expressions are accepted. Where an expression contains slots for further nested expressions, the part(s) that are not slots are known as operators.

For example, the syntax for an [addition](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) expression is `expression + expression` (if you read the spec, the operands are called _AdditiveExpression_ and _MultiplicativeExpression_, which are both subsets of _Expression_, but that's the spec's mechanism for defining [precedence and associativity](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) and is irrelevant for our purposes). Apart from the two expression slots, the code entity it introduces is just `+`: the _addition operator_. Similarly, the syntax for a [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) expression is `yield expression`, so `yield` is known as the operator. In other words, each operator corresponds to an expression.

MDN also regards expressions without slots such as [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) as operators per the definition above, although we nearly always just refer to them as "syntax" or "expression".

An expression does not need to take a fixed number of slots. For example, the array literal expression, `[expression, expression, expression]`, can take an arbitrary number of expression slots. The `[,,]` part might be called an "operator". MDN avoids this usage, but you may see it in functional programming languages like [Haskell](https://www.haskell.org/onlinereport/haskell2010/haskellch3.html).

The definition of operators gets fuzzier with certain other code entities: what if an expression has a slot that's not an expression, or a code entity combined with an expression does not make an expression? Do we still refer to that code entity as an operator?

- In the [optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) expression `foo?.bar`, `foo` is an expression, but `bar` must be an identifier and is not evaluated to a value. Do we still regard `?.` as an operator?
- In the [arrow function](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) expression `arg => body`, `body` might be an expression (although it can also be a block body), and `arg` is just an argument list. Do we still regard `=>` as an operator?
- In the [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) `...foo`, `foo` is an expression, but the whole thing is not an expression because it does not evaluate to a value—it only makes sense in certain other expressions like function calls, array literals, and object literals. Do we still regard `...` as an operator?

The term "operator" is not precisely defined in JavaScript, so MDN does not give a definitive answer. Our approach is to group all these constructs under "Operators" but avoid formally referring to them as operators. Many useful concepts about operators, such as [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), still apply to them regardless of their exact nature.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators)

## See also

- [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)
