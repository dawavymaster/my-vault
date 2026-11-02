---
title: MDN — NavigatorUAData
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9a953c8eec5a96aebbbd51b1abb70d11300bd0e92225bf657cfb127c638113e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
upstream_status:
- experimental
---

# MDN — NavigatorUAData

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigatorUAData: getHighEntropyValues() method](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) · [HTTP Client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatoruadata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatoruadata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigatorUAData`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData)*[worker availability: see upstream page]*

The **`NavigatorUAData`** interface of the [User-Agent Client Hints API](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent%20Client%20Hints%20API) returns information about the browser and operating system of a user.

An instance of this object is returned by calling [Navigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgentData) or [WorkerNavigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgentData). Therefore, this interface has no constructor.

> [!NOTE]
> The terms _high entropy_ and _low entropy_ refer to the amount of information these values reveal about the browser. The values returned as properties are deemed [low entropy](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md), which are unlikely to identify a user. The [NavigatorUAData.getHighEntropyValues()](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) can be used to request additional [high entropy](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) values, which could potentially reveal more identifying information. These values are therefore retrieved via a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), allowing time for the browser to request user permission, or make other checks.

## Instance properties

- [NavigatorUAData.brands](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/brands) *[read-only]* *[experimental]*
  - : Returns an array of brand information containing the browser name and version.
- [NavigatorUAData.mobile](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/mobile) *[read-only]* *[experimental]*
  - : Returns `true` if the user-agent is running on a mobile device.
- [NavigatorUAData.platform](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/platform) *[read-only]* *[experimental]*
  - : Returns the platform brand the user-agent is running on.

## Instance methods

- [NavigatorUAData.getHighEntropyValues()](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a dictionary object containing low entropy information and requested high entropy information about the browser.
- [NavigatorUAData.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `NavigatorUAData` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

### Getting the brands

The following example prints the value of [NavigatorUAData.brands](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/brands) to the console.

```js
console.log(navigator.userAgentData.brands);
```

### Returning high entropy values

In the following value a number of hints are requested using the [NavigatorUAData.getHighEntropyValues()](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) method. When the promise resolves, this information is printed to the console.

```js
navigator.userAgentData
  .getHighEntropyValues([
    "architecture",
    "model",
    "platform",
    "platformVersion",
    "fullVersionList",
  ])
  .then((ua) => {
    console.log(ua);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData)

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints)
