---
title: 'MDN — Named capturing group: (?<name>...)'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e2e96376db00333c4a78677337fefc1acc0ce4af93e0b0bc80a3d64e8080959
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 524
---

# MDN — Named capturing group: (?<name>...)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [RegExp.prototype.hasIndices](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Capturing group: (...)](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) · [Disjunction: |](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/named_capturing_group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/named_capturing_group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.named_capturing_group`

## Reference text

A **named capturing group** is a particular kind of [capturing group](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) that allows you to give a name to the group. The group's matching result can later be identified by this name instead of by its index in the pattern.

## Syntax

```regex
(?<name>pattern)
```

### Parameters

- `pattern`
  - : A pattern consisting of anything you may use in a regex literal, including a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md).
- `name`
  - : The name of the group. Must be a valid [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md).

## Description

Named capturing groups can be used just like capturing groups — they also have their match index in the result array, and they can be referenced through `\1`, `\2`, etc. The only difference is that they can be _additionally_ referenced by their name. The information of the capturing group's match can be accessed through:

- The `groups` property of the return value of [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec), [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match), and [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll)
- The `groups` parameter of the [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace) and [String.prototype.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replaceAll) methods' `replacement` callback function
- [Named backreferences](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md) within the same pattern

All names must be unique within the same pattern. Multiple named capturing groups with the same name result in a syntax error.

```js-nolint example-bad
/(?<name>)(?<name>)/; // SyntaxError: Invalid regular expression: Duplicate capture group name
```

This restriction is relaxed if the duplicate named capturing groups are not in the same [disjunction alternative](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md), so for any string input, only one named capturing group can actually be matched. This is a much newer feature, so check [browser compatibility](#browser_compatibility) before using it.

```js
/(?<year>\d{4})-\d{2}|\d{2}-(?<year>\d{4})/;
// Works; "year" can either come before or after the hyphen
```

Named capturing groups will all be present in the result. If a named capturing group is not matched (for example, it belongs to an unmatched alternative in a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)), the corresponding property on the `groups` object has value `undefined`.

```js
/(?<ab>ab)|(?<cd>cd)/.exec("cd").groups; // [Object: null prototype] { ab: undefined, cd: 'cd' }
```

You can get the start and end indices of each named capturing group in the input string by using the [`d`](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) flag. In addition to accessing them on the `indices` property on the array returned by `exec()`, you can also access them by their names on `indices.groups`.

Compared to unnamed capturing groups, named capturing groups have the following advantages:

- They allow you to provide a descriptive name for each submatch result.
- They allow you to access submatch results without having to remember the order in which they appear in the pattern.
- When refactoring code, you can change the order of capturing groups without worrying about breaking other references.

## Examples

### Using named capturing groups

The following example parses a timestamp and an author name from a Git log entry (output with `git log --format=%ct,%an -- filename`):

```js
function parseLog(entry) {
  const { author, timestamp } = /^(?<timestamp>\d+),(?<author>.+)$/.exec(
    entry,
  ).groups;
  return `${author} committed on ${new Date(
    parseInt(timestamp, 10) * 1000,
  ).toLocaleString()}`;
}

parseLog("1560979912,Caroline"); // "Caroline committed on 6/19/2019, 5:31:52 PM"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group)

## See also

- [Polyfill of named capturing groups in `core-js`](https://github.com/zloirock/core-js#ecmascript-string-and-regexp)
- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
- [ESLint rule: `prefer-named-capture-group`](https://eslint.org/docs/latest/rules/prefer-named-capture-group)
