---
title: 'MDN — Navigator: unregisterProtocolHandler() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/unregisterProtocolHandler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95a0af10691a1596ce3817f7241e5670ba9693cc71026021174965cfce1507bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 312
---

# MDN — Navigator: unregisterProtocolHandler() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/unregisterProtocolHandler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/unregisterprotocolhandler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/unregisterprotocolhandler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.unregisterProtocolHandler`

## Reference text

*[secure context required]*

The **[Navigator](Web-API-Navigator--b2cd0cceb8.md)** method **`unregisterProtocolHandler()`** removes a protocol handler for a given URL [scheme](#permitted_schemes).

This method is the inverse of **`registerProtocolHandler()`**.

## Syntax

```js-nolint
unregisterProtocolHandler(scheme, url)
```

### Parameters

- `scheme`
  - : A string containing the [permitted scheme](#permitted_schemes) in the protocol handler that will be unregistered.
    For example, you can unregister the handler for SMS text message links by passing the `"sms"` scheme.
- `url`
  - : A string containing the URL of the handler.
    **This URL should match the one that was used to register the handler (e.g., it must include `%s`)**.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The user agent blocked unregistration.
    This might happen if:
    - The scheme (protocol) is invalid, such as a scheme the browser handles itself (`https:`, `about:`, etc.)
    - The handler URL's [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) does not match the origin of the page calling this API.
    - The browser requires that this function is called from a secure context.
    - The browser requires that the handler's URL be over HTTPS.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `%s` placeholder is missing from the handler URL.

## Permitted schemes

For security reasons, `unregisterProtocolHandler()` restricts which schemes can be unregistered.

A **custom scheme** may be unregistered as long as:

- The custom scheme's name begins with `web+`
- The custom scheme's name includes at least 1 letter after the `web+` prefix
- The custom scheme has only lowercase ASCII letters in its name.

For example, `web+burger`, as shown in the [Example](#examples) below.

Otherwise, the scheme must be one of the following:

- `bitcoin`
- `ftp`
- `ftps`
- `geo`
- `im`
- `irc`
- `ircs`
- `magnet`
- `mailto`
- `matrix`
- `mms`
- `news`
- `nntp`
- `openpgp4fpr`
- `sftp`
- `sip`
- `sms`
- `smsto`
- `ssh`
- `tel`
- `urn`
- `webcal`
- `wtai`
- `xmpp`

## Examples

If your site is `burgers.example.com`, and you have a `web+burger:` scheme, you can unregister the handler for it like so:

```js
navigator.unregisterProtocolHandler(
  "web+burger",
  "https://burgers.example.com/?burger=%s",
);
```

This script must be run from the same origin as the handler URL (so any page at `https://burgers.example.com`), and the handler URL must be `http` or `https`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/unregisterProtocolHandler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/unregisterProtocolHandler)
