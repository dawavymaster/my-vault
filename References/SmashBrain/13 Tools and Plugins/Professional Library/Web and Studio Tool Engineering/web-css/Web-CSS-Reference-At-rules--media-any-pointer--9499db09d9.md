---
title: MDN — `any-pointer` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/any-pointer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33eecd82cf9ace5036eeaeff9ed42cb0aebadf6d2d28da9f5675374f087de897
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — `any-pointer` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`pointer` CSS media feature](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/any-pointer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/any-pointer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/any-pointer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.any-pointer`

## Reference text

The **`any-pointer`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) tests whether the user has _any_ pointing device (such as a mouse), and if so, how accurate it is.

> [!NOTE]
> If you want to test the accuracy of the _primary_ pointing device, use [`pointer`](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md) instead.

## Syntax

The `any-pointer` feature is specified as a keyword value chosen from the list below.

- `none`
  - : No pointing device is available.
- `coarse`
  - : At least one input mechanism includes a pointing device of limited accuracy.
- `fine`
  - : At least one input mechanism includes an accurate pointing device.

> [!NOTE]
> More than one value can match if the available devices have different characteristics, although `none` only matches when none of them are pointing devices.

## Examples

This example creates a small checkbox for users with at least one fine pointer and a large checkbox for users with at least one coarse pointer. The big checkbox takes precedence because it is declared after the small one.

### HTML

```html
<input id="test" type="checkbox" /> <label for="test">Look at me!</label>
```

### CSS

```css
input[type="checkbox"]:checked {
  background: gray;
}

@media (any-pointer: fine) {
  input[type="checkbox"] {
    appearance: none;
    width: 15px;
    height: 15px;
    border: 1px solid blue;
  }
}

@media (any-pointer: coarse) {
  input[type="checkbox"] {
    appearance: none;
    width: 30px;
    height: 30px;
    border: 2px solid red;
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/any-pointer)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/any-pointer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/any-pointer)

## See also

- [The `pointer` media feature](Web-CSS-Reference-At-rules--media-pointer--99f0be2da5.md)
