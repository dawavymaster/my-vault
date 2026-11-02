---
title: MDN — CSS nesting and specificity
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Nesting_and_specificity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2d49683dd1dad027c12f657a7239070d6e87c57f343885384c6b5d15ab6e759
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — CSS nesting and specificity

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) · [CSS nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md) · [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md) · [`:is()` CSS pseudo-class](Web-CSS-Reference-Selectors--is--4becd998bb.md) · [& nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Nesting_and_specificity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/nesting_and_specificity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/nesting_and_specificity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) of the `&` nesting selector is calculated using the largest specificity in the associated selector list. This is identical to how specificity is calculated when using the [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md) function.

```html
<b class="foo">
  <i>Blue text</i>
</b>
```

## `&` nesting syntax

```css-nolint
#a, b {
  & i {
    color: blue;
  }
}

.foo i {
  color: red;
}
```

## `:is()` syntax

```css
:is(#a, b) {
  & i {
    color: blue;
  }
}

.foo i {
  color: red;
}
```

In this example, the id selector (`#a`) has a specificity of [`1-0-0`](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md), while the type selector (`b`) has a specificity of `0-0-1`. The [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md) and `:is()` pseudo-class both take a specificity of `1-0-0`, even though the `#a` id selector is never used.

The `.foo` class selector has a specificity of `0-1-0`. This makes the total specificity `1-0-1` for `& i` and `0-1-1` for `.foo i`, meaning that `color: blue;` wins out.

## See also

- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
- [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)
- [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md)
- [Nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md)
