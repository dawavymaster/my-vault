---
title: MDN — Numbers and strings
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_strings
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e089b5cbcec9b195e0ebbd59612e964a210ea85a35b8cf42e222c1cb68e68ee5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1834
---

# MDN — Numbers and strings

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Expressions and operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md) · [Internationalization](Web-JavaScript-Guide-Internationalization--0d6e1ee681.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [JavaScript reference](Web-JavaScript-Reference--e79955d7b9.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_strings) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/numbers_and_strings/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/numbers_and_strings/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN PreviousNext — Web/JavaScript/Guide/Expressions_and_operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_strings)

This chapter introduces the two most fundamental data types in JavaScript: numbers and strings. We will introduce their underlying representations, and functions used to work with and perform calculations on them.

## Numbers

In JavaScript, numbers are implemented in [double-precision 64-bit binary format IEEE 754](https://en.wikipedia.org/wiki/Double-precision_floating-point_format) (i.e., a number between ±2^−1022 and ±2^+1023, or about ±10^−308 to ±10^+308, with a numeric precision of 53 bits). Integer values up to ±2^53 − 1 can be represented exactly.

In addition to being able to represent floating-point numbers, the number type has three symbolic values: [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity), `-Infinity`, and [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) (not-a-number).

See also [JavaScript data types and structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) for context with other primitive types in JavaScript.

You can use four types of number literals: decimal, binary, octal, and hexadecimal.

### Decimal numbers

```js-nolint
1234567890
42
```

Decimal literals can start with a zero (`0`) followed by another decimal digit, but if all digits after the leading `0` are smaller than 8, the number is interpreted as an octal number. This is considered a legacy syntax, and number literals prefixed with `0`, whether interpreted as octal or decimal, cause a syntax error in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) — so, use the `0o` prefix instead.

```js-nolint example-bad
0888 // 888 parsed as decimal
0777 // parsed as octal, 511 in decimal
```

### Binary numbers

Binary number syntax uses a leading zero followed by a lowercase or uppercase Latin letter "B" (`0b` or `0B`). If the digits after the `0b` are not 0 or 1, the following [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) is thrown: "Missing binary digits after 0b".

```js-nolint
0b10000000000000000000000000000000 // 2147483648
0b01111111100000000000000000000000 // 2139095040
0B00000000011111111111111111111111 // 8388607
```

### Octal numbers

The standard syntax for octal numbers is to prefix them with `0o`. For example:

```js-nolint
0O755 // 493
0o644 // 420
```

There's also a legacy syntax for octal numbers — by prefixing the octal number with a zero: `0644 === 420` and `"\045" === "%"`. If the digits after the `0` are outside the range 0 through 7, the number will be interpreted as a decimal number.

```js
const n = 0755; // 493
const m = 0644; // 420
```

[Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) forbids this octal syntax.

### Hexadecimal numbers

Hexadecimal number syntax uses a leading zero followed by a lowercase or uppercase Latin letter "X" (`0x` or `0X`). If the digits after 0x are outside the range (0123456789ABCDEF), the following [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) is thrown: "Identifier starts immediately after numeric literal".

```js-nolint
0xFFFFFFFFFFFFF // 4503599627370495
0xabcdef123456  // 188900967593046
0XA             // 10
```

### Exponentiation

```js-nolint
0e-5   // 0
0e+5   // 0
5e1    // 50
175e-2 // 1.75
1e3    // 1000
1e-3   // 0.001
1E3    // 1000
```

### Numeric separators

For all literal syntaxes shown above, an underscore (`_`) can be inserted between digits to improve readability.

```js-nolint
1_000_000_000_000
1_050.95
0b1010_0001_1000_0101
0o2_2_5_6
0xA0_B0_C0
1_000_000_000_000_000_000_000n
```

See the [lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) reference for more details about number literals.

## Number object

The built-in [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) object has properties for numerical constants, such as maximum value, not-a-number, and infinity. You cannot change the values of these properties and you use them as follows:

```js
const biggestNum = Number.MAX_VALUE;
const smallestNum = Number.MIN_VALUE;
const infiniteNum = Number.POSITIVE_INFINITY;
const negInfiniteNum = Number.NEGATIVE_INFINITY;
const notANum = Number.NaN;
```

You always refer to a property of the predefined `Number` object as shown above, and not as a property of a `Number` object you create yourself.

The following table summarizes the `Number` object's properties.

| Property                               | Description                                                                                                                                |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| [Number.MAX_VALUE](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_VALUE)         | The largest positive representable number (`1.7976931348623157e+308`)                                                                      |
| [Number.MIN_VALUE](Web-JavaScript-Reference-Global_Objects-Number-MIN_VALUE--667da02271.md)         | The smallest positive representable number (`5e-324`)                                                                                      |
| [Number.NaN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/NaN)               | Special "not a number" value                                                                                                               |
| [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md) | Special negative infinite value; returned on overflow                                                                                      |
| [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md) | Special positive infinite value; returned on overflow                                                                                      |
| [Number.EPSILON](Web-JavaScript-Reference-Global_Objects-Number-EPSILON--146c199bd7.md)           | Difference between `1` and the smallest value greater than `1` that can be represented as a [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) (`2.220446049250313e-16`) |
| [Number.MIN_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MIN_SAFE_INTEGER--8fe0303312.md)  | Minimum safe integer in JavaScript (−2^53 + 1, or `−9007199254740991`)                                                                     |
| [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)  | Maximum safe integer in JavaScript (+2^53 − 1, or `+9007199254740991`)                                                                     |

| Method                               | Description                                                                                                                           |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| [Number.parseFloat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/parseFloat)    | Parses a string argument and returns a floating point number. Same as the global [parseFloat()](Web-JavaScript-Reference-Global_Objects-parseFloat--dd6f3e2b14.md) function.                 |
| [Number.parseInt()](Web-JavaScript-Reference-Global_Objects-Number-parseInt--5c0ce1175b.md)      | Parses a string argument and returns an integer of the specified radix or base. Same as the global [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md) function. |
| [Number.isFinite()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isFinite)      | Determines whether the passed value is a finite number.                                                                               |
| [Number.isInteger()](Web-JavaScript-Reference-Global_Objects-Number-isInteger--5b49cefd07.md)     | Determines whether the passed value is an integer.                                                                                    |
| [Number.isNaN()](Web-JavaScript-Reference-Global_Objects-Number-isNaN--76ae62f532.md)         | Determines whether the passed value is [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md). More robust version of the original global [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md).           |
| [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md) | Determines whether the provided value is a number that is a _safe integer_.                                                           |

The `Number` prototype provides methods for retrieving information from `Number` objects in various formats. The following table summarizes the methods of `Number.prototype`.

| Method                                                | Description                                                                                |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| [toExponential()](Web-JavaScript-Reference-Global_Objects-Number-toExponential--12947bdcce.md) | Returns a string representing the number in exponential notation.                          |
| [toFixed()](Web-JavaScript-Reference-Global_Objects-Number-toFixed--93590a3224.md)             | Returns a string representing the number in fixed-point notation.                          |
| [toPrecision()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toPrecision)     | Returns a string representing the number to a specified precision in fixed-point notation. |

## Math object

The built-in [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) object has properties and methods for mathematical constants and functions. For example, the `Math` object's `PI` property has the value of pi (3.141…), which you would use in an application as

```js
Math.PI;
```

Similarly, standard mathematical functions are methods of `Math`. These include trigonometric, logarithmic, exponential, and other functions. For example, if you want to use the trigonometric function sine, you would write

```js
Math.sin(1.56);
```

Note that all trigonometric methods of `Math` take arguments in radians.

The following table summarizes the `Math` object's methods.

<table class="standard-table">
  <caption>
    Methods of
    <code>Math</code>
  </caption>
  <thead>
    <tr>
      <th scope="col">Method</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[abs()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/abs)</td>
      <td>Absolute value</td>
    </tr>
    <tr>
      <td>
        [sin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sin),
        [cos()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/cos),
        [tan()](Web-JavaScript-Reference-Global_Objects-Math-tan--bf5fee2425.md)
      </td>
      <td>Standard trigonometric functions; with the argument in radians.</td>
    </tr>
    <tr>
      <td>
        [asin()](Web-JavaScript-Reference-Global_Objects-Math-asin--95d0771160.md),
        [acos()](Web-JavaScript-Reference-Global_Objects-Math-acos--9ad19ad1fc.md),
        [atan()](Web-JavaScript-Reference-Global_Objects-Math-atan--853f79dd8f.md),
        [atan2()](Web-JavaScript-Reference-Global_Objects-Math-atan2--06e2f1afba.md)
      </td>
      <td>Inverse trigonometric functions; return values in radians.</td>
    </tr>
    <tr>
      <td>
        [sinh()](Web-JavaScript-Reference-Global_Objects-Math-sinh--875f6294fa.md),
        [cosh()](Web-JavaScript-Reference-Global_Objects-Math-cosh--ee99f59be5.md),
        [tanh()](Web-JavaScript-Reference-Global_Objects-Math-tanh--e78c098ef1.md)
      </td>
      <td>Hyperbolic functions; argument in hyperbolic angle.</td>
    </tr>
    <tr>
      <td>
        [asinh()](Web-JavaScript-Reference-Global_Objects-Math-asinh--afbc3ef90e.md),
        [acosh()](Web-JavaScript-Reference-Global_Objects-Math-acosh--ab840439eb.md),
        [atanh()](Web-JavaScript-Reference-Global_Objects-Math-atanh--7faa5a08c8.md)
      </td>
      <td>Inverse hyperbolic functions; return values in hyperbolic angle.</td>
    </tr>
    <tr>
      <td>
        <p>
          [pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md),
          [exp()](Web-JavaScript-Reference-Global_Objects-Math-exp--5236c2c677.md),
          [expm1()](Web-JavaScript-Reference-Global_Objects-Math-expm1--33744fd8a1.md),
          [log()](Web-JavaScript-Reference-Global_Objects-Math-log--dfb9bc090f.md),
          [log10()](Web-JavaScript-Reference-Global_Objects-Math-log10--85b564dd43.md),
          [log1p()](Web-JavaScript-Reference-Global_Objects-Math-log1p--9426c9c70d.md),
          [log2()](Web-JavaScript-Reference-Global_Objects-Math-log2--f81c345c5c.md)
        </p>
      </td>
      <td>Exponential and logarithmic functions.</td>
    </tr>
    <tr>
      <td>
        [floor()](Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md),
        [ceil()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/ceil)
      </td>
      <td>
        Returns the largest/smallest integer less/greater than or equal to an
        argument.
      </td>
    </tr>
    <tr>
      <td>
        [min()](Web-JavaScript-Reference-Global_Objects-Math-min--196a9f37a7.md),
        [max()](Web-JavaScript-Reference-Global_Objects-Math-max--6b89bdeed3.md)
      </td>
      <td>
        Returns the minimum or maximum (respectively) value of a comma separated
        list of numbers as arguments.
      </td>
    </tr>
    <tr>
      <td>[random()](Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md)</td>
      <td>Returns a random number between 0 and 1.</td>
    </tr>
    <tr>
      <td>
        [round()](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md),
        [fround()](Web-JavaScript-Reference-Global_Objects-Math-fround--b6e69828e6.md),
        [trunc()](Web-JavaScript-Reference-Global_Objects-Math-trunc--319b47da26.md),
      </td>
      <td>Rounding and truncation functions.</td>
    </tr>
    <tr>
      <td>
        [sqrt()](Web-JavaScript-Reference-Global_Objects-Math-sqrt--5da4120205.md),
        [cbrt()](Web-JavaScript-Reference-Global_Objects-Math-cbrt--f7155d4417.md),
        [hypot()](Web-JavaScript-Reference-Global_Objects-Math-hypot--0c94d6db65.md)
      </td>
      <td>
        Square root, cube root, Square root of the sum of square arguments.
      </td>
    </tr>
    <tr>
      <td>[sign()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/sign)</td>
      <td>
        The sign of a number, indicating whether the number is positive,
        negative or zero.
      </td>
    </tr>
    <tr>
      <td>
        [clz32()](Web-JavaScript-Reference-Global_Objects-Math-clz32--26f604e01e.md),<br />[imul()](Web-JavaScript-Reference-Global_Objects-Math-imul--0a451960c4.md)
      </td>
      <td>
        Number of leading zero bits in the 32-bit binary representation.<br />The
        result of the C-like 32-bit multiplication of the two arguments.
      </td>
    </tr>
  </tbody>
</table>

Unlike many other objects, you never create a `Math` object of your own. You always use the built-in `Math` object.

## BigInts

One shortcoming of number values is they only have 64 bits. In practice, due to using IEEE 754 encoding, they cannot represent any integer larger than [`Number.MAX_SAFE_INTEGER`](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) (which is 2<sup>53</sup> - 1) accurately. To solve the need of encoding binary data and to interoperate with other languages that offer wide integers like `i64` (64-bit integers) and `i128` (128-bit integers), JavaScript also offers another data type to represent _arbitrarily large integers_: [`BigInt`](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).

A BigInt can be defined as an integer literal suffixed by `n`:

```js
const b1 = 123n;
// Can be arbitrarily large.
const b2 = -1234567890987654321n;
```

BigInts can also be constructed from number values or string values using the [`BigInt`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) constructor.

```js
const b1 = BigInt(123);
// Using a string prevents loss of precision, since long number
// literals don't represent what they seem like.
const b2 = BigInt("-1234567890987654321");
```

Conceptually, a BigInt is just an arbitrarily long sequence of bits which encodes an integer. You can safely do any arithmetic operations without losing precision or over-/underflowing.

```js
const integer = 12 ** 34; // 4.9222352429520264e+36; only has limited precision
const bigint = 12n ** 34n; // 4922235242952026704037113243122008064n
```

Compared to numbers, BigInt values yield higher precision when representing large _integers_; however, they cannot represent _floating-point numbers_. For example, division would round to zero:

```js
const bigintDiv = 5n / 2n; // 2n, because there's no 2.5 in BigInt
```

`Math` functions cannot be used on BigInt values; they only work with numbers.

Choosing between BigInt and number depends on your use-case and your input's range. The precision of numbers should be able to accommodate most day-to-day tasks already, and BigInts are most suitable for handling binary data.

Read more about what you can do with BigInt values in the [Expressions and Operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md) section, or the [BigInt reference](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).

## Strings

JavaScript's [String](https://developer.mozilla.org/en-US/docs/Glossary/String) type is used to represent textual data. It is a set of "elements" of 16-bit unsigned integer values (UTF-16 code units). Each element in the String occupies a position in the String. The first element is at index 0, the next at index 1, and so on. The length of a String is the number of elements in it. You can create strings using string literals or string objects.

### String literals

You can declare strings in source code using either single or double quotes:

```js-nolint
'foo'
"bar"
```

Within a string literal, most characters can be entered literally. The only exceptions are the backslash (`\`, which starts an escape sequence), the quote character being used to enclose the string, which terminates the string, and the newline character, which is a syntax error if not preceded by a backslash.

More advanced strings can be created using escape sequences:

#### Hexadecimal escape sequences

The number after \x is interpreted as a [hexadecimal](https://en.wikipedia.org/wiki/Hexadecimal) number.

```js-nolint
"\xA9" // "©"
```

#### Unicode escape sequences

The Unicode escape sequences require at least four hexadecimal digits following `\u`.

```js-nolint
"\u00A9" // "©"
```

#### Unicode code point escapes

With Unicode code point escapes, any character can be escaped using hexadecimal numbers so that it is possible to use Unicode code points up to `0x10FFFF`. With the four-digit Unicode escapes it is often necessary to write the surrogate halves separately to achieve the same result.

See also [String.fromCodePoint()](Web-JavaScript-Reference-Global_Objects-String-fromCodePoint--3e27831ec8.md) or [String.prototype.codePointAt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/codePointAt).

```js-nolint
"\u{2F804}"

// the same with simple Unicode escapes
"\uD87E\uDC04"
```

## String object

You can call methods directly on a string value:

```js
console.log("hello".toUpperCase()); // HELLO
```

The following methods are available on [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values:

- Query: get the character or character code at a particular string index. Methods include [at()](Web-JavaScript-Reference-Global_Objects-String-at--6895faf2ae.md), [charAt()](Web-JavaScript-Reference-Global_Objects-String-charAt--6bd9156ee3.md), [charCodeAt()](Web-JavaScript-Reference-Global_Objects-String-charCodeAt--0bd2a1171d.md), and [codePointAt()](Web-JavaScript-Reference-Global_Objects-String-codePointAt--4443d2e3a1.md).
- Search: get information about a substring that conforms to a pattern, or test if a particular substring exists. Methods include [indexOf()](Web-JavaScript-Reference-Global_Objects-String-indexOf--9c39da149b.md), [lastIndexOf()](Web-JavaScript-Reference-Global_Objects-String-lastIndexOf--4c8723de4a.md), [startsWith()](Web-JavaScript-Reference-Global_Objects-String-startsWith--3c5a43f8c4.md), [endsWith()](Web-JavaScript-Reference-Global_Objects-String-endsWith--b4a4020df4.md), [includes()](Web-JavaScript-Reference-Global_Objects-String-includes--59e7aa2f16.md), [match()](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md), [matchAll()](Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md), and [search()](Web-JavaScript-Reference-Global_Objects-String-search--f97f3f40ba.md)
- Composition: combine strings into a longer string. Methods include [padStart()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/padStart), [padEnd()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/padEnd), [concat()](Web-JavaScript-Reference-Global_Objects-String-concat--b937f86be7.md), and [repeat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/repeat).
- Decomposition: break a string into smaller strings. Methods include [split()](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md), [slice()](Web-JavaScript-Reference-Global_Objects-String-slice--0fa86ebc42.md), [substring()](Web-JavaScript-Reference-Global_Objects-String-substring--5ab71b9f5c.md), [substr()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/substr), [trim()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trim), [trimStart()](Web-JavaScript-Reference-Global_Objects-String-trimStart--401c533901.md), and [trimEnd()](Web-JavaScript-Reference-Global_Objects-String-trimEnd--b81b2f585c.md).
- Transformation: return a new string based on the current string's content. Methods include [toLowerCase()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLowerCase), [toUpperCase()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toUpperCase), [toLocaleLowerCase()](Web-JavaScript-Reference-Global_Objects-String-toLocaleLowerCase--40af2789da.md), [toLocaleUpperCase()](Web-JavaScript-Reference-Global_Objects-String-toLocaleUpperCase--82d0f46005.md), [normalize()](Web-JavaScript-Reference-Global_Objects-String-normalize--15bfe37057.md), and [toWellFormed()](Web-JavaScript-Reference-Global_Objects-String-toWellFormed--067e5807cc.md).

When working with strings, there are two other objects that provide important functionality for string manipulation: [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) and [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md). They are introduced in [regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) and [internationalization](Web-JavaScript-Guide-Internationalization--0d6e1ee681.md) respectively.

## Template literals

[Template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md) are string literals allowing embedded expressions. You can use multi-line strings and string interpolation features with them.

Template literals are enclosed by backtick ([grave accent](https://en.wikipedia.org/wiki/Grave_accent)) characters (`` ` ``) instead of double or single quotes. Template literals can contain placeholders. These are indicated by the dollar sign and curly braces (`${expression}`).

### Multi-lines

Any new line characters inserted in the source are part of the template literal. Using normal strings, you would have to use the following syntax in order to get multi-line strings:

```js
console.log(
  "string text line 1\n\
string text line 2",
);
// "string text line 1
// string text line 2"
```

To get the same effect with multi-line strings, you can now write:

```js
console.log(`string text line 1
string text line 2`);
// "string text line 1
// string text line 2"
```

### Embedded expressions

In order to embed expressions within normal strings, you would use the following syntax:

```js
const five = 5;
const ten = 10;
console.log(
  "Fifteen is " + (five + ten) + " and not " + (2 * five + ten) + ".",
);
// "Fifteen is 15 and not 20."
```

Now, with template literals, you are able to make use of the syntactic sugar making substitutions like this more readable:

```js
const five = 5;
const ten = 10;
console.log(`Fifteen is ${five + ten} and not ${2 * five + ten}.`);
// "Fifteen is 15 and not 20."
```

For more information, read about [Template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md) in the [JavaScript reference](Web-JavaScript-Reference--e79955d7b9.md).

[MDN PreviousNext — Web/JavaScript/Guide/Expressions_and_operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_strings)
