---
title: 'MDN — Modifier: (?ims-ims:...)'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Modifier
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f02de40d2c01b2fc3c9aeca1e49a6b0f2f15500c794b2d6460b2d0ffa06568af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 793
---

# MDN — Modifier: (?ims-ims:...)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [RegExp.prototype.dotAll](Web-JavaScript-Reference-Global_Objects-RegExp-dotAll--f158878d2a.md) · [RegExp.prototype.exec()](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) · [RegExp.prototype.global](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md) · [RegExp.prototype.hasIndices](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) · [RegExp.prototype.ignoreCase](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Modifier) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/modifier/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/modifier/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.modifier`

## Reference text

A **modifier** overrides [flag](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) settings in a specific part of a regular expression. It can be used to enable or disable flags that change the meanings of certain regex syntax elements. These flags are [`i`](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md), [`m`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline), and [`s`](Web-JavaScript-Reference-Global_Objects-RegExp-dotAll--f158878d2a.md).

## Syntax

```regex
(?flags1:pattern)
(?flags1-flags2:pattern)
```

> [!NOTE]
> JavaScript only has the "bounded" modifier form, where the pattern is placed inside the modifier group. Most other languages that support modifiers have an "unbounded" form, where the modifier is applied until the end of the closest containing group.

### Parameters

- `flags1` *[optional]*
  - : A string of flags to enable. Can contain any combination of `i`, `m`, and `s`.
- `flags2` *[optional]*
  - : A string of flags to disable. Can contain any combination of `i`, `m`, and `s`, but must not contain any flags included in `flags1`.
- `pattern`
  - : A pattern consisting of anything you may use in a regex literal, including a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md).

## Description

Some flags change the meanings of regex syntax elements:

- The [`i`](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) flag makes the regex case-insensitive by making all [literal characters](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md) and [character classes](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) implicitly be lowercase.
- The [`m`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline) flag changes the behavior of [input boundary assertions](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md) `^` and `$` to match the start and end of each line, in addition to the start and end of the input string.
- The [`s`](Web-JavaScript-Reference-Global_Objects-RegExp-dotAll--f158878d2a.md) flag changes the behavior of the [wildcard](Web-JavaScript-Reference-Regular_expressions-Wildcard--ba4cf005c5.md) `.` character to match any character, including line terminators.

Sometimes you may want these changes to only take effect in a specific part of a regex pattern. You can do so by wrapping that part in a modifier. For example:

```js
/(?i:Hello) world/;
```

In this regex, the `i` flag is only enabled for the `Hello` part of the pattern. The `world` part is case-sensitive. Therefore, it matches `Hello world`, `hello world`, and `HELLO world`, but not `HELLO WORLD`. The following is equivalent, by enabling the `i` flag globally, and then disabling it for the `world` part:

```js
/Hello (?-i:world)/i;
```

The `flags1` and `flags2` parameters can contain any combination of `i`, `m`, and `s`. However, the flags must all be unique between `flags1` and `flags2`—you cannot enable or disable a flag twice, or enable a flag and then immediately disable it.

The `flags1` and `flags2` parameters are optional, but at least one must be non-empty. `(?flags1-:pattern)` is a modifier that only enables flags (equivalent to `(?flags1:pattern)`). `(?-flags2:pattern)` is a modifier that only disables flags. `(?:pattern)` is just a [non-capturing group](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md), and `(?-:pattern)` is a syntax error.

Other flags don't make sense in a modifier and are thus syntax errors if included:

- The [`g`](Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md) and [`y`](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md) flags determine how multiple calls to [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) behave and affect matching behavior of the whole regex.
- The [`d`](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) flag enables additional information in the [`exec()`](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) result and affects matching behavior of the whole regex.
- The [`u`](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) and [`v`](Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md) flags change the behavior of the regex engine in a way that's too complex to be locally modified. They also have global effects on the regex, such as how the [`lastIndex`](Web-JavaScript-Reference-Global_Objects-RegExp-lastIndex--029d6df2ed.md) is advanced.

## Examples

### Matching a multiline format only at the start of the string

The following regex defines a format for a multiline string. The first `^` represents the start of the whole input string, by being inside a `(?-m:)` modifier, while all other `^` characters represent the start of a line:

```js
const pattern = /(?-m:^)---\n^title:.*^slug:.*^---/ms;

const input = `---
title: "Modifier: (?ims-ims:...)"
slug: Web/JavaScript/Reference/Regular_expressions/Modifier
---`;

pattern.test(input); // true

// Extra line break at the start of string
const input2 = `\n${input}`;

pattern.test(input2); // false
```

### Matching certain words case-insensitively

Imagine you are finding all variable declarations called `foo` or `bar` (because they are bad names). The word may appear in any case, but you know the keyword is always lowercase, so you can do this:

```js
const pattern = /(?:var|let|const) (?i:foo|bar)\b/;

pattern.test("let foo;"); // true
pattern.test("const BAR = 1;"); // true
pattern.test("Let foo be a number"); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Modifier)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Modifier)

## See also

- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
