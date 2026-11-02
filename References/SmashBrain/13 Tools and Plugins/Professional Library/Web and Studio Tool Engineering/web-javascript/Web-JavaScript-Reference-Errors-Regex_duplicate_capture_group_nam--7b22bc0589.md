---
title: 'MDN — SyntaxError: duplicate capture group name in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_duplicate_capture_group_name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04d5e98765ded52b0acd008fc725c3a0d503b5d045e5e1d879baafad7d5e858e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — SyntaxError: duplicate capture group name in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Disjunction: |](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) · [Named backreference: \k<name>](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md) · [Named capturing group: (?<name>...)](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_duplicate_capture_group_name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_duplicate_capture_group_name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_duplicate_capture_group_name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "duplicate capture group name in regular expression" occurs when a regular expression pattern contains two or more [named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) with the same name, and these capture groups could be matched at the same time.

## Message

```plain
SyntaxError: Invalid regular expression: /(?<a>)(?<a>)/: Duplicate capture group name (V8-based)
SyntaxError: duplicate capture group name in regular expression (Firefox)
SyntaxError: Invalid regular expression: duplicate group specifier name (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

All [named capturing groups](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) in a regular expression pattern must have unique names. A more recent feature allows named capturing groups to share names, as long as they belong to different [disjunction alternatives](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md) and cannot be matched at the same time (see [browser compatibility](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) for this). However, it is still an error if the named capturing groups with the same name could be matched at the same time, as that would make other features, such as [named backreferences](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md), ambiguous.

## Examples

### Invalid cases

```js example-bad
/(?<name>\w+) (?<name>\w+)/;
```

### Valid cases

```js example-good
/(?<firstName>\w+) (?<lastName>\w+)/;
/(?<year>\d{4})-\d{2}|\d{2}-(?<year>\d{4})/;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
