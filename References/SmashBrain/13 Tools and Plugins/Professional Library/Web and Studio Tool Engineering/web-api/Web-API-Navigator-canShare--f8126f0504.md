---
title: 'MDN — Navigator: canShare() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/canShare
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 283639984b7b8c9e9f02dba27aaada6a90848dace68fd2a28306f44947f79858
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — Navigator: canShare() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [File](Web-API-File--8e419181af.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [Navigator: share() method](Web-API-Navigator-share--613cd9b4ac.md) · [Web Share API](Web-API-Web_Share_API--45f4188d0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/canShare) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/canshare/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/canshare/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.canShare`

## Reference text

*[secure context required]*

The **`canShare()`** method of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns `true` if the equivalent call to [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md) would succeed.

The method returns `false` if the data cannot be _validated_. Reasons the data might be invalid include:

- The `data` parameter has been omitted or only contains properties with unknown values. Note that any properties that are not recognized by the user agent are ignored.
- A URL is badly formatted.
- Files are specified but the implementation does not support file sharing.
- Sharing the specified data would be considered a "hostile share" by the user-agent.

The [Web Share API](Web-API-Web_Share_API--45f4188d0d.md) is gated by the [web-share](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/web-share) permission policy.
The `canShare()` method will return `false` if the permission is supported but has not been granted.

## Syntax

```js-nolint
canShare()
canShare(data)
```

### Parameters

- `data` *[optional]*
  - : An object defining the share data to test.
    Typically, an object with the same properties is passed to [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md) if this call returns `true`.

    Properties that are unknown to the user agent are ignored; share data is only assessed on properties understood by the user agent.
    All properties are optional but at least one known data property must be specified or the method will return `false`.

    Possible values are:
    - `url` *[optional]*
      - : A string representing a URL to be shared.
    - `text` *[optional]*
      - : A string representing text to be shared.
    - `title` *[optional]*
      - : A string representing the title to be shared.
    - `files` *[optional]*
      - : An array of [File](Web-API-File--8e419181af.md) objects representing files to be shared.

### Return value

Returns `true` if the specified `data` can be shared with [Navigator.share()](Web-API-Navigator-share--613cd9b4ac.md), otherwise `false`.

## Examples

### Sending the MDN URL

The example uses `navigator.canShare()` to check whether `navigator.share()` can share the specified data.

#### HTML

The HTML just creates a paragraph in which to display the result of the test.

```html
<p class="result"></p>
```

#### JavaScript

```js
let shareData = {
  title: "MDN",
  text: "Learn web development on MDN!",
  url: "https://developer.mozilla.org",
};

const resultPara = document.querySelector(".result");

if (!navigator.canShare) {
  resultPara.textContent = "navigator.canShare() not supported.";
} else if (navigator.canShare(shareData)) {
  resultPara.textContent =
    "navigator.canShare() supported. We can use navigator.share() to send the data.";
} else {
  resultPara.textContent = "Specified data cannot be shared.";
}
```

#### Result

The box below should state whether `navigator.canShare()` is supported on this browser, and if so, whether or not we can use `navigator.share()` to share the specified data:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/canShare)

### Feature checking example

This method feature tests whether a particular data property is valid and shareable.
If used with a single `data` property it will return `true` only if that property is valid and can be shared on the platform.

The code below demonstrates verifying that a data property is supported.

```js
// Feature that may not be supported
let testShare = { someNewProperty: "Data to share" };

// Complex data that uses new key
const shareData = {
  title: "MDN",
  text: "Learn web development on MDN!",
  url: "https://developer.mozilla.org",
  someNewProperty: "Data to share",
};

// Test that the key is valid and supported before sharing
if (navigator.canShare(testShare)) {
  // Use navigator.share() to share 'shareData'
} else {
  // Handle case that new data property can't be shared.
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/canShare)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/canShare)

## See also

- [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md)
