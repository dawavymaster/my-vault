---
title: 'MDN — NavigatorUAData: getHighEntropyValues() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/getHighEntropyValues
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86127db6db5bb849ea9232cb709a93e2d63c193c77a9cf4dc7d081d6b19d59de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 822
upstream_status:
- experimental
---

# MDN — NavigatorUAData: getHighEntropyValues() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) · [HTTP Client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Permissions-Policy: ch-ua-high-entropy-values directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-ch-ua-high-entropy---970d08ec18.md) · [Sec-CH-UA header](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/getHighEntropyValues) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatoruadata/gethighentropyvalues/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatoruadata/gethighentropyvalues/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NavigatorUAData.getHighEntropyValues`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/getHighEntropyValues)*[worker availability: see upstream page]*

The **`getHighEntropyValues()`** method of the [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a dictionary object containing low entropy information and requested high entropy information about the browser.

The resolved object has the ["low entropy" properties](Web-API-NavigatorUAData--38e4a775f9.md) available on the `NavigatorUAData` object included by default — these are the values that are unlikely to enable fingerprinting of the user.
It also contains the subset of "high entropy" values requested in the parameter object, and for which permission has been granted.
These are the values that are more likely to enable fingerprinting.
Note that meaning of the terms [low entropy](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) and [high entropy](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) is the same as defined in the HTTP [User Agent Client Hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) mechanism.

> [!NOTE]
> Usage of the `getHighEntropyValues()` method to retrieve high-entropy user-agent data can be controlled via the [ch-ua-high-entropy-values](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-ch-ua-high-entropy---970d08ec18.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
> If the permission is not allowed, the method will only return the `brands`, `mobile`, and `platform` low-entropy data.

## Syntax

```js-nolint
getHighEntropyValues(hints)
```

### Parameters

- `hints`
  - : An array containing the high-entropy hints to be returned.
    This may include one or more of:
    - `"architecture"`
    - `"bitness"`
    - `"formFactors"`
    - `"fullVersionList"`
    - `"model"`
    - `"platformVersion"`
    - `"uaFullVersion"` *[deprecated]*
    - `"wow64"`

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object containing some or all of the following values (based on the hints requested and granted):

- `brands`
  - : Returns an array of objects containing `brand` and `version` specifying the browser brand and its version (the same information as provided by [NavigatorUAData.brands](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/brands)).
    Note that this information can be sent to a server in the [Sec-CH-UA](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md) header (a [low-entropy client hint](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)).
- `mobile`
  - : Returns `true` if the user agent is running on a mobile device (the same information as provided by [NavigatorUAData.mobile](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/mobile)).
    Note that this information can be sent to a server in the [Sec-CH-UA-Mobile](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md) header (a [low-entropy client hint](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)).
- `platform`
  - : Returns a string describing the platform the user agent is running on, like `"Windows"` (the same information as provided by [NavigatorUAData.platform](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/platform)).
    Note that this information can be sent to a server in the [Sec-CH-UA-Platform](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Platform--81788002b4.md) header (a [low-entropy client hint](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md)).
- `architecture`
  - : A string containing the platform architecture. For example, `"x86"`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Arch](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Arch--7b70d6ffda.md) header after the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `bitness`
  - : A string containing the architecture bitness. For example, `"32"` or `"64"`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Bitness](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Bitness--00e1417fe4.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `formFactors`
  - : An array of strings containing the form-factors of a device. For example, `["Tablet", "XR"]`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Form-Factors](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Form-Factors--a08b6f7d8f.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `fullVersionList`
  - : An array of objects with properties `"brand"` and `"version"` representing the browser name and full version respectively.
    For example, `{"brand": "Google Chrome", "version": "103.0.5060.134"}, {"brand": "Chromium", "version": "103.0.5060.134"}`.
    Please note that one object may intentionally contain invalid information to prevent sites from relying on a fixed list of browsers.
    Note that this information can be sent to a server in the [Sec-CH-UA-Full-Version-List](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Full-Version-List--59a454b53e.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `model`
  - : A string containing the model of mobile device. For example, `"Pixel 2XL"`. If device is not a mobile device or if device model is not known, `model` will be `""`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Model](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Model--656b967ad6.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `platformVersion`
  - : A string containing the platform version. Platform name itself is always available as low-entropy hint `platform`. For example, `"10.0"`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Platform-Version](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Platform-Version--3caec1f88e.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `uaFullVersion` *[deprecated]*
  - : A string containing the full browser version. For example, `"103.0.5060.134"`. Deprecated in favor of `fullVersionList`.
    Note that this information can be sent to a server in the [Sec-CH-UA-Full-Version](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Full-Version) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.
- `wow64`
  - : A boolean indicating if the user agent's binary is running in 32-bit mode on 64-bit Windows.
    Note that this information can be sent to a server in the [Sec-CH-UA-WoW64](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-WoW64--f3c81ba1fb.md) header if the server explicitly requests it in the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user-agent decides that one or more of the `hints` requested should not be returned.

## Examples

In the following example a number of hints are requested using the `getHighEntropyValues()` method.
When the promise resolves, this information is printed to the console.

```js
navigator.userAgentData
  .getHighEntropyValues([
    "architecture",
    "model",
    "platformVersion",
    "fullVersionList",
  ])
  .then((values) => console.log(values));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/getHighEntropyValues)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/getHighEntropyValues)

## See also

- These values are also available as via HTTP request headers:
  - [Low-entropy client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) are sent automatically:
    - [Sec-CH-UA](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA--324e53bde5.md)
    - [Sec-CH-UA-Mobile](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Mobile--860036d200.md)
    - [Sec-CH-UA-Platform](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Platform--81788002b4.md)
  - Servers can request to receive high-entropy client hints on subsequent requests, using the [Accept-CH](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH) header:
    - [Sec-CH-UA-Arch](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Arch--7b70d6ffda.md)
    - [Sec-CH-UA-Bitness](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Bitness--00e1417fe4.md)
    - [Sec-CH-UA-Full-Version](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-UA-Full-Version)
    - [Sec-CH-UA-Model](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Model--656b967ad6.md)
    - [Sec-CH-UA-Platform-Version](../web-http/Web-HTTP-Reference-Headers-Sec-CH-UA-Platform-Version--3caec1f88e.md)
