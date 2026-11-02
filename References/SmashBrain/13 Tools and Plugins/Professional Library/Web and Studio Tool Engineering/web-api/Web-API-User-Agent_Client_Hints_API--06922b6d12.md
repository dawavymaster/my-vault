---
title: MDN — User-Agent Client Hints API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: abaebeb8c18cce5880f92fc8649a32106ab1c778f8847e60eca18f8c3a352f60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 609
upstream_status:
- experimental
---

# MDN — User-Agent Client Hints API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) · [NavigatorUAData: getHighEntropyValues() method](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [HTTP Client hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/user-agent_client_hints_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/user-agent_client_hints_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.NavigatorUAData', 'api.Navigator.userAgentData', 'api.WorkerNavigator.userAgentData']`
- spec-urls: `https://wicg.github.io/ua-client-hints/`

## Reference text

[MDN DefaultAPISidebar — User-Agent Client Hints API](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API)

The **User-Agent Client Hints API** extends [Client Hints](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) to provide a way of exposing browser and platform information via User-Agent response and request headers, and a JavaScript API.

## Concepts and Usage

Parsing the User-Agent string has historically been the way to get information about the user's browser or device. A typical user agent string looks like the following example, identifying Chrome 92 on Windows:

```plain
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36
```

User agent Client Hints aims to provide this information in a more privacy-preserving way by enforcing a model where the server requests a set of information. The browser decides what to return. This approach means that a user-agent could provide settings that allow a user to hide some of the information that could fingerprint them from such requests.

In order to decide what to return, the information accessed via this API is split into two groups—**low entropy** and **high entropy** hints. Low entropy hints are those that do not give away much information, the API makes these easily accessible with every request. High entropy hints have the potential to give away more information and therefore are gated in such a way that the browser can make a decision as to whether to provide them. This decision could potentially be based on user preferences, or behind a permission request.

### Use cases for User-Agent Client Hints

Potential use cases include:

- Providing custom-tailored polyfills to users on identifying that their browser lacked some web platform feature.
- Working around browser bugs.
- Recording browser analytics.
- Adapting content based on user-agent information.
  This includes serving different content to mobile devices, in particular devices identified as low-powered.
  It might also include adapting the design to tailor the interfaces to the user's OS, or providing links to OS-specific ones.
- Providing a notification when a user logs in from a different browser or device, as a security feature.
- Providing the correct binary executable, on a site offering a download.
- Collecting information about the browser and device to identify application errors.
- Blocking spammers, bots, and crawlers.

## Interfaces

- [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md)
  - : Provides properties and methods to access data about the user's browser and operating system.

### Extensions to other interfaces

- [Navigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgentData) *[read-only]*
  - : Returns a [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) object, which gives access to information about the browser and operating system of the user.
- [WorkerNavigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgentData) *[read-only]*
  - : Returns a [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) object, which gives access to information about the browser and operating system of the user.

## Examples

### Getting the brands

The following example prints the value of [NavigatorUAData.brands](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorUAData/brands) to the console.

```js
console.log(navigator.userAgentData.brands);
```

### Returning high entropy values

In the following example a number of hints are requested using the [NavigatorUAData.getHighEntropyValues()](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) method. When the promise resolves, this information is printed to the console.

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

## Security considerations

Websites that support setting a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) (via the HTTP [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header or the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute [`allow`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) can restrict the ability to use the User-Agent Client Hints API using the directive [ch-ua-high-entropy-values](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-ch-ua-high-entropy---970d08ec18.md).

Specifically, when the permission is not granted, the [NavigatorUAData.getHighEntropyValues()](Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) will only return low-entropy data such as `brands`, `mobile`, and `platform`.

For example, the following policy would only allow the current origin and two other specific origins to retrieve high-entropy data.

```http
Permissions-Policy: ch-ua-high-entropy-values=("self https://a.example.com" "https://b.example.com")
```

You could then embed one of the two other origins:

```html
<iframe src="https://a.example.com" allow="ch-ua-high-entropy-values"></iframe>
```

The default allowlist for `ch-ua-high-entropy-values` is `*`, which permits any content within the current document and all nested browsing contexts to use `getHighEntropyValues()`.

> [!NOTE]
> Access to individual high-entropy features can be controlled with their own [individual permissions policies](https://wicg.github.io/client-hints-infrastructure/#policy-controlled-features).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/User-Agent_Client_Hints_API)

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints)
- [Migrate to User-Agent Client Hints](https://web.dev/articles/migrate-to-ua-ch)
