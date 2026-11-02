---
title: 'MDN — Lookahead assertion: (?=...), (?!...)'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookahead_assertion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 85031d21310378d72a4f266f32f5ce638cc231ca52da0055a70da2364ec05443
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1023
---

# MDN — Lookahead assertion: (?=...), (?!...)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookahead_assertion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/lookahead_assertion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/lookahead_assertion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.lookahead_assertion`

## Reference text

A **lookahead assertion** "looks ahead": it attempts to match the subsequent input with the given pattern, but it does not consume any of the input — if the match is successful, the current position in the input stays the same.

## Syntax

```regex
(?=pattern)
(?!pattern)
```

### Parameters

- `pattern`
  - : A pattern consisting of anything you may use in a regex literal, including a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md).

## Description

A regular expression generally matches from left to right. This is why lookahead and [lookbehind](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md) assertions are called as such — lookahead asserts what's on the right, and lookbehind asserts what's on the left.

In order for a `(?=pattern)` assertion to succeed, the `pattern` must match the text after the current position, but the current position is not changed. The `(?!pattern)` form negates the assertion — it succeeds if the `pattern` does not match at the current position.

The `pattern` can contain [capturing groups](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md). See the capturing groups page for more information on the behavior in this case.

Unlike other regular expression operators, there's no backtracking into a lookahead — this behavior is inherited from Perl. This only matters when the `pattern` contains [capturing groups](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) and the pattern following the lookahead contains [backreferences](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) to those captures. For example:

```js
/(?=(a+))a*b\1/.exec("baabac"); // ['aba', 'a']
// Not ['aaba', 'a']
```

The matching of the pattern above happens as follows:

1. The lookahead `(a+)` succeeds before the first `"a"` in `"baabac"`, and `"aa"` is captured because the quantifier is greedy.
2. `a*b` matches the `"aab"` in `"baabac"` because lookaheads don't consume their matched strings.
3. `\1` does not match the following string, because that requires 2 `"a"`s, but only 1 is available. So the matcher backtracks, but it doesn't go into the lookahead, so the capturing group cannot be reduced to 1 `"a"`, and the entire match fails at this point.
4. `exec()` re-attempts matching at the next position — before the second `"a"`. This time, the lookahead matches `"a"`, and `a*b` matches `"ab"`. The backreference `\1` matches the captured `"a"`, and the match succeeds.

If the regex is able to backtrack into the lookahead and revise the choice made in there, then the match would succeed at step 3 by `(a+)` matching the first `"a"` (instead of the first two `"a"`s) and `a*b` matching `"aab"`, without even re-attempting the next input position.

Negative lookaheads can contain capturing groups as well, but backreferences only make sense within the `pattern`, because if matching continues, `pattern` would necessarily be unmatched (otherwise the assertion fails). This means outside of the `pattern`, backreferences to those capturing groups in negative lookaheads always succeed. For example:

```js
/(.*?)a(?!(a+)b\2c)\2(.*)/.exec("baaabaac"); // ['baaabaac', 'ba', undefined, 'abaac']
```

The matching of the pattern above happens as follows:

1. The `(.*?)` pattern is non-greedy, so it starts by matching nothing. However, the next character is `a`, which fails to match `"b"` in the input.
2. The `(.*?)` pattern matches `"b"` so that the `a` in the pattern matches the first `"a"` in `"baaabaac"`.
3. At this position, the lookahead succeeds to match, because if `(a+)` matches `"aa"`, then `(a+)b\2c` matches `"aabaac"`. This causes the assertion to fail, so the matcher backtracks.
4. The `(.*?)` pattern matches the `"ba"` so that the `a` in the pattern matches the second `"a"` in `"baaabaac"`.
5. At this position, the lookahead fails to match, because the remaining input does not follow the pattern "any number of `"a"`s, a `"b"`, the same number of `"a"`s, a `c`". This causes the assertion to succeed.
6. However, because nothing was matched within the assertion, the `\2` backreference has no value, so it matches the empty string. This causes the rest of the input to be consumed by the `(.*)` at the end.

Normally, assertions cannot be [quantified](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md). However, in [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), lookahead assertions can be quantified. This is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

```js
/(?=a)?b/.test("b"); // true; the lookahead is matched 0 time
```

## Examples

### Matching strings without consuming them

Sometimes it's useful to validate that the matched string is followed by something without returning that as the result. The following example matches a string that is followed by a comma/period, but the punctuation is not included in the result:

```js
function getFirstSubsentence(str) {
  return /^.*?(?=[,.])/.exec(str)?.[0];
}

getFirstSubsentence("Hello, world!"); // "Hello"
getFirstSubsentence("Thank you."); // "Thank you"
```

A similar effect can be achieved by [capturing](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) the submatch you are interested in.

### Pattern subtraction and intersection

Using lookahead, you can match a string multiple times with different patterns, which allows you to express complex relationships like subtraction (is X but not Y) and intersection (is both X and Y).

The following example matches any [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) that's not a [reserved word](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) (only showing three reserved words here for brevity; more reserved words can be added to this disjunction). The `[$_\p{ID_Start}][$\p{ID_Continue}]*` syntax describes exactly the set of identifier strings in the language spec; you can read more about identifiers in [lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) and the `\p` escape in [Unicode character class escape](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md).

```js
function isValidIdentifierName(str) {
  const re = /^(?!(?:break|case|catch)$)[$_\p{ID_Start}][$\p{ID_Continue}]*$/u;
  return re.test(str);
}

isValidIdentifierName("break"); // false
isValidIdentifierName("foo"); // true
isValidIdentifierName("cases"); // true
```

The following example matches a string that's both ASCII and can be used as an identifier part:

```js
function isASCIIIDPart(char) {
  return /^(?=\p{ASCII}$)\p{ID_Start}$/u.test(char);
}

isASCIIIDPart("a"); // true
isASCIIIDPart("α"); // false
isASCIIIDPart(":"); // false
```

If you are doing intersection and subtraction with finitely many characters, you may want to use the [character set intersection](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) syntax enabled with the `v` flag.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookahead_assertion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookahead_assertion)

## See also

- [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Input boundary assertion: `^`, `$`](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md)
- [Word boundary assertion: `\b`, `\B`](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md)
- [Lookbehind assertion: `(?<=...)`, `(?<!...)`](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
