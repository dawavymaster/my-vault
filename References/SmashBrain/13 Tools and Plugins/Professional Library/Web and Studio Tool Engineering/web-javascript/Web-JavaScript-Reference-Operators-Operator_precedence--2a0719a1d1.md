---
title: MDN — Operator precedence
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b90d5eb4cfe609bf9eff22dff83926c1706fd2303a1d934fbcaf8204a20f808
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2798
---

# MDN — Operator precedence

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/operator_precedence/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/operator_precedence/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Operator precedence** determines how operators are parsed concerning each other. Operators with higher precedence become the operands of operators with lower precedence.

[MDN InteractiveExample — JavaScript Demo: Expressions - Operator precedence](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)

```js interactive-example
console.log(3 + 4 * 5); // 3 + 20
// Expected output: 23

console.log(4 * 3 ** 2); // 4 * 9
// Expected output: 36

let a;
let b;

console.log((a = b = 5));
// Expected output: 5
```

## Precedence and associativity

Consider an expression describable by the representation below, where both `OP1` and `OP2` are fill-in-the-blanks for OPerators.

```plain
a OP1 b OP2 c
```

The combination above has two possible interpretations:

```plain
(a OP1 b) OP2 c
a OP1 (b OP2 c)
```

Which one the language decides to adopt depends on the identity of `OP1` and `OP2`.

If `OP1` and `OP2` have different precedence levels (see the table below), the operator with the higher _precedence_ goes first and associativity does not matter. Observe how multiplication has higher precedence than addition and executed first, even though addition is written first in the code.

```js-nolint
console.log(3 + 10 * 2); // 23
console.log(3 + (10 * 2)); // 23, because parentheses here are superfluous
console.log((3 + 10) * 2); // 26, because the parentheses change the order
```

Within operators of the same precedence, the language groups them by _associativity_. _Left-associativity_ (left-to-right) means that it is interpreted as `(a OP1 b) OP2 c`, while _right-associativity_ (right-to-left) means it is interpreted as `a OP1 (b OP2 c)`. Assignment operators are right-associative, so you can write:

```js
a = b = 5; // same as writing a = (b = 5);
```

with the expected result that `a` and `b` get the value 5. This is because the assignment operator returns the value that is assigned. First, `b` is set to 5. Then the `a` is also set to 5 — the return value of `b = 5`, a.k.a. right operand of the assignment.

As another example, the unique exponentiation operator has right-associativity, whereas other arithmetic operators have left-associativity.

```js-nolint
const a = 4 ** 3 ** 2; // Same as 4 ** (3 ** 2); evaluates to 262144
const b = 4 / 3 / 2; // Same as (4 / 3) / 2; evaluates to 0.6666...
```

Operators are first grouped by precedence, and then, for adjacent operators that have the same precedence, by associativity. So, when mixing division and exponentiation, the exponentiation always comes before the division. For example, `2 ** 3 / 3 ** 2` results in 0.8888888888888888 because it is the same as `(2 ** 3) / (3 ** 2)`.

For prefix unary operators, suppose we have the following pattern:

```plain
OP1 a OP2 b
```

where `OP1` is a prefix unary operator and `OP2` is a binary operator. If `OP1` has higher precedence than `OP2`, then it would be grouped as `(OP1 a) OP2 b`; otherwise, it would be `OP1 (a OP2 b)`.

```js
const a = 1;
const b = 2;
typeof a + b; // Equivalent to (typeof a) + b; result is "number2"
```

If the unary operator is on the second operand:

```plain
a OP2 OP1 b
```

Then the binary operator `OP2` must have lower precedence than the unary operator `OP1` for it to be grouped as `a OP2 (OP1 b)`. For example, the following is invalid:

```js-nolint example-bad
function* foo() {
  a + yield 1;
}
```

Because `+` has higher precedence than [`yield`](Web-JavaScript-Reference-Operators-yield--a7531ad823.md), this would become `(a + yield) 1` — but because `yield` is a [reserved word](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) in generator functions, this would be a syntax error. Luckily, most unary operators have higher precedence than binary operators and do not suffer from this pitfall.

If we have two prefix unary operators:

```plain
OP1 OP2 a
```

Then the unary operator closer to the operand, `OP2`, must have higher precedence than `OP1` for it to be grouped as `OP1 (OP2 a)`. It's possible to get it the other way and end up with `(OP1 OP2) a`:

```js-nolint example-bad
async function* foo() {
  await yield 1;
}
```

Because [`await`](Web-JavaScript-Reference-Operators-await--a592a78f72.md) has higher precedence than [`yield`](Web-JavaScript-Reference-Operators-yield--a7531ad823.md), this would become `(await yield) 1`, which is awaiting an identifier called `yield`, and a syntax error. Similarly, if you have `new !A;`, because `!` has lower precedence than `new`, this would become `(new !) A`, which is obviously invalid. (This code looks nonsensical to write anyway, since `!A` always produces a boolean, not a constructor function.)

For postfix unary operators (namely, `++` and `--`), the same rules apply. Luckily, both operators have higher precedence than any binary operator, so the grouping is always what you would expect. Moreover, because `++` evaluates to a _value_, not a _reference_, you can't chain multiple increments together either.

```js-nolint example-bad
let a = 1;
a++++; // SyntaxError: Invalid left-hand side in postfix operation.
```

Operator precedence will be handled _recursively_. For example, consider this expression:

```js-nolint
1 + 2 ** 3 * 4 / 5 >> 6
```

First, we group operators with different precedence by decreasing levels of precedence.

1. The `**` operator has the highest precedence, so it's grouped first.
2. Looking around the `**` expression, it has `*` on the right and `+` on the left. `*` has higher precedence, so it's grouped first. `*` and `/` have the same precedence, so we group them together for now.
3. Looking around the `*`/`/` expression grouped in 2, because `+` has higher precedence than `>>`, the former is grouped.

```js-nolint
   (1 + ( (2 ** 3) * 4 / 5) ) >> 6
// │    │ └─ 1. ─┘        │ │
// │    └────── 2. ───────┘ │
// └────────── 3. ──────────┘
```

Within the `*`/`/` group, because they are both left-associative, the left operand would be grouped.

```js-nolint
   (1 + ( ( (2 ** 3) * 4 ) / 5) ) >> 6
// │    │ │ └─ 1. ─┘     │    │ │
// │    └─│─────── 2. ───│────┘ │
// └──────│───── 3. ─────│──────┘
//        └───── 4. ─────┘
```

Note that operator precedence and associativity only affect the order of evaluation of _operators_ (the implicit grouping), but not the order of evaluation of _operands_. The operands are always evaluated from left-to-right. The higher-precedence expressions are always evaluated first, and their results are then composed according to the order of operator precedence.

```js-nolint
function echo(name, num) {
  console.log(`Evaluating the ${name} side`);
  return num;
}
// Exponentiation operator (**) is right-associative,
// but all call expressions (echo()), which have higher precedence,
// will be evaluated before ** does
console.log(echo("left", 4) ** echo("middle", 3) ** echo("right", 2));
// Evaluating the left side
// Evaluating the middle side
// Evaluating the right side
// 262144

// Exponentiation operator (**) has higher precedence than division (/),
// but evaluation always starts with the left operand
console.log(echo("left", 4) / echo("middle", 3) ** echo("right", 2));
// Evaluating the left side
// Evaluating the middle side
// Evaluating the right side
// 0.4444444444444444
```

If you are familiar with binary trees, think about it as a [post-order traversal](https://en.wikipedia.org/wiki/Tree_traversal#Post-order,_LRN).

```plain
                /
       ┌────────┴────────┐
echo("left", 4)         **
                ┌────────┴────────┐
        echo("middle", 3)  echo("right", 2)
```

After all operators have been properly grouped, the binary operators would form a binary tree. Evaluation starts from the outermost group — which is the operator with the lowest precedence (`/` in this case). The left operand of this operator is first evaluated, which may be composed of higher-precedence operators (such as a call expression `echo("left", 4)`). After the left operand has been evaluated, the right operand is evaluated in the same fashion. Therefore, all leaf nodes — the `echo()` calls — would be visited left-to-right, regardless of the precedence of operators joining them.

## Short-circuiting

In the previous section, we said "the higher-precedence expressions are always evaluated first" — this is generally true, but it has to be amended with the acknowledgement of _short-circuiting_, in which case an operand may not be evaluated at all.

Short-circuiting is jargon for conditional evaluation. For example, in the expression `a && (b + c)`, if `a` is [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md), then the sub-expression `(b + c)` will not even get evaluated, even if it is grouped and therefore has higher precedence than `&&`. We could say that the logical AND operator (`&&`) is "short-circuited". Along with logical AND, other short-circuited operators include logical OR (`||`), nullish coalescing (`??`), and optional chaining (`?.`).

```js-nolint
a || (b * c); // evaluate `a` first, then produce `a` if `a` is "truthy"
a && (b < c); // evaluate `a` first, then produce `a` if `a` is "falsy"
a ?? (b || c); // evaluate `a` first, then produce `a` if `a` is not `null` and not `undefined`
a?.b.c; // evaluate `a` first, then produce `undefined` if `a` is `null` or `undefined`
```

When evaluating a short-circuited operator, the left operand is always evaluated. The right operand will only be evaluated if the left operand cannot determine the result of the operation.

> [!NOTE]
> The behavior of short-circuiting is baked in these operators. Other operators would _always_ evaluate both operands, regardless if that's actually useful — for example, `NaN * foo()` will always call `foo`, even when the result would never be something other than `NaN`.

The previous model of a post-order traversal still stands. However, after the left subtree of a short-circuiting operator has been visited, the language will decide if the right operand needs to be evaluated. If not (for example, because the left operand of `||` is already truthy), the result is directly returned without visiting the right subtree.

Consider this case:

```js-nolint
function A() { console.log('called A'); return false; }
function B() { console.log('called B'); return false; }
function C() { console.log('called C'); return true; }

console.log(C() || B() && A());

// Logs:
// called C
// true
```

Only `C()` is evaluated, despite `&&` having higher precedence. This does not mean that `||` has higher precedence in this case — it's exactly _because_ `(B() && A())` has higher precedence that causes it to be neglected as a whole. If it's re-arranged as:

```js-nolint
console.log(A() && B() || C());
// Logs:
// called A
// called C
// true
```

Then the short-circuiting effect of `&&` would only prevent `B()` from being evaluated, but because `A() && B()` as a whole is `false`, `C()` would still be evaluated.

However, note that short-circuiting does not change the final evaluation outcome. It only affects the evaluation of _operands_, not how _operators_ are grouped — if evaluation of operands doesn't have side effects (for example, logging to the console, assigning to variables, throwing an error), short-circuiting would not be observable at all.

The assignment counterparts of these operators ([`&&=`](Web-JavaScript-Reference-Operators-Logical_AND_assignment--355229133b.md), [`||=`](Web-JavaScript-Reference-Operators-Logical_OR_assignment--2265ee7ad3.md), [`??=`](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md)) are short-circuited as well. They are short-circuited in a way that the assignment does not happen at all.

## Table

The following table lists operators in order from highest precedence (18) to lowest precedence (1).

Several general notes about the table:

1. Not all syntax included here are ["operators" in the strict sense](Web-JavaScript-Reference-Operators--acb6be4d83.md). For example, spread `...` and arrow `=>` are typically not regarded as operators. However, we still included them to show how tightly they bind compared to other operators/expressions.
2. Some operators have certain operands that require expressions narrower than those produced by higher-precedence operators. For example, the right-hand side of member access `.` (precedence 17) must be an identifier instead of a grouped expression. The left-hand side of arrow `=>` (precedence 2) must be an arguments list or a single identifier instead of some random expression.
3. Some operators have certain operands that accept expressions wider than those produced by higher-precedence operators. For example, the bracket-enclosed expression of bracket notation `[ … ]` (precedence 17) can be any expression, even comma (precedence 1) joined ones. These operators act as if that operand is "automatically grouped". In this case we will omit the associativity.

<table class="fullwidth-table">
  <tbody>
    <tr>
      <th>Precedence</th>
      <th>Associativity</th>
      <th>Individual operators</th>
      <th>Notes</th>
    </tr>
    <tr>
      <td>18: grouping</td>
      <td>n/a</td>
      <td>[Grouping](Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md)<br><code>(x)</code></td>
      <td>[1]</td>
    </tr>
    <tr>
      <td rowspan="6">17: access and call</td>
      <td rowspan="2">
        left-to-right
      </td>
      <td>[Member access](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)<br><code>x.y</code></td>
      <td rowspan="2">[2]</td>
    </tr>
    <tr>
      <td>[Optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md)<br><code>x?.y</code></td>
    </tr>
    <tr>
      <td rowspan="4">n/a</td>
      <td>
        [Computed member access](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)<br><code>x[y]</code>
      </td>
      <td>[3]</td>
    </tr>
    <tr>
      <td>[new](Web-JavaScript-Reference-Operators-new--d988be5629.md) with argument list<br><code>new x(y)</code></td>
      <td rowspan="3">[4]</td>
    </tr>
    <tr>
      <td>
        <a href="Web-JavaScript-Guide-Functions--4bf49778b1.md">Function call</a><br><code>x(y)</code>
      </td>
    </tr>
    <tr>
      <td>[import(x)](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)</td>
    </tr>
    <tr>
      <td>16: new</td>
      <td>n/a</td>
      <td>[new](Web-JavaScript-Reference-Operators-new--d988be5629.md) without argument list<br><code>new x</code></td>
    </tr>
    <tr>
      <td rowspan="2">15: postfix operators</td>
      <td rowspan="2">n/a</td>
      <td>
        [Postfix increment](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)<br><code>x++</code>
      </td>
      <td rowspan="2">[5]</td>
    </tr>
    <tr>
      <td>
        [Postfix decrement](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)<br><code>x--</code>
      </td>
    </tr>
    <tr>
      <td rowspan="10">14: prefix operators</td>
      <td rowspan="10">n/a</td>
      <td>
        [Prefix increment](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)<br><code>++x</code>
      </td>
      <td rowspan="2">[6]</td>
    </tr>
    <tr>
      <td>
        [Prefix decrement](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)<br><code>--x</code>
      </td>
    </tr>
    <tr>
      <td>
        [Logical NOT](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md)<br><code>!x</code>
      </td>
    </tr>
    <tr>
      <td>
        [Bitwise NOT](Web-JavaScript-Reference-Operators-Bitwise_NOT--96cd29d6ab.md)<br><code>~x</code>
      </td>
    </tr>
    <tr>
      <td>
        [Unary plus](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)<br><code>+x</code>
      </td>
    </tr>
    <tr>
      <td>
        [Unary negation](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)<br><code>-x</code>
      </td>
    </tr>
    <tr>
      <td>[typeof x](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)</td>
    </tr>
    <tr>
      <td>[void x](Web-JavaScript-Reference-Operators-void--ce5ef28def.md)</td>
    </tr>
    <tr>
      <td>[delete x](Web-JavaScript-Reference-Operators-delete--952c51b794.md)</td>
      <td>[7]</td>
    </tr>
    <tr>
      <td>[await x](Web-JavaScript-Reference-Operators-await--a592a78f72.md)</td>
    </tr>
    <tr>
      <td>13: exponentiation</td>
      <td>right-to-left</td>
      <td>
        [Exponentiation](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)<br><code>x ** y</code>
      </td>
      <td>[8]</td>
    </tr>
    <tr>
      <td rowspan="3">12: multiplicative operators</td>
      <td rowspan="3">left-to-right</td>
      <td>
        [Multiplication](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)<br><code>x * y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Division](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)<br><code>x / y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Remainder](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)<br><code>x % y</code>
      </td>
    </tr>
    <tr>
      <td rowspan="2">11: additive operators</td>
      <td rowspan="2">left-to-right</td>
      <td>
        [Addition](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)<br><code>x + y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Subtraction](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)<br><code>x - y</code>
      </td>
    </tr>
    <tr>
      <td rowspan="3">10: bitwise shift</td>
      <td rowspan="3">left-to-right</td>
      <td>
        [Left shift](Web-JavaScript-Reference-Operators-Left_shift--b53e1893e2.md)<br><code>x &#x3C;&#x3C; y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Right shift](Web-JavaScript-Reference-Operators-Right_shift--6448527141.md)<br><code>x >> y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Unsigned right shift](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md)<br><code>x >>> y</code>
      </td>
    </tr>
    <tr>
      <td rowspan="6">9: relational operators</td>
      <td rowspan="6">left-to-right</td>
      <td>
        [Less than](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md)<br><code>x &#x3C; y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Less than or equal](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)<br><code>x &#x3C;= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Greater than](Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md)<br><code>x > y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Greater than or equal](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md)<br><code>x >= y</code>
      </td>
    </tr>
    <tr>
      <td>[x in y](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)</td>
    </tr>
    <tr>
      <td>[x instanceof y](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)</td>
    </tr>
    <tr>
      <td rowspan="4">8: equality operators</td>
      <td rowspan="4">left-to-right</td>
      <td>
        [Equality](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)<br><code>x == y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Inequality](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md)<br><code>x != y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Strict equality](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)<br><code>x === y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Strict inequality](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md)<br><code>x !== y</code>
      </td>
    </tr>
    <tr>
      <td>7: bitwise AND</td>
      <td>left-to-right</td>
      <td>
        [Bitwise AND](Web-JavaScript-Reference-Operators-Bitwise_AND--9009e28799.md)<br><code>x &#x26; y</code>
      </td>
    </tr>
    <tr>
      <td>6: bitwise XOR</td>
      <td>left-to-right</td>
      <td>
        [Bitwise XOR](Web-JavaScript-Reference-Operators-Bitwise_XOR--a4c5a64d70.md)<br><code>x ^ y</code>
      </td>
    </tr>
    <tr>
      <td>5: bitwise OR</td>
      <td>left-to-right</td>
      <td>
        [Bitwise OR](Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md)<br><code>x | y</code>
      </td>
    </tr>
    <tr>
      <td>4: logical AND</td>
      <td>left-to-right</td>
      <td>
        [Logical AND](Web-JavaScript-Reference-Operators-Logical_AND--c681e78866.md)<br><code>x &#x26;&#x26; y</code>
      </td>
    </tr>
    <tr>
      <td rowspan="2">3: logical OR, nullish coalescing</td>
      <td rowspan="2">left-to-right</td>
      <td>
        [Logical OR](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md)<br><code>x || y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Nullish coalescing operator](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)<br><code>x ?? y</code>
      </td>
      <td>[9]</td>
    </tr>
    <tr>
      <td rowspan="21">2: assignment and miscellaneous</td>
      <td rowspan="16">right-to-left</td>
      <td>
        [Assignment](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md)<br><code>x = y</code>
      </td>
      <td rowspan="16">[10]</td>
    </tr>
    <tr>
      <td>
        [Addition assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Addition_assignment)<br><code>x += y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Subtraction assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Subtraction_assignment)<br><code>x -= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Exponentiation assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Exponentiation_assignment)<br><code>x **= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Multiplication assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Multiplication_assignment)<br><code>x *= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Division assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Division_assignment)<br><code>x /= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Remainder assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Remainder_assignment)<br><code>x %= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Left shift assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Left_shift_assignment)<br><code>x &#x3C;&#x3C;= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Right shift assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Right_shift_assignment)<br><code>x >>= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Unsigned right shift assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Unsigned_right_shift_assignment)<br><code>x >>>= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Bitwise AND assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_AND_assignment)<br><code>x &#x26;= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Bitwise XOR assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_XOR_assignment)<br><code>x ^= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Bitwise OR assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_OR_assignment)<br><code>x |= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Logical AND assignment](Web-JavaScript-Reference-Operators-Logical_AND_assignment--355229133b.md)<br><code>x &#x26;&#x26;= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Logical OR assignment](Web-JavaScript-Reference-Operators-Logical_OR_assignment--2265ee7ad3.md)<br><code>x ||= y</code>
      </td>
    </tr>
    <tr>
      <td>
        [Nullish coalescing assignment](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md)<br><code>x ??= y</code>
      </td>
    </tr>
    <tr>
      <td>right-to-left</td>
      <td>
        <a href="Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md">Conditional (ternary) operator</a><br><code>x ? y : z</code>
      </td>
      <td>[11]</td>
    </tr>
    <tr>
      <td>right-to-left</td>
      <td>
        <a href="Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md">Arrow</a><br><code>x => y</code>
      </td>
      <td>[12]</td>
    </tr>
    <tr>
      <td rowspan="3">n/a</td>
      <td>[yield x](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)</td>
    </tr>
    <tr>
      <td>[yield* x](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)</td>
    </tr>
    <tr>
      <td>
        <a href="Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md">Spread</a><br><code>...x</code>
      </td>
      <td>[13]</td>
    </tr>
    <tr>
      <td>1: comma</td>
      <td>left-to-right</td>
      <td>
        [Comma operator](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md)<br><code>x, y</code>
      </td>
    </tr>
  </tbody>
</table>

Notes:

1. The operand can be any expression.
2. The "right-hand side" must be an identifier.
3. The "right-hand side" can be any expression.
4. The "right-hand side" is a comma-separated list of any expression with precedence > 1 (i.e., not comma expressions). The constructor of a `new` expression cannot be an optional chain.
5. The operand must be a valid assignment target (identifier or property access). Its precedence means `new Foo++` is `(new Foo)++` (a syntax error) and not `new (Foo++)` (a TypeError: (Foo++) is not a constructor).
6. The operand must be a valid assignment target (identifier or property access).
7. The operand cannot be an identifier or a [private element](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) access.
8. The left-hand side cannot have precedence 14.
9. The operands cannot be a logical OR `||` or logical AND `&&` operator without grouping.
10. The "left-hand side" must be a valid assignment target (identifier or property access).
11. The associativity means the two expressions after `?` are implicitly grouped.
12. The "left-hand side" is a single identifier or a parenthesized parameter list.
13. Only valid inside object literals, array literals, or argument lists.

The precedence of groups 17 and 16 may be a bit ambiguous. Here are a few examples to clarify.

- Optional chaining is always substitutable for its respective syntax without optionality (barring a few special cases where optional chaining is forbidden). For example, any place that accepts `a?.b` also accepts `a.b` and vice versa, and similarly for `a?.()`, `a()`, etc.
- Member expressions and computed member expressions are always substitutable for each other.
- Call expressions and `import()` expressions are always substitutable for each other.
- This leaves four classes of expressions: member access, `new` with arguments, function call, and `new` without arguments.
  - The "left-hand side" of a member access can be: a member access (`a.b.c`), `new` with arguments (`new a().b`), and function call (`a().b`).
  - The "left-hand side" of `new` with arguments can be: a member access (`new a.b()`) and `new` with arguments (`new new a()()`).
  - The "left-hand side" of a function call can be: a member access (`a.b()`), `new` with arguments (`new a()()`), and function call (`a()()`).
  - The operand of `new` without arguments can be: a member access (`new a.b`), `new` with arguments (`new new a()`), and `new` without arguments (`new new a`).
