---
title: 'MDN — NavigatorLogin: setStatus() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin/setStatus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a307fee0346dc8388c4765f788b746d2f32c227df8e2c0cd6551d07cfb428b56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
---

# MDN — NavigatorLogin: setStatus() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) · [Identity provider integration with FedCM](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin/setStatus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatorlogin/setstatus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigatorlogin/setstatus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NavigatorLogin.setStatus`

## Reference text

*[secure context required]*

The **`setStatus()`** method of the [NavigatorLogin](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin) interface sets the login status of a federated identity provider (IdP), when called from the IdP's origin. By this, we mean "whether any users are logged into the IdP on the current browser or not". This should be called by the IdP site following a user login or logout.

The browser stores this state for each IdP; the [FedCM API](Web-API-FedCM_API--a6e99dbfcf.md) then uses it to reduce the number of requests it makes to the IdP (because it does not need to waste time requesting accounts when there are no users logged in to the IdP). It also mitigates [potential timing attacks](https://github.com/w3c-fedid/FedCM/issues/447).

See [Update login status using the Login Status API](Web-API-FedCM_API-IDP_integration--8aa98439fe.md) for more information about FedCM login status.

## Syntax

```js-nolint
setStatus(status)
```

### Parameters

- `status`
  - : A string representing the login status to set for the IdP. Possible values are:
    - `"logged-in"`: The IdP has at least one user account signed in.
    - `"logged-out"`: All IdP user accounts are currently signed out.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with `undefined`.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the calling domain is not in a frame where all of the nesting hierarchy is same-origin. Whether called from the main frame, an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) nested inside the main frame, or another `<iframe>` nested one or more levels deep inside the first `<iframe>`, _all_ levels of the nesting hierarchy must be same-origin for the call to be successful.

## Examples

```js
/* Set logged-in status */
navigator.login.setStatus("logged-in");

/* Set logged-out status */
navigator.login.setStatus("logged-out");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin/setStatus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin/setStatus)

## See also

- [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md)
