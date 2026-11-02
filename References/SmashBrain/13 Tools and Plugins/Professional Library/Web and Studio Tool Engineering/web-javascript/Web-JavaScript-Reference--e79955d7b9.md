---
title: MDN — JavaScript reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cee94605efd5429be7427e22c573accde1efa5be905d5161056d76029bcb3b99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 596
---

# MDN — JavaScript reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript Guide](Web-JavaScript-Guide--4706ca351b.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

The JavaScript reference serves as a repository of facts about the JavaScript language. The entire language is described here in detail. As you write JavaScript code, you'll refer to these pages often (thus the title "JavaScript reference").

The JavaScript language is intended to be used within some larger environment, be it a browser, server-side scripts, or similar. For the most part, this reference attempts to be environment-agnostic and does not target a web browser environment.

If you are new to JavaScript, start with the [guide](Web-JavaScript-Guide--4706ca351b.md). Once you have a firm grasp of the fundamentals, you can use the reference to get more details on individual objects and language constructs.

## Built-ins

[JavaScript standard built-in objects](Web-JavaScript-Reference-Global_Objects--d8cea0e755.md), along with their methods and properties.

### Value properties

- [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md)
- [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)
- [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

### Function properties

- [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)
- [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)
- [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md)
- [parseFloat()](Web-JavaScript-Reference-Global_Objects-parseFloat--dd6f3e2b14.md)
- [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)
- [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md)
- [decodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent)
- [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)
- [encodeURIComponent()](Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md)
- [escape()](Web-JavaScript-Reference-Global_Objects-RegExp-escape--6c8a1d9282.md) *[deprecated]*
- [unescape()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/unescape) *[deprecated]*

### Fundamental objects

- [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)

### Error objects

- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
- [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md)
- [EvalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/EvalError)
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
- [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)
- [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
- [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError)
- [InternalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/InternalError) [Upstream template: non-standard_inline]

### Numbers and dates

- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
- [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md)
- [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

### Text processing

- [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
- [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)

### Indexed collections

- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [Int8Array](Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md)
- [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Uint8ClampedArray](Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md)
- [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md)
- [Uint16Array](Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md)
- [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
- [Uint32Array](Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md)
- [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md)
- [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md)
- [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)
- [Float32Array](Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)
- [Float64Array](Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md)

### Keyed collections

- [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
- [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)
- [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md)
- [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md)

### Structured data

- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md)
- [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md)

### Managing memory

- [WeakRef](Web-JavaScript-Reference-Global_Objects-WeakRef--c27d41270a.md)
- [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md)

### Control abstraction objects

- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [AsyncIterator](Web-JavaScript-Reference-Global_Objects-AsyncIterator--20eadd96ad.md)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md)
- [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
- [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md)

### Reflection

- [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md)
- [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md)
- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)

### Internationalization

- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md)
- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
- [Intl.DisplayNames](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames--f8b4a7e518.md)
- [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md)
- [Intl.ListFormat](Web-JavaScript-Reference-Global_Objects-Intl-ListFormat--8d0316a53c.md)
- [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md)
- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md)
- [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md)
- [Intl.Segmenter](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter--5e8a507756.md)

## Statements

[JavaScript statements and declarations](Web-JavaScript-Reference-Statements--1d62880966.md)

### Control flow

- [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md)
- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md)
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md)
- [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)
- [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else)
- [switch](Web-JavaScript-Reference-Statements-switch--53d2c5cefd.md)
- [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)

### Declaring variables

- [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md)
- [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md)

### Functions and classes

- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md)

### Iterations

- [do...while](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/do///while)
- [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
- [for...in](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///in)
- [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of)
- [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of)
- [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md)

### Others

- [Empty](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/Empty)
- [Block](Web-JavaScript-Reference-Statements-block--f69bd40e47.md)
- [Expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md)
- [debugger](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/debugger)
- [export](Web-JavaScript-Reference-Statements-export--73a3c36598.md)
- [import](Web-JavaScript-Reference-Statements-import--c86a159b3c.md)
- [import defer](Web-JavaScript-Reference-Statements-import-defer--2fc27cfa75.md)
- [import source](Web-JavaScript-Reference-Statements-import-source--9e1c53a36e.md)
- [label](Web-JavaScript-Reference-Statements-label--c3f7b5a368.md)
- [with](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/with) *[deprecated]*

## Expressions and operators

[JavaScript expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md).

### Primary expressions

- [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md)
- [Literals](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
- [\[\]](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [{}](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
- [function](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [class](Web-JavaScript-Reference-Operators-class--61131ef869.md)
- [function*](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [async function](Web-JavaScript-Reference-Operators-async_function--2250bead35.md)
- [async function*](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- [/ab+c/i](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)
- [`string`](Web-JavaScript-Reference-Template_literals--6996f824dc.md)
- [( )](Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md)

### Left-hand-side expressions

- [Property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)
- [?.](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md)
- [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)
- [new.target](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/new/target)
- [import.meta](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/import/meta)
- [super](Web-JavaScript-Reference-Operators-super--6affcd72ae.md)
- [import()](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
- [import.defer()](Web-JavaScript-Reference-Operators-import-defer--f784e82a0d.md)
- [import.source()](Web-JavaScript-Reference-Operators-import-source--3d4f4836fa.md)

### Increment and decrement

- [A++](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
- [A--](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
- [++A](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
- [--A](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)

### Unary operators

- [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [void](Web-JavaScript-Reference-Operators-void--ce5ef28def.md)
- [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)
- [+](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)
- [-](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
- [~](Web-JavaScript-Reference-Operators-Bitwise_NOT--96cd29d6ab.md)
- [!](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md)
- [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)

### Arithmetic operators

- [**](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)
- [*](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)
- [/](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
- [%](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
- [+](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) (Plus)
- [-](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)

### Relational operators

- [&lt;](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) (Less than)
- [&gt;](Web-JavaScript-Reference-Operators-Greater_than--de12bb5542.md) (Greater than)
- [&lt;=](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)
- [&gt;=](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md)
- [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
- [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)

### Equality operators

- [==](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)
- [!=](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md)
- [===](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)
- [!==](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md)

### Bitwise shift operators

- [&lt;&lt;](Web-JavaScript-Reference-Operators-Left_shift--b53e1893e2.md)
- [&gt;&gt;](Web-JavaScript-Reference-Operators-Right_shift--6448527141.md)
- [&gt;&gt;&gt;](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md)

### Binary bitwise operators

- [&amp;](Web-JavaScript-Reference-Operators-Bitwise_AND--9009e28799.md)
- [|](Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md)
- [^](Web-JavaScript-Reference-Operators-Bitwise_XOR--a4c5a64d70.md)

### Binary logical operators

- [&amp;&amp;](Web-JavaScript-Reference-Operators-Logical_AND--c681e78866.md)
- [||](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md)
- [??](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)

### Conditional (ternary) operator

- [(condition ? ifTrue : ifFalse)](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md)

### Assignment operators

- [=](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md)
- [*=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Multiplication_assignment)
- [/=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Division_assignment)
- [%=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Remainder_assignment)
- [+=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Addition_assignment)
- [-=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Subtraction_assignment)
- [&lt;&lt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Left_shift_assignment)
- [&gt;&gt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Right_shift_assignment)
- [&gt;&gt;&gt;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Unsigned_right_shift_assignment)
- [&amp;=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_AND_assignment)
- [^=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_XOR_assignment)
- [|=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Bitwise_OR_assignment)
- [**=](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Operators/Exponentiation_assignment)
- [&amp;&amp;=](Web-JavaScript-Reference-Operators-Logical_AND_assignment--355229133b.md)
- [||=](Web-JavaScript-Reference-Operators-Logical_OR_assignment--2265ee7ad3.md)
- [??=](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md)
- [`[a, b] = arr`, `{ a, b } = obj`](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)

### Yield operators

- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)

### Spread syntax

- [...obj](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)

### Comma operator

- [,](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md)

## Functions

[JavaScript functions.](Web-JavaScript-Reference-Functions--89aa07a2e1.md)

- [Arrow Functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)
- [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)
- [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)
- [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)
- [Method definitions](Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md)
- [getter](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md)
- [setter](Web-JavaScript-Reference-Functions-set--6ec7912b06.md)

## Classes

[JavaScript classes.](Web-JavaScript-Reference-Classes--c65d330ac0.md)

- [constructor](Web-JavaScript-Reference-Classes-constructor--2d58f240b5.md)
- [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md)
- [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md)
- [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md)
- [static](Web-JavaScript-Reference-Classes-static--0076ca4236.md)
- [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md)

## Regular expressions

[JavaScript regular expressions.](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)

- [Backreference: `\1`, `\2`](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
- [Character class escape: `\d`, `\D`, `\w`, `\W`, `\s`, `\S`](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
- [Disjunction: `|`](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)
- [Input boundary assertion: `^`, `$`](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md)
- [Literal character: `a`, `b`](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md)
- [Lookahead assertion: `(?=...)`, `(?!...)`](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- [Lookbehind assertion: `(?<=...)`, `(?<!...)`](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
- [Modifier: `(?ims-ims:...)`](Web-JavaScript-Reference-Regular_expressions-Modifier--56514cb426.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
- [Quantifier: `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}`](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)
- [Unicode character class escape: `\p{...}`, `\P{...}`](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md)
- [Wildcard: `.`](Web-JavaScript-Reference-Regular_expressions-Wildcard--ba4cf005c5.md)
- [Word boundary assertion: `\b`, `\B`](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md)

## Additional reference pages

- [JavaScript technologies overview](Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md)
- [Execution model](Web-JavaScript-Reference-Execution_model--63ab8b6c73.md)
- [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
- [Data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [Trailing commas](Web-JavaScript-Reference-Trailing_commas--55b1771ba7.md)
- [Errors](Web-JavaScript-Reference-Errors--ff05754f62.md)
- [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)
- [Deprecated features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md)
