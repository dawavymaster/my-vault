---
title: 'MDN — Quantifier: *, +, ?, {n}, {n,}, {n,m}'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Quantifier
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b93ca5ac20ddfc3151f38e42b83c285eb93b870525065f459fd7581a67bae69c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 841
---

# MDN — Quantifier: *, +, ?, {n}, {n,}, {n,m}

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](../web-api/Web-API-HTML_Sanitizer_API--2edf651734.md) · [Quantifiers](Web-JavaScript-Guide-Regular_expressions-Quantifiers--87f6b9dbbc.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Capturing group: (...)](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Quantifier) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/quantifier/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/quantifier/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.quantifier`

## Reference text

A **quantifier** repeats an [atom](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) a certain number of times. The quantifier is placed after the atom it applies to.

## Syntax

```regex
// Greedy
atom?
atom*
atom+
atom{count}
atom{min,}
atom{min,max}

// Non-greedy
atom??
atom*?
atom+?
atom{count}?
atom{min,}?
atom{min,max}?
```

> [!NOTE]
> Adding `?` after `{count}` is syntactically valid but practically useless. Since `{count}` always matches exactly `count` times, `atom{count}?` behaves the same as `atom{count}`.

### Parameters

- `atom`
  - : A single [atom](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md).
- `count`
  - : A non-negative integer. The number of times the atom should be repeated.
- `min`
  - : A non-negative integer. The minimum number of times the atom can be repeated.
- `max` *[optional]*
  - : A non-negative integer. The maximum number of times the atom can be repeated. If omitted, the atom can be repeated as many times as needed.

## Description

A quantifier is placed after an [atom](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) to repeat it a certain number of times. It cannot appear on its own. Each quantifier is able to specify a minimum and maximum number that a pattern must be repeated for.

| Quantifier  | Minimum | Maximum  |
| ----------- | ------- | -------- |
| `?`         | 0       | 1        |
| `*`         | 0       | Infinity |
| `+`         | 1       | Infinity |
| `{count}`   | `count` | `count`  |
| `{min,}`    | `min`   | Infinity |
| `{min,max}` | `min`   | `max`    |

For the `{count}`, `{min,}`, and `{min,max}` syntaxes, there cannot be white spaces around the numbers — otherwise, it becomes a [literal](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md) pattern.

```js example-bad
const re = /a{1, 3}/;
re.test("aa"); // false
re.test("a{1, 3}"); // true
```

This behavior is fixed in [Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), where braces cannot appear literally without [escaping](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md). The ability to use `{` and `}` literally without escaping is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

```js-nolint example-bad
/a{1, 3}/u; // SyntaxError: Invalid regular expression: Incomplete quantifier
```

It is a syntax error if the minimum is greater than the maximum.

```js-nolint example-bad
/a{3,2}/; // SyntaxError: Invalid regular expression: numbers out of order in {} quantifier
```

Quantifiers can cause [capturing groups](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) to match multiple times. See the capturing groups page for more information on the behavior in this case.

Each repeated match doesn't have to be the same string.

```js
/[ab]*/.exec("aba"); // ['aba']
```

Quantifiers are _greedy_ by default, which means they try to match as many times as possible until the maximum is reached, or until it's not possible to match further. You can make a quantifier _non-greedy_ by adding a `?` after it. In this case, the quantifier will try to match as few times as possible, only matching more times if it's impossible to match the rest of the pattern with this many repetitions.

```js
/a*/.exec("aaa"); // ['aaa']; the entire input is consumed
/a*?/.exec("aaa"); // ['']; it's possible to consume no characters and still match successfully
/^a*?$/.exec("aaa"); // ['aaa']; it's not possible to consume fewer characters and still match successfully
```

However, as soon as the regex successfully matches the string at some index, it will not try subsequent indices, although that may result in fewer characters being consumed.

```js
/a*?$/.exec("aaa"); // ['aaa']; the match already succeeds at the first character, so the regex never attempts to start matching at the second character
```

Greedy quantifiers may try fewer repetitions if it's otherwise impossible to match the rest of the pattern.

```js
/[ab]+[abc]c/.exec("abbc"); // ['abbc']
```

In this example, `[ab]+` first greedily matches `"abb"`, but `[abc]c` is not able to match the rest of the pattern (`"c"`), so the quantifier is reduced to match only `"ab"`.

Greedy quantifiers avoid matching infinitely many empty strings. If the minimum number of matches is reached and no more characters are being consumed by the atom at this position, the quantifier stops matching. This is why `/(a*)*/.exec("b")` does not result in an infinite loop.

Greedy quantifiers try to match as many _times_ as possible; it does not maximize the _length_ of the match. For example, `/(aa|aabaac|ba)*/.exec("aabaac")` matches `"aa"` and then `"ba"` instead of `"aabaac"`.

Quantifiers apply to a single atom. If you want to quantify a longer pattern or a disjunction, you must [group](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md) it. Quantifiers cannot be applied to [assertions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md).

```js-nolint example-bad
/^*/; // SyntaxError: Invalid regular expression: nothing to repeat
```

In [Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), [lookahead assertions](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) can be quantified. This is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

```js
/(?=a)?b/.test("b"); // true; the lookahead is matched 0 time
```

## Examples

### Removing HTML tags

The following example removes HTML tags enclosed in angle brackets. Note the use of `?` to avoid consuming too many characters at once.

```js
function stripTags(str) {
  return str.replace(/<.+?>/g, "");
}

stripTags("<p><em>lorem</em> <strong>ipsum</strong></p>"); // 'lorem ipsum'
```

The same effect can be achieved with a greedy match, but not allowing the repeated pattern to match `>`.

```js
function stripTags(str) {
  return str.replace(/<[^>]+>/g, "");
}

stripTags("<p><em>lorem</em> <strong>ipsum</strong></p>"); // 'lorem ipsum'
```

> [!WARNING]
> This is for demonstration only — it doesn't handle `>` in attribute values. Use a proper HTML sanitizer like the [HTML sanitizer API](../web-api/Web-API-HTML_Sanitizer_API--2edf651734.md) instead.

### Locating Markdown paragraphs

In Markdown, paragraphs are separated by one or more blank lines. The following example counts all paragraphs in a string by matching two or more line breaks.

```js
function countParagraphs(str) {
  return str.match(/(?:\r?\n){2,}/g).length + 1;
}

countParagraphs(`
Paragraph 1

Paragraph 2
Containing some line breaks, but still the same paragraph

Another paragraph
`); // 3
```

> [!WARNING]
> This is for demonstration only — it doesn't handle line breaks in code blocks or other Markdown block elements like headings. Use a proper Markdown parser instead.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Quantifier)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Quantifier)

## See also

- [Quantifiers](Web-JavaScript-Guide-Regular_expressions-Quantifiers--87f6b9dbbc.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Disjunction: `|`](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
