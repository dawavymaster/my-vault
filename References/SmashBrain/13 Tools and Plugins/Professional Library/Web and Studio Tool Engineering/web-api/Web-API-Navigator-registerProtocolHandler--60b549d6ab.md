---
title: 'MDN — Navigator: registerProtocolHandler() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/registerProtocolHandler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d23cc55d122e523ae68aab3e71e314d0301f8edf4a06afd3fe7a964226c566af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 555
---

# MDN — Navigator: registerProtocolHandler() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [encodeURIComponent()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/registerProtocolHandler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/registerprotocolhandler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/registerprotocolhandler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.registerProtocolHandler`

## Reference text

*[secure context required]*

The **[Navigator](Web-API-Navigator--b2cd0cceb8.md)** method **`registerProtocolHandler()`** lets websites register their ability to open or handle particular URL schemes (also known as protocols).

For example, this API lets webmail sites open `mailto:` URLs, or VoIP sites open `tel:` URLs.

To register a protocol handler, a website calls `registerProtocolHandler()`, passing in the protocol to register and a template URL.

When the user activates a link that uses the registered protocol, the browser will insert the [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) from the activated link into the URL template supplied during handler registration, and navigate the current page to the resulting URL.

The browser may ask the user to confirm that they want the page to be allowed to handle the protocol, either when the protocol is registered or when the user activates the link.

## Syntax

```js-nolint
registerProtocolHandler(scheme, url)
```

### Parameters

- `scheme`
  - : A string containing the scheme for the protocol that the site wishes to handle.

    This may be a custom scheme, in which case the scheme's name:
    - Begins with `web+`
    - Contains at least one letter after the `web+` prefix
    - Contains only lowercase [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) letters.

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

    <!-- This must match: https://html.spec.whatwg.org/multipage/system-state.html#safelisted-scheme -->

- `url`
  - : A string containing the URL of the handler.
    This URL must include `%s`, as a placeholder that will be replaced with the [escaped](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md) URL to be handled.

    The handler URL must use the `https` scheme, and must be of the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) as the webpage that is attempting to register the handler.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The user agent blocked the registration.
    This might happen if:
    - The registered scheme (protocol) is invalid, such as a scheme the browser handles itself (`https:`, `about:`, etc.)
    - The handler URL's [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) does not match the origin of the page calling this API.
    - The handler's URL's scheme is not `https`.

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `%s` placeholder is missing from the handler URL.

## Examples

### Registering a handler for the mailto protocol

It's fairly common for web pages to link to resources using non-`https` protocols. An example is the `mailto:` protocol. Web authors can use a `mailto` link when they want to provide a convenient way for users to send an email directly from the webpage:

```html
<a href="mailto:webmaster@example.com">Web Master</a>
```

When the link is activated, the browser should launch the default desktop application for handling email. You can think of this as a _desktop-based_ protocol handler.

Web-based protocol handlers allow web-based applications to participate in the process too. An email web app at `mail.example.org` can register to handle `mailto` links with code like this:

```js
navigator.registerProtocolHandler("mailto", "https://mail.example.org/?to=%s");
```

After this, when the user clicks a `mailto` link on any website, the browser will (after possibly asking the browser for confirmation) navigate to `https://mail.example.org/?to=mailto:webmaster@example.com`. This page could parse the URL parameter to extract the address, and use this to initialize an email.

### Registering a handler for a custom protocol

In this example, a page registers a handler for the `web+burger` protocol with code like this:

```js
navigator.registerProtocolHandler(
  "web+burger",
  "https://burgers.example.org/?burger=%s",
);
```

Subsequently, the user visit a page containing a link like this:

```html
<a href="web+burger:cheeseburger">cheeseburger</a>
```

If the user activates the `web+burger` link, the browser will (after possibly asking the user for confirmation) navigate to `https://burgers.example.org/?burger=web+burger:cheeseburger`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/registerProtocolHandler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/registerProtocolHandler)
