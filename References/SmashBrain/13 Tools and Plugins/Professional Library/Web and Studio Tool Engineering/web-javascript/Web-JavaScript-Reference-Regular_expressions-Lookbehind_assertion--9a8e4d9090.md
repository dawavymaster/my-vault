---
title: 'MDN — Lookbehind assertion: (?<=...), (?<!...)'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookbehind_assertion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0a6047de7fdc19bb2b0c2487a16e2f31586af62ca3bf78f1805c58237265902
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 535
---

# MDN — Lookbehind assertion: (?<=...), (?<!...)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) · [Capturing group: (...)](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) · [Disjunction: |](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) · [Input boundary assertion: ^, $](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookbehind_assertion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/lookbehind_assertion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/lookbehind_assertion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.lookbehind_assertion`

## Reference text

A **lookbehind assertion** "looks behind": it attempts to match the previous input with the given pattern, but it does not consume any of the input — if the match is successful, the current position in the input stays the same. It matches each atom in its pattern in the reverse order.

## Syntax

```regex
(?<=pattern)
(?<!pattern)
```

### Parameters

- `pattern`
  - : A pattern consisting of anything you may use in a regex literal, including a [disjunction](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md).

## Description

A regular expression generally matches from left to right. This is why [lookahead](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md) and lookbehind assertions are called as such — lookahead asserts what's on the right, and lookbehind asserts what's on the left.

In order for a `(?<=pattern)` assertion to succeed, the `pattern` must match the input immediately to the left of the current position, but the current position is not changed before matching the subsequent input. The `(?<!pattern)` form negates the assertion — it succeeds if the `pattern` does not match the input immediately to the left of the current position.

Lookbehind generally has the same semantics as lookahead — however, within a lookbehind assertion, the regular expression matches _backwards_. For example,

```js
/(?<=([ab]+)([bc]+))$/.exec("abc"); // ['', 'a', 'bc']
// Not ['', 'ab', 'c']
```

If the lookbehind matches from left to right, it should first greedily match `[ab]+`, which makes the first group capture `"ab"`, and the remaining `"c"` is captured by `[bc]+`. However, because `[bc]+` is matched first, it greedily grabs `"bc"`, leaving only `"a"` for `[ab]+`.

This behavior is reasonable — the matcher does not know where to _start_ the match (because the lookbehind may not be fixed-length), but it does know where to _end_ (at the current position). Therefore, it starts from the current position and works backwards. (Regexes in some other languages forbid non-fixed-length lookbehind to avoid this issue.)

For [quantified](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md) [capturing groups](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) inside the lookbehind, the match furthest to the left of the input string — instead of the one on the right — is captured because of backward matching. See the capturing groups page for more information. [Backreferences](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) inside the lookbehind must appear on the _left_ of the group it's referring to, also due to backward matching. However, [disjunctions](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) are still attempted left-to-right.

## Examples

### Matching strings without consuming them

Similar to [lookaheads](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md), lookbehinds can be used to match strings without consuming them so that only useful information is extracted. For example, the following regex matches the number in a price label:

```js
function getPrice(label) {
  return /(?<=\$)\d+(?:\.\d*)?/.exec(label)?.[0];
}

getPrice("$10.53"); // "10.53"
getPrice("10.53"); // undefined
```

A similar effect can be achieved by [capturing](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) the submatch you are interested in.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookbehind_assertion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Lookbehind_assertion)

## See also

- [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Input boundary assertion: `^`, `$`](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md)
- [Word boundary assertion: `\b`, `\B`](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md)
- [Lookahead assertion: `(?=...)`, `(?!...)`](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
