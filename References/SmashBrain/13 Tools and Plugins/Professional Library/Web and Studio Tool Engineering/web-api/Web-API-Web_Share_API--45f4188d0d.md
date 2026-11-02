---
title: MDN — Web Share API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d58e35bfa28e5742e3888f81fe5c4b65dafb801f5c8612a47d39887c0ad654d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — Web Share API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator: canShare() method](Web-API-Navigator-canShare--f8126f0504.md) · [Navigator: share() method](Web-API-Navigator-share--613cd9b4ac.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [share_target](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-share_target--26d2648ad1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_share_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_share_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Navigator.share', 'api.Navigator.canShare']`
- spec-urls: `https://w3c.github.io/web-share/`

## Reference text

[MDN DefaultAPISidebar — Web Share API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API)*[secure context required]*

The **Web Share API** provides a mechanism for sharing text, links, files, and other content to an arbitrary _share target_ selected by the user.

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

> [!NOTE]
> This API should not be confused with the [Web Share Target API](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-share_target--26d2648ad1.md), which allows a website to specify itself as a share target.

## Concepts and usage

The **Web Share API** allows a site to share text, links, files, and other content to user-selected share targets, utilizing the sharing mechanisms of the underlying operating system.
These share targets typically include the system clipboard, email, contacts or messaging applications, and Bluetooth or Wi-Fi channels.

The API has just two methods.
The [navigator.canShare()](Web-API-Navigator-canShare--f8126f0504.md) method may be used to first validate whether some data is "shareable", prior to passing it to [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md) for sending.

The [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md) method invokes the native sharing mechanism of the underlying operating system and passes the specified data.
It requires [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation), and hence must be triggered off a UI event like a button click.
Further, the method must specify valid data that is supported for sharing by the native implementation.

The Web Share API is gated by the [web-share](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/web-share) Permissions Policy.
If the policy is supported but has not been granted, both methods will indicate that the data is not shareable.

## Interfaces

### Extensions to other interfaces

- [navigator.canShare()](Web-API-Navigator-canShare--f8126f0504.md)
  - : Returns a boolean indicating whether the specified data is shareable.
- [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves if the passed data was successfully sent to a share target.
    This method must be called on a button click or other user activation (requires [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation)).

## Example

The code below shows how you can share a link using [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md), triggered off a button click.

```js
const shareData = {
  title: "MDN",
  text: "Learn web development on MDN!",
  url: "https://developer.mozilla.org",
};

const btn = document.querySelector("button");
const resultPara = document.querySelector(".result");

// Share must be triggered by "user activation"
btn.addEventListener("click", async () => {
  try {
    await navigator.share(shareData);
    resultPara.textContent = "MDN shared successfully";
  } catch (err) {
    resultPara.textContent = `Error: ${err}`;
  }
});
```

The above example is taken from our [Web share test](https://mdn.github.io/dom-examples/web-share/) ([see the source code](https://github.com/mdn/dom-examples/blob/main/web-share/index.html)). You can also see this as a live example in [navigator.share()](Web-API-Navigator-share--613cd9b4ac.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API)

## See also

- [Web Share Target API](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest-Reference-share_target--26d2648ad1.md)
