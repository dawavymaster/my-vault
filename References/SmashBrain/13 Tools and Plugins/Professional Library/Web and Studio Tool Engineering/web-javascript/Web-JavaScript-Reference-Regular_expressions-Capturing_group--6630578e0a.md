---
title: 'MDN — Capturing group: (...)'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Capturing_group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd6eae9527c08d1c2578e0140659d50d7c393c2b092669fde5206028edf29c48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 811
---

# MDN — Capturing group: (...)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) · [RegExp.prototype.exec()](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md) · [RegExp.prototype.hasIndices](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) · [Grouping operator ( )](Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Capturing_group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/capturing_group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/capturing_group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.capturing_group`

## Reference text

A **capturing group** groups a subpattern, allowing you to apply a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) to the entire group or use [disjunctions](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) within it. It memorizes information about the subpattern match, so that you can refer back to it later with a [backreference](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md), or access the information through the [match results](Web-JavaScript-Reference-Global_Objects-RegExp-exec--8de3f8b32f.md).

If you don't need the result of the subpattern match, use a [non-capturing group](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md) instead, which improves performance and avoids refactoring hazards.

## Syntax

```regex
(pattern)
```

### Parameters

- `pattern`
  - : A pattern consisting of anything you may use in a regex literal, including a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md).

## Description

A capturing group acts like the [grouping operator](Web-JavaScript-Reference-Operators-Grouping--ce973b9f2b.md) in JavaScript expressions, allowing you to use a subpattern as a single [atom](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md).

Capturing groups are numbered by the order of their opening parentheses. The first capturing group is numbered `1`, the second `2`, and so on. [Named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) are also capturing groups and are numbered together with other (unnamed) capturing groups. The information of the capturing group's match can be accessed through:

- The return value (which is an array) of [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec), [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match), and [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll)
- The `pN` parameters of the [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace) and [String.prototype.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replaceAll) methods' `replacement` callback function
- [Backreferences](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) within the same pattern

> [!NOTE]
> Even in `exec()`'s result array, capturing groups are accessed by numbers `1`, `2`, etc., because the `0` element is the entire match. `\0` is not a backreference, but a [character escape](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) for the NUL character.

Capturing groups in the regex source code correspond to their results one-to-one. If a capturing group is not matched (for example, it belongs to an unmatched alternative in a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)), the corresponding result is `undefined`.

```js
/(ab)|(cd)/.exec("cd"); // ['cd', undefined, 'cd']
```

Capturing groups can be [quantified](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md). In this case, the match information corresponding to this group is the last match of the group.

```js
/([ab])+/.exec("abc"); // ['ab', 'b']; because "b" comes after "a", this result overwrites the previous one
```

Capturing groups can be used in [lookahead](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) and [lookbehind](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md) assertions. Because lookbehind assertions match their atoms backwards, the final match corresponding to this group is the one that appears to the _left_ end of the string. However, the indices of the match groups still correspond to their relative locations in the regex source.

```js
/c(?=(ab))/.exec("cab"); // ['c', 'ab']
/(?<=(a)(b))c/.exec("abc"); // ['c', 'a', 'b']
/(?<=([ab])+)c/.exec("abc"); // ['c', 'a']; because "a" is seen by the lookbehind after the lookbehind has seen "b"
```

Capturing groups can be nested, in which case the outer group is numbered first, then the inner group, because they are ordered by their opening parentheses. If a nested group is repeated by a quantifier, then each time the group matches, the subgroups' results are all overwritten, sometimes with `undefined`.

```js
/((a+)?(b+)?(c))*/.exec("aacbbbcac"); // ['aacbbbcac', 'ac', 'a', undefined, 'c']
```

In the example above, the outer group is matched three times:

1. Matches `"aac"`, with subgroups `"aa"`, `undefined`, and `"c"`.
2. Matches `"bbbc"`, with subgroups `undefined`, `"bbb"`, and `"c"`.
3. Matches `"ac"`, with subgroups `"a"`, `undefined`, and `"c"`.

The `"bbb"` result from the second match is not preserved, because the third match overwrites it with `undefined`.

You can get the start and end indices of each capturing group in the input string by using the [`d`](Web-JavaScript-Reference-Global_Objects-RegExp-hasIndices--b91c5ff01f.md) flag. This creates an extra `indices` property on the array returned by `exec()`.

You can optionally specify a name to a capturing group, which helps avoid pitfalls related to group positions and indexing. See [Named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) for more information.

Parentheses have other purposes in different regex syntaxes. For example, they also enclose lookahead and lookbehind assertions. Because these syntaxes all start with `?`, and `?` is a [quantifier](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) which normally cannot occur directly after `(`, this does not lead to ambiguities.

## Examples

### Matching date

The following example matches a date in the format `YYYY-MM-DD`:

```js
function parseDate(input) {
  const parts = /^(\d{4})-(\d{2})-(\d{2})$/.exec(input);
  if (!parts) {
    return null;
  }
  return parts.slice(1).map((p) => parseInt(p, 10));
}

parseDate("2019-01-01"); // [2019, 1, 1]
parseDate("2019-06-19"); // [2019, 6, 19]
```

### Pairing quotes

The following function matches the `title='xxx'` and `title="xxx"` patterns in a string. To ensure the quotes match, we use a backreference to refer to the first quote. Accessing the second capturing group (`[2]`) returns the string between the matching quote characters:

```js
function parseTitle(metastring) {
  return metastring.match(/title=(["'])(.*?)\1/)[2];
}

parseTitle('title="foo"'); // 'foo'
parseTitle("title='foo' lang='en'"); // 'foo'
parseTitle('title="Named capturing groups\' advantages"'); // "Named capturing groups' advantages"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Capturing_group)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Capturing_group)

## See also

- [Groups and backreferences](Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Backreference: `\1`, `\2`](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)
