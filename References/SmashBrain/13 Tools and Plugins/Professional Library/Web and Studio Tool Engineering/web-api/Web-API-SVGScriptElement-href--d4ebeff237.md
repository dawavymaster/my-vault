---
title: 'MDN — SVGScriptElement: href property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/href
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a9c94bb24a39bc95d8adda95aae26be26b9c02ed78c24f5c365a6d023c7a1b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 612
---

# MDN — SVGScriptElement: href property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAnimatedString: baseVal property](Web-API-SVGAnimatedString-baseVal--7d60577cb0.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy: default-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md) · [Content-Security-Policy: require-trusted-types-for directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/href) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgscriptelement/href/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgscriptelement/href/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGScriptElement.href`

## Reference text

> [!WARNING]
> The [`href.baseVal`](Web-API-SVGAnimatedString-baseVal--7d60577cb0.md) property represents the URL of an external script loaded into the SVG script element.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by having a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that restricts the locations from which scripts can be loaded, and by always assigning [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`href`** read-only property of the [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement) interface reflects the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]* attribute of the given [script](../web-svg/Web-SVG-Reference-Element-script--eeef1447ab.md) element.

## Value

An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) object.

## Description

The **`href`** property reflects the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]* attribute of the given [script](../web-svg/Web-SVG-Reference-Element-script--eeef1447ab.md) element.
The attribute can be changed by setting [`href.baseVal`](Web-API-SVGAnimatedString-baseVal--7d60577cb0.md) (`href.animVal` is read-only, and mirrors the value of `baseVal`).

### Security considerations

The `href.baseVal` property is used to load and run external scripts.
If the SVG is declared inline, the fetched script is run in the context of the current page, and can hence do anything that your own website code can do (even if the URL is not same-origin with your site).
If the input is provided by a user, this is a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.

It is extremely risky to accept and execute arbitrary URLs from untrusted origins.
A website should control what scripts that are allowed to run using a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) with the [`script-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) directive (or a fallback defined in [`default-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md)).
This can restrict scripts to those from the current origin, or a specific set of origins, or even particular files.

If you're using this property and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) (using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive), you will need to always assign [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings.
This ensures that the input is passed through a transformation function, which has the chance to reject or modify the URL before the resource is fetched.

## Examples

### Accessing the `href` property

```html
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">
  <script id="myScript" href="script.js"></script>
</svg>
```

```js
const scriptElement = document.getElementById("myScript");

// Access the href property
console.log(scriptElement.href.baseVal); // Output: "script.js"
```

### Setting the `href.baseVal` property

To mitigate the risk of XSS, we should always assign `TrustedScriptURL` instances to the `baseVal` property.
We also need to do this if we're enforcing trusted types for other reasons and we want to allow some script sources that have been permitted (by `CSP: script-src`).

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the trusted types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createScriptURL()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createScriptURL) method for transforming input strings into [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instances.

For the purpose of this example we'll assume that we want to allow a predefined set of URLs in the `scriptAllowList` array, and log any other scripts.

```js
const scriptAllowList = [
  // Some list of allowed URLs
];
const policy = trustedTypes.createPolicy("script-url-policy", {
  createScriptURL(input) {
    if (scriptAllowList.includes(input)) {
      return input; // allow the script
    }
    console.log(`Script not in scriptAllowList: ${input}`);
    return ""; // Block the script
  },
});
```

Next we define a similar SVG and script element, as in the previous example, and get the element we're going to inject the URL into.

```html
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200">
  <script id="aScriptElement" href="example.js"></script>
</svg>
```

```js
// Get the script element we're injecting the URL into
const scriptElement = document.getElementById("aScriptElement");
```

Then we use the `policy` object to create a `trustedScriptURL` object from the potentially unsafe input string, and assign the result to the element's `href.baseVal` property:

```js
// The potentially malicious string
// We won't be including untrustedScript in our scriptAllowList array
const untrustedScriptURL = "https://evil.example.com/naughty.js";

// Create a TrustedScriptURL instance using the policy
const trustedScriptURL = policy.createScriptURL(untrustedScriptURL);

// Inject the TrustedScriptURL (which contains a trusted URL)
scriptElement.href.baseVal = trustedScriptURL;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/href)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement/href)
