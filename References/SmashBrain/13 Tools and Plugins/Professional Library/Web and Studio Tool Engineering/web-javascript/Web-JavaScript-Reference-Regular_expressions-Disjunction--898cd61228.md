---
title: 'MDN — Disjunction: |'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Disjunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8584f0f1be6c13f871a0f4bb39fde8ab27edd2700c5118b801de9510237603d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — Disjunction: |

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character class: ..., ^...](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) · [Input boundary assertion: ^, $](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md) · [Lookbehind assertion: (?<=...), (?<!...)](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md) · [Non-capturing group: (?:...)](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Disjunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/disjunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/disjunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.disjunction`

## Reference text

A **disjunction** specifies multiple alternatives. Any alternative matching the input causes the entire disjunction to be matched.

## Syntax

```regex
alternative1|alternative2
alternative1|alternative2|alternative3|…
```

### Parameters

- `alternativeN`
  - : One alternative pattern, composed of a sequence of [atoms and assertions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md). Successfully matching one alternative causes the entire disjunction to be matched.

## Description

The `|` regular expression operator separates two or more _alternatives_. The pattern first tries to match the first alternative; if it fails, it tries to match the second one, and so on. For example, the following matches `"a"` instead of `"ab"`, because the first alternative already matches successfully:

```js
/a|ab/.exec("abc"); // ['a']
```

The `|` operator has the lowest precedence in a regular expression. If you want to use a disjunction as a part of a bigger pattern, you must [group](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md) it.

When a grouped disjunction has more expressions after it, the matching begins by selecting the first alternative and attempting to match the rest of the regular expression. If the rest of the regular expression fails to match, the matcher tries the next alternative instead. For example,

```js
/(?:(a)|(ab))(?:(c)|(bc))/.exec("abc"); // ['abc', 'a', undefined, undefined, 'bc']
// Not ['abc', undefined, 'ab', 'c', undefined]
```

This is because by selecting `a` in the first alternative, it's possible to select `bc` in the second alternative and result in a successful match. This process is called _backtracking_, because the matcher first goes beyond the disjunction and then comes back to it when subsequent matching fails.

Note also that any capturing parentheses inside an alternative that's not matched produce `undefined` in the resulting array.

An alternative can be empty, in which case it matches the empty string (in other words, always matches).

Alternatives are always attempted left-to-right, regardless of the direction of matching (which is reversed in a [lookbehind](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)).

## Examples

### Matching file extensions

The following example matches file extensions, using the same code as the [input boundary assertion](Web-JavaScript-Reference-Regular_expressions-Input_boundary_asser--d3ca40ded2.md) article:

```js
function isImage(filename) {
  return /\.(?:png|jpe?g|webp|avif|gif)$/i.test(filename);
}

isImage("image.png"); // true
isImage("image.jpg"); // true
isImage("image.pdf"); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Disjunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Disjunction)

## See also

- [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Quantifier: `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}`](Web-JavaScript-Reference-Regular_expressions-Quantifier--9aef26c931.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
