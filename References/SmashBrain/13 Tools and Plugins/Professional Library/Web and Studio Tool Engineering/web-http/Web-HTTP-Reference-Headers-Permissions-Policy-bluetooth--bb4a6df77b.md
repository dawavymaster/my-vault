---
title: 'MDN — Permissions-Policy: bluetooth directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/bluetooth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75758633bfe93a892fbc58366df10c19b7f2ff1aceac1a516be147e0f41e0880
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
upstream_status:
- experimental
---

# MDN — Permissions-Policy: bluetooth directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Bluetooth: getAvailability() method](../web-api/Web-API-Bluetooth-getAvailability--a6fe062505.md) · [Bluetooth: requestDevice() method](../web-api/Web-API-Bluetooth-requestDevice--349315cb0e.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [Web Bluetooth API](../web-api/Web-API-Web_Bluetooth_API--c3f3d69690.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/bluetooth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/bluetooth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/bluetooth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-permissions-policy-directive`
- browser-compat: `http.headers.Permissions-Policy.bluetooth`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/bluetooth)

The HTTP [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header `bluetooth` directive controls whether the current document is allowed to use the [Web Bluetooth API](../web-api/Web-API-Web_Bluetooth_API--c3f3d69690.md).

Specifically, where a defined policy disallows use of this feature, the methods of the [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) object returned by [Navigator.bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/bluetooth), will block access:

- [Bluetooth.getAvailability()](../web-api/Web-API-Bluetooth-getAvailability--a6fe062505.md) will always fulfill its returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) with a value of `false`.
- [Bluetooth.getDevices()](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getDevices) will reject its returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) with a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).
- [Bluetooth.requestDevice()](../web-api/Web-API-Bluetooth-requestDevice--349315cb0e.md) will reject its returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) with a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

## Syntax

```http
Permissions-Policy: bluetooth=<allowlist>;
```

- `<allowlist>`
  - : A list of origins for which permission is granted to use the feature. See [`Permissions-Policy` > Syntax](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

## Default policy

The default allowlist for `bluetooth` is `self`. The top-level browsing context and same-origin iframes are allowed access to the `bluetooth` feature by default.

## Examples

### Basic usage

SecureCorp Inc. wants to disallow `bluetooth` within all cross-origin iframes except those whose origin is `https://example.com`. It can do so by delivering the following HTTP response header to define a Permissions Policy:

```http
Permissions-Policy: bluetooth=(self "https://example.com")
```

SecureCorp Inc. must also include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on each `<iframe>` element where `bluetooth` is to be allowed:

```html
<iframe src="https://example.com/blue" allow="bluetooth"></iframe>
```

> [!NOTE]
> Specifying the `Permissions-Policy` header in this manner disallows `bluetooth` for other origins, even if they are allowed by the `<iframe>` `allow` attribute.

### Using the default policy

If an allowlist for `bluetooth` is not defined by a `Permissions-Policy` response header, user agents will apply the default allowlist `self`. In this mode, `bluetooth` is automatically allowed in the top-level browsing context and same-origin iframes, but not in cross-origin iframes.

To allow `bluetooth` in a cross-origin iframe, include an [allow](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute on the `<iframe>` element:

```html
<iframe src="https://other.com/blue" allow="bluetooth"></iframe>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/bluetooth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/bluetooth)

## See also

- [Permissions-Policy](Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header
- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
