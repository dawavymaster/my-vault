---
title: 'MDN — Navigator: deprecatedReplaceInURN() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deprecatedReplaceInURN
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe28ec9a8ae83609b2bacb6b3dc5302720e92c6e76fb0b8a8db67dead5e05419
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
upstream_status:
- experimental
---

# MDN — Navigator: deprecatedReplaceInURN() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deprecatedReplaceInURN) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/deprecatedreplaceinurn/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/deprecatedreplaceinurn/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.deprecatedReplaceInURN`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deprecatedReplaceInURN)

The **`deprecatedReplaceInURN()`** method of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface substitutes specified strings inside the mapped URL corresponding to a given opaque URN or `FencedFrameConfig`'s internal `url` property.

A `FencedFrameConfig` or opaque URN is returned from a source such as the [Protected Audience API](https://privacysandbox.google.com/private-advertising/protected-audience) `runAdAuction()` method, and then set as the value of [HTMLFencedFrameElement.config](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFencedFrameElement/config). The content URL associated with the `FencedFrameConfig` or opaque URN is mapped to it internally by the browser, and can't be accessed via JavaScript.

However, you may wish to substitute parts of that internal URL. This is a common approach for passing runtime data into ad creatives to use in rendering. `deprecatedReplaceInURN()` has been made available as a temporary measure to enable that substitution for fenced frame URLs, helping ad tech providers to migrate existing implementations across to [privacy sandbox](https://privacysandbox.google.com/) APIs.

## Syntax

```js-nolint
deprecatedReplaceInURN(UrnOrConfig, replacements)
```

### Parameters

- `UrnOrConfig`
  - : A `FencedFrameConfig` object or an opaque URN for which you want to substitute parts of the corresponding internal URL.
- `replacements`
  - : An object containing one or more properties representing the substitutions you wish to make in the internal URL. Each property key is a URL subsection you wish to replace, and each property value is the string to replace it with. Note that:
    - The URL subsections to replace must be in one of the following formats:
      - `${string}`
      - `%%string%%`
    - If a URL subsection is in a correct format, but the subsection is not found in the URL, the returned promise still fulfills but no substitution is made.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - `UrnOrConfig` is not a valid `FencedFrameConfig` object or opaque URN.
    - Any of the specified replacement keys do not match the allowed formats.

## Examples

The following call could be used to return an opaque URN:

```js
const exampleURN = await navigator.runAdAuction({
  ...auctionConfig,
  resolveToConfig: false,
});
```

You can then substitute URL subsections using a `deprecatedReplaceInURN()` call like the following:

```js
await navigator.deprecatedReplaceInURN(exampleURN, {
  "${foo}": "1",
  "${bar}": "2",
  "%%baz%%": "3",
});
```

If the internal URL associated with the URN is initially:

```http
https://example.com/a=${foo}&b=${bar}&c=%%baz%%
```

After the substitution it will become:

```http
https://example.com/a=1&b=2&c=3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deprecatedReplaceInURN)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deprecatedReplaceInURN)

## See also

- [Fenced Frame API](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API)
