---
title: MDN — X-Frame-Options header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a785c6c79e76051d88e375e25f3330cecd85e5ac74566ad62f8b4616a76279b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 409
---

# MDN — X-Frame-Options header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<object>` HTML external object element](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/x-frame-options/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/x-frame-options/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.X-Frame-Options`

## Reference text

> [!NOTE]
> For more comprehensive options than offered by this header, see the [frame-ancestors](Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md) directive in a [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) header.

The HTTP **`X-Frame-Options`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) can be used to indicate whether a browser should be allowed to render the document in a [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) or [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md). Sites can use this to avoid [clickjacking](../web-security/Web-Security-Attacks-Clickjacking--bee057a65d.md) attacks and some [cross-site leaks](../web-security/Web-Security-Attacks-XS-Leaks--a56566c2ba.md), by ensuring that their content is not embedded into other sites.

If this header is not sent, and the website has not implemented any other mechanisms to restrict embedding (such as the [frame-ancestors](Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md) CSP directive), then the browser will allow other sites to embed this document.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
X-Frame-Options: DENY
X-Frame-Options: SAMEORIGIN
```

### Directives

- `DENY`
  - : The document cannot be loaded in any frame, regardless of origin (both same- and cross-origin embedding is blocked).
- `SAMEORIGIN`
  - : The document can only be embedded if all ancestor frames have the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) as the page itself.
- `ALLOW-FROM origin` *[deprecated]*
  - : This is an obsolete directive. Modern browsers that encounter response headers with this directive will ignore the header completely. The [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) HTTP header has a [frame-ancestors](Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md) directive which you should use instead.

## Examples

> [!WARNING]
> Setting `X-Frame-Options` inside the [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element (e.g., `<meta http-equiv="X-Frame-Options" content="deny">`) has no effect. `X-Frame-Options` is only enforced via HTTP headers, as shown in the examples below.

### Configuring Apache

To configure Apache to send the `X-Frame-Options` header for all pages, add this to your site's configuration:

```apacheconf
Header always set X-Frame-Options "SAMEORIGIN"
```

To configure Apache to set `X-Frame-Options` to `DENY`, add this to your site's configuration:

```apacheconf
Header set X-Frame-Options "DENY"
```

### Configuring Nginx

To configure Nginx to send the `X-Frame-Options` header, add this either to your http, server or location configuration:

```nginx
add_header X-Frame-Options SAMEORIGIN always;
```

You can set the `X-Frame-Options` header to `DENY` using:

```nginx
add_header X-Frame-Options DENY always;
```

### Configuring IIS

To configure IIS to send the `X-Frame-Options` header, add this to your site's `Web.config` file:

```xml
<system.webServer>
  …
  <httpProtocol>
    <customHeaders>
      <add name="X-Frame-Options" value="SAMEORIGIN" />
    </customHeaders>
  </httpProtocol>
  …
</system.webServer>
```

For more information, see the [Microsoft support article on setting this configuration using the IIS Manager](https://support.microsoft.com/en-us/security/mitigating-framesniffing-with-the-x-frame-options-header) user interface.

### Configuring HAProxy

To configure HAProxy to send the `X-Frame-Options` header, add this to your front-end, listen, or backend configuration:

```plain
rspadd X-Frame-Options:\ SAMEORIGIN
```

Alternatively, in newer versions:

```plain
http-response set-header X-Frame-Options SAMEORIGIN
```

### Configuring Express

To set `X-Frame-Options` to `SAMEORIGIN` using [Helmet](https://helmet.js.org/) add the following to your server configuration:

```js
import helmet from "helmet";

const app = express();
app.use(
  helmet({
    xFrameOptions: { action: "sameorigin" },
  }),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Frame-Options)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) directive [frame-ancestors](Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md)
- [ClickJacking Defenses - IEBlog](https://learn.microsoft.com/en-us/archive/blogs/ie/ie8-security-part-vii-clickjacking-defenses)
- [Combating ClickJacking with X-Frame-Options - IEInternals](https://learn.microsoft.com/en-us/archive/blogs/ieinternals/combating-clickjacking-with-x-frame-options)
