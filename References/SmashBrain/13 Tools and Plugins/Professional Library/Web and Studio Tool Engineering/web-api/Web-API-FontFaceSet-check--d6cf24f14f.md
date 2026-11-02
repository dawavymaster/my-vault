---
title: 'MDN — FontFaceSet: check() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/check
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a93d7a3865971ad5c0d06d4217a4f62264d664e266c336894789f8613e88d54
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 452
---

# MDN — FontFaceSet: check() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) · [`font-display` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) · [`font` CSS property](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/check) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontfaceset/check/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontfaceset/check/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FontFaceSet.check`

## Reference text

*[worker availability: see upstream page]*

The `check()` method of the [FontFaceSet](Web-API-FontFaceSet--82dc585964.md) returns `true` if you can render some text using the given font specification without attempting to use any fonts in this `FontFaceSet` that are not yet fully loaded. This means you can use the font specification without causing a [font swap](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md).

> [!NOTE]
> The `check()` method is not designed to verify whether a specific font style can be rendered or if a particular font is fully loaded. Instead, it returns `true` if the specified text can be rendered using the given font specification without causing a font swap. This means that even if the requested font isn't available or fully loaded, the method may still return `true`. This behavior helps avoid the visual issues associated with font swapping but may be counterintuitive if you're trying to confirm the availability of a specific font.

## Syntax

```js-nolint
check(font)
check(font, text)
```

### Parameters

- `font`
  - : A font specification using the syntax for the CSS [font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) property, for example `"italic bold 16px Roboto"`
- `text` *[optional]*
  - : Limit the font faces to those whose Unicode range contains at least one of the characters in text. This [does not check for individual glyph coverage](https://lists.w3.org/Archives/Public/www-style/2015Aug/0330.html). Defaults to a string containing a single space character (`" "`).

### Return value

A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) value that is `true` if rendering text with the given font specification will not attempt to use any fonts in this `FontFaceSet` that are not yet fully loaded.

This means that all fonts in this `FontFaceSet` that are matched by the given font specification have a [`status`](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/status) property set to `"loaded"`.

Otherwise, this function returns `false`.

## Examples

In the following example, we create a new `FontFace` and add it to the `FontFaceSet`:

```js
const font = new FontFace("molot", 'url("/shared-assets/fonts/molot.woff2")', {
  style: "normal",
  weight: "400",
  stretch: "condensed",
});

document.fonts.add(font);
```

### Unloaded fonts

The font is not yet loaded, so `check("12px molot")` returns `false`, indicating that if we try to use the given font specification, we will trigger a font load:

```js
console.log(document.fonts.check("12px molot"));
// false: the matching font is in the set, but is not yet loaded
```

### System fonts

If we specify only a system font in the argument to `check()`, it returns `true`, because we can use the system font without loading any fonts from the set:

```js
console.log(document.fonts.check("12px Courier"));
// true: the matching font is a system font
```

### Nonexistent fonts

If we specify a font that is not in the `FontFaceSet` and is not a system font, `check()` returns `true`, because in this situation we will not rely on any fonts from the set:

```js
console.log(document.fonts.check("12px i-dont-exist"));
// true: the matching font is a nonexistent font
```

### System and unloaded fonts

If we specify both a system font and a font in the set that is not yet loaded, then `check()` returns `false`:

```js
console.log(document.fonts.check("12px molot, Courier"));
// false: `molot` is in the set but not yet loaded
```

### Fonts that are loading

If we specify a font from the set that is still loading, `check()` returns `false`:

```js
function check() {
  font.load();
  console.log(document.fonts.check("12px molot"));
  // false: font is still loading
  console.log(font.status);
  // "loading"
}

check();
```

### Fonts that have loaded

If we specify a font from the set that has loaded, `check()` returns `true`:

```js
async function check() {
  await font.load();
  console.log(document.fonts.check("12px molot"));
  // true: font has finished loading
  console.log(font.status);
  // "loaded"
}

check();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/check)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/check)
