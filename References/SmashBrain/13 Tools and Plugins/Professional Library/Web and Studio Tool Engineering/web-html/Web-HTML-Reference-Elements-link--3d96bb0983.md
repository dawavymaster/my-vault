---
title: MDN — `<link>` HTML external resource link element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 10e1883848847f6cc1c71b0df513cdf8a284e2d8eb5922bd1a033a0a163ff757
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3322
---

# MDN — `<link>` HTML external resource link element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [AudioWorklet](../web-api/Web-API-AudioWorklet--a1806abce5.md) · [HTMLLinkElement](../web-api/Web-API-HTMLLinkElement--1bb580b98a.md) · [PaintWorkletGlobalScope](../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/link/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/link/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.link`

## Reference text

The **`<link>`** [HTML](Web-HTML--861c0fcac6.md) element specifies relationships between the current document and an external resource.
This element is most commonly used to link to [stylesheets](../glossary/Glossary-CSS--1deefa136a.md), but is also used to establish site icons (both "favicon" style icons and icons for the home screen and apps on mobile devices) among other things.

[MDN InteractiveExample — HTML Demo: &lt;link&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link)

```html interactive-example
<link href="/shared-assets/misc/link-element-example.css" rel="stylesheet" />

<p>This text will be red as defined in the external stylesheet.</p>
<p style="color: blue">
  The <code>style</code> attribute can override it, though.
</p>
```

To link an external stylesheet, you'd include a `<link>` element inside your [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) like this:

```html
<link href="main.css" rel="stylesheet" />
```

This example provides the path to the stylesheet inside an `href` attribute and a [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute with a value of `stylesheet`. The `rel` stands for "relationship", and is one of the key features of the `<link>` element — the value denotes how the item being linked to is related to the containing document.

There are a number of other common types you'll come across. For example, a link to the site's favicon:

```html
<link rel="icon" href="favicon.ico" />
```

There are a number of other icon `rel` values, mainly used to indicate special icon types for use on various mobile platforms, e.g.:

```html
<link
  rel="apple-touch-icon"
  sizes="114x114"
  href="apple-icon-114.png"
  type="image/png" />
```

The `sizes` attribute indicates the icon size, while the `type` contains the MIME type of the resource being linked.
These provide useful hints to allow the browser to choose the most appropriate icon available.

You can also provide a media type or query inside a `media` attribute; this resource will then only be loaded if the media condition is true. For example:

```html
<link href="print.css" rel="stylesheet" media="print" />
<link href="mobile.css" rel="stylesheet" media="screen and (width <= 600px)" />
```

Some interesting new performance and security features have been added to the `<link>` element too. Take this example:

```html
<link
  rel="preload"
  href="myFont.woff2"
  as="font"
  type="font/woff2"
  crossorigin="anonymous" />
```

A `rel` value of `preload` indicates that the browser should preload this resource (see [`rel="preload"`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) for more details), with the `as` attribute indicating the specific class of content being fetched.
The `crossorigin` attribute indicates whether the resource should be fetched with a [CORS](../glossary/Glossary-CORS--da176def7b.md) request.

Other usage notes:

- A `<link>` element can occur either in the [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) or [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) element, depending on whether it has a [link type](https://html.spec.whatwg.org/multipage/links.html#body-ok) that is **body-ok**.
  For example, the `stylesheet` link type is body-ok, and therefore `<link rel="stylesheet">` is permitted in the body.
  However, this isn't a good practice to follow; it makes more sense to separate your `<link>` elements from your body content, putting them in the `<head>`.
- When using `<link>` to establish a favicon for a site, and your site uses a Content Security Policy (CSP) to enhance its security, the policy applies to the favicon.
  If you encounter problems with the favicon not loading, verify that the [Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) header's [`img-src` directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-img-src--0031bd15d1.md) is not preventing access to it.
- The HTML and XHTML specifications define event handlers for the `<link>` element, but it is unclear how they would be used.
- Under XHTML 1.0, [void elements](https://developer.mozilla.org/en-US/docs/Glossary/void%20element) such as `<link>` require a trailing slash: `<link />`.
- WebTV supports the use of the value `next` for `rel` to preload the next page in a document series.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `as`
  - : This attribute is required when [`rel="preload"`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) has been set on the `<link>` element, optional when [`rel="modulepreload"`](Web-HTML-Reference-Attributes-rel-modulepreload--64702adf22.md) has been set, and otherwise should not be used.
    It specifies the type of content being loaded by the `<link>`, which is necessary for request matching, application of correct [content security policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), and setting of correct [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) request header.

    Furthermore, `rel="preload"` uses this as a signal for request prioritization.
    The table below lists the valid values for this attribute and the elements or resources they apply to.

    <table class="standard-table">
      <thead>
        <tr>
          <th scope="col"><code>As</code> value</th>
          <th scope="col"><code>Rel</code> value</th>
          <th scope="col">Applies To</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>audioworklet</td>
          <td>modulepreload</td>
          <td><a href="../web-api/Web-API-AudioWorklet--a1806abce5.md">AudioWorklet</a> modules</td>
        </tr>
        <tr>
          <td>fetch</td>
          <td>preload</td>
          <td>
            <p>fetch, XHR</p>
            <div class="notecard note">
              <p>
                <strong>Note:</strong> This value also requires
                <code>&#x3C;link></code> to contain the crossorigin attribute, see <a href="Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md">CORS-enabled fetches</a>.
              </p>
            </div>
          </td>
        </tr>
        <tr>
          <td>font</td>
          <td>preload</td>
          <td>
            <p>CSS @font-face</p>
            <div class="notecard note">
              <p>
                <strong>Note:</strong> This value also requires
                <code>&#x3C;link></code> to contain the crossorigin attribute, see <a href="Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md">CORS-enabled fetches</a>.
              </p>
            </div>
          </td>
        </tr>
        <tr>
          <td>image</td>
          <td>preload</td>
          <td>
            <code>&#x3C;img></code> and <code>&#x3C;picture></code> elements with
            srcset or imageset attributes, SVG <code>&#x3C;image></code> elements,
            CSS <code>*-image</code> rules
          </td>
        </tr>
        <tr>
          <td>json</td>
          <td>modulepreload</td>
          <td>
            Supplementary JSON file
          </td>
        </tr>
        <tr>
          <td>paintworklet</td>
          <td>modulepreload</td>
          <td><a href="../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md">PaintWorklet</a> modules</td>
        </tr>
        <tr>
          <td>script</td>
          <td>preload or modulepreload</td>
          <td>
            <code>&#x3C;script></code> elements, Worker <code>importScripts</code>, and <code>modulepreload</code> destinations.
          </td>
        </tr>
        <tr>
          <td>serviceworker</td>
          <td>modulepreload</td>
          <td><a href="../web-api/Web-API-ServiceWorker--f41532192a.md">ServiceWorker</a> modules</td>
        </tr>
        <tr>
          <td>sharedworker</td>
          <td>modulepreload</td>
          <td><a href="../web-api/Web-API-SharedWorker--7e151cc5c5.md">SharedWorker</a></td>
        </tr>
        <tr>
          <td>style</td>
          <td>preload or modulepreload</td>
          <td>
            <code>&#x3C;link rel=stylesheet></code> elements, CSS
            <code>@import</code> and <code>modulepreload</code> destinations.
          </td>
        </tr>
        <tr>
          <td>text</td>
          <td>modulepreload</td>
          <td>Supplementary plain text file</td>
        </tr>
        <tr>
          <td>track</td>
          <td>preload</td>
          <td><code>&#x3C;track></code> elements (<a href="../web-api/Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md">WebVTT</a>, MIME type <code>text/vtt</code>)</td>
        </tr>
        <tr>
          <td>worker</td>
          <td>modulepreload</td>
          <td><a href="../web-api/Web-API-Worker--631c914a06.md">Worker</a> modules</td>
        </tr>
      </tbody>
    </table>

- `blocking`
  - : This attribute explicitly indicates that certain operations should be blocked until specific conditions are met. It must only be used when the `rel` attribute contains the `expect` or `stylesheet` keywords. With [`rel="expect"`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), it indicates that operations should be blocked until a specific DOM node has been parsed. With [`rel="stylesheet"`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md), it indicates that operations should be blocked until an external stylesheet and its critical subresources have been fetched and applied to the document. The operations that are to be blocked must be a space-separated list of blocking tokens listed below. Currently there is only one token:
    - `render`: The rendering of content on the screen is blocked.

    > [!NOTE]
    > Only `link` elements in the document's `<head>` can possibly block rendering. By default, a `link` element with `rel="stylesheet"` in the `<head>` blocks rendering when the browser discovers it during parsing. If such a `link` element is added dynamically via script, you must additionally set `blocking = "render"` for it to block rendering.

- [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicates whether [CORS](../glossary/Glossary-CORS--da176def7b.md) must be used when fetching the resource.
    [CORS-enabled images](Web-HTML-How_to-CORS_enabled_image--c7544e165a.md) can be reused in the [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element without being _tainted_.
    The allowed values are:
    - `anonymous`
      - : A cross-origin request (i.e., with an [Origin](../web-http/Web-HTTP-Reference-Headers-Origin--4fe477d212.md) HTTP header) is performed, but no credential is sent (i.e., no cookie, X.509 certificate, or HTTP Basic authentication).
        If the server does not give credentials to the origin site (by not setting the [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) HTTP header) the resource will be tainted and its usage restricted.
    - `use-credentials`
      - : A cross-origin request (i.e., with an `Origin` HTTP header) is performed along with a credential sent (i.e., a cookie, certificate, and/or HTTP Basic authentication is performed).
        If the server does not give credentials to the origin site (through [Access-Control-Allow-Credentials](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md) HTTP header), the resource will be _tainted_ and its usage restricted.

    If the attribute is not present, the resource is fetched without a [CORS](../glossary/Glossary-CORS--da176def7b.md) request (i.e., without sending the `Origin` HTTP header), preventing its non-tainted usage. If invalid, it is handled as if the enumerated keyword **anonymous** was used.
    See [CORS settings attributes](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for additional information.

- `disabled`
  - : For `rel="stylesheet"` only, the `disabled` Boolean attribute indicates whether the described stylesheet should be loaded and applied to the document.
    If `disabled` is specified in the HTML when it is loaded, the stylesheet will not be loaded during page load.
    Instead, the stylesheet will be loaded on-demand, if and when the `disabled` attribute is changed to `false` or removed.

    Setting the `disabled` property in the DOM causes the stylesheet to be removed from the document's [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets) list.

- [`fetchpriority`](Web-HTML-Reference-Attributes-fetchpriority--bb3ed88f8c.md)
  - : Provides a hint of the relative priority to use when fetching a resource of a particular type. Allowed values:
    - `high`
      - : Fetch the resource at a high priority relative to other resources of the same type.
    - `low`
      - : Fetch the resource at a low priority relative to other resources of the same type.
    - `auto`
      - : Don't set a preference for the fetch priority.
        This is the default.
        It is used if no value or an invalid value is set.
- `href`
  - : This attribute specifies the [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) of the linked resource. A URL can be absolute or relative.
- `hreflang`
  - : This attribute indicates the language of the linked resource.
    It is purely advisory.
    Values should be valid [BCP 47 language tags](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
    Use this attribute only if the [`href`](Web-HTML-Reference-Elements-a--07936cb586.md) attribute is present.
- `imagesizes`
  - : For `rel="preload"` and `as="image"` only, the `imagesizes` attribute has similar syntax and semantics as the [`sizes`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute that indicates to preload the appropriate resource used by an `img` element with corresponding values for its `srcset` and `sizes` attributes.
- `imagesrcset`
  - : For `rel="preload"` and `as="image"` only, the `imagesrcset` attribute has similar syntax and semantics as the [`srcset`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute that indicates to preload the appropriate resource used by an `img` element with corresponding values for its `srcset` and `sizes` attributes.
- [`integrity`](Web-HTML-Reference-Attributes-integrity--5fb68f4b0c.md)
  - : This attribute contains one or more [hashes](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the resource. It is used to ensure that the content of the resource is what the developer expects it to be, and has not been replaced with a malicious copy in a [supply chain attack](../web-security/Web-Security-Attacks-Supply_chain_attacks--a4d837a183.md). The attribute must only be specified when the `rel` attribute is set to `stylesheet`, `preload`, or `modulepreload`.
    See [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md).
- `media`
  - : This attribute specifies the media that the linked resource applies to. Its value must be a media type / [media query](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md).
    This attribute is mainly useful when linking to external stylesheets — it allows the user agent to pick the best adapted one for the device it runs on.

- `referrerpolicy`
  - : A string indicating which referrer to use when fetching the resource. For detailed explanations and examples of each policy, see the [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header documentation.
    - `no-referrer` means that the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade` means that no [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will be sent when navigating to an origin without TLS (HTTPS).
      This is a user agent's default behavior, if no policy is otherwise specified.
    - `origin` means that the referrer will be the origin of the page, which is roughly the scheme, the host, and the port.
    - `origin-when-cross-origin` means that navigating to other origins will be limited to the scheme, the host, and the port, while navigating on the same origin will include the referrer's path.
    - `same-origin` means that the referrer (origin, path, and query string) is sent for same-origin requests, but no referrer is sent for cross-origin requests.
    - `strict-origin` means that only the origin is sent when the protocol security level stays the same (HTTPS→HTTPS). No referrer is sent to less secure destinations (HTTPS→HTTP). This is important for HTTPS pages because it prevents leaking referrer information to insecure origins.
    - `strict-origin-when-cross-origin` means that the full referrer is sent for same-origin requests. For cross-origin requests, only the origin is sent when the protocol stays the same (HTTPS→HTTPS), and no referrer is sent when downgrading to HTTP. This is the default value, which balances functionality with privacy and security for HTTPS sites.
    - `unsafe-url` means that the referrer will include the origin and the path (but not the fragment, password, or username).
      This case is unsafe because it can leak origins and paths from TLS-protected resources to insecure origins.

- [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : This attribute names a relationship of the linked document to the current document. The attribute must be a space-separated list of [link type values](Web-HTML-Reference-Attributes-rel--a25936ab9e.md).
- `sizes`
  - : This attribute defines the sizes of the icons for visual media contained in the resource.
    It must be present only if the [`rel`](#rel) contains a value of `icon` or a non-standard type such as Apple's `apple-touch-icon`.
    It may have the following values:
    - `any`, meaning that the icon can be scaled to any size as it is in a vector format, like `image/svg+xml`.
    - a white-space separated list of sizes, each in the format `<width in pixels>x<height in pixels>` or `<width in pixels>X<height in pixels>`. Each of these sizes must be contained in the resource.

    > [!NOTE]
    > Most icon formats are only able to store one single icon; therefore, most of the time, the [`sizes`](#sizes) attribute contains only one entry.
    > Microsoft's ICO format and Apple's ICNS format can store multiple icon sizes in a single file. ICO has better browser support, so you should use this format if cross-browser support is a concern.

- `title`
  - : The `title` attribute has special semantics on the `<link>` element.
    When used on a `<link rel="stylesheet">` it defines a [default or an alternate stylesheet](Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md).
- `type`
  - : This attribute is used to define the type of the content linked to.
    The value of the attribute should be a MIME type such as **text/html**, **text/css**, and so on.
    The common use of this attribute is to define the type of stylesheet being referenced (such as **text/css**), but given that CSS is the only stylesheet language used on the web, not only is it possible to omit the `type` attribute, but is actually now recommended practice.
    It is also used on `rel="preload"` link types, to make sure the browser only downloads file types that it supports.

### Non-standard attributes

- `target` *[deprecated]*
  - : Defines the frame or window name that has the defined linking relationship or that will show the rendering of any linked resource.

### Obsolete attributes

- `charset` *[deprecated]*
  - : This attribute defines the character encoding of the linked resource.
    The value is a space- and/or comma-delimited list of character sets as defined in [RFC 2045](https://www.rfc-editor.org/rfc/rfc2045.html).
    The default value is `iso-8859-1`.

    > [!NOTE]
    > To produce the same effect as this obsolete attribute, use the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) HTTP header on the linked resource.

- `rev` *[deprecated]*
  - : The value of this attribute shows the relationship of the current document to the linked document, as defined by the [`href`](#href) attribute.
    The attribute thus defines the reverse relationship compared to the value of the `rel` attribute.
    [Link type values](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) for the attribute are similar to the possible values for [`rel`](#rel).

    > [!NOTE]
    > Instead of `rev`, you should use the [`rel`](#rel) attribute with the opposite [link type value](Web-HTML-Reference-Attributes-rel--a25936ab9e.md).
    > For example, to establish the reverse link for `made`, specify `author`. Also, this attribute doesn't stand for "revision" and must not be used with a version number, even though many sites misuse it in this way.

## Examples

### Including a stylesheet

To include a stylesheet in a page, use the following syntax:

```html
<link href="style.css" rel="stylesheet" />
```

### Providing alternative stylesheets

You can also specify [alternative style sheets](Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md).

The user can choose which style sheet to use by choosing it from the **View > Page Style** menu.
This provides a way for users to see multiple versions of a page.

```html
<link href="default.css" rel="stylesheet" title="Default Style" />
<link href="fancy.css" rel="alternate stylesheet" title="Fancy" />
<link href="basic.css" rel="alternate stylesheet" title="Basic" />
```

### Providing icons for different usage contexts

You can include links to several icons on the same page, and the browser will choose which one works best for its particular context using the `rel` and `sizes` values as hints.

```html
<!-- iPad Pro with high-resolution Retina display: -->
<link
  rel="apple-touch-icon"
  sizes="167x167"
  href="/apple-touch-icon-167x167.png" />
<!-- 3x resolution iPhone: -->
<link
  rel="apple-touch-icon"
  sizes="180x180"
  href="/apple-touch-icon-180x180.png" />
<!-- non-Retina iPad, iPad mini, etc.: -->
<link
  rel="apple-touch-icon"
  sizes="152x152"
  href="/apple-touch-icon-152x152.png" />
<!-- 2x resolution iPhone and other devices: -->
<link rel="apple-touch-icon" href="/apple-touch-icon-120x120.png" />
<!-- basic favicon -->
<link rel="icon" href="/favicon.ico" />
```

For information about what `sizes` to choose for Apple icons, see [Apple's documentation on configuring web applications](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html#//apple_ref/doc/uid/TP40002051-CH3-SW4) and the referenced [Apple human interface guidelines](https://developer.apple.com/design/human-interface-guidelines/app-icons#App-icon-sizes). Usually, it is sufficient to provide a large image, such as 192x192, and let the browser scale it down as needed, but you may want to provide images with different levels of detail for different sizes, as the Apple design guideline recommends. Providing smaller icons for lower resolutions also saves bandwidth.

It may not be necessary to provide `<link>` elements at all. For example, browsers automatically request `/favicon.ico` from the root of a site, and Apple also automatically requests `/apple-touch-icon-[size].png`, `/apple-touch-icon.png`, etc. However, providing explicit links protects you against changes to these conventions.

### Conditionally loading resources with media queries

You can provide a media type or query inside a `media` attribute;
this resource will then only be loaded if the media condition is true. For example:

```html
<link href="print.css" rel="stylesheet" media="print" />
<link href="mobile.css" rel="stylesheet" media="all" />
<link href="desktop.css" rel="stylesheet" media="screen and (width >= 600px)" />
<link
  href="highres.css"
  rel="stylesheet"
  media="screen and (resolution >= 300dpi)" />
```

### Stylesheet load events

You can determine when a style sheet has been loaded by watching for a `load` event to fire on it; similarly, you can detect if an error has occurred while processing a style sheet by watching for an `error` event:

```html
<link rel="stylesheet" href="mystylesheet.css" id="my-stylesheet" />
```

```js
const stylesheet = document.getElementById("my-stylesheet");

stylesheet.onload = () => {
  // Do something interesting; the sheet has been loaded
};

stylesheet.onerror = () => {
  console.log("An error occurred loading the stylesheet!");
};
```

> [!NOTE]
> The `load` event fires once the stylesheet and all of its imported content has been loaded and parsed, and immediately before the styles start being applied to the content.

### Preload examples

You can find a number of `<link rel="preload">` examples in [Preloading content with `rel="preload"`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md).

### Blocking rendering till a resource is fetched

You can include `render` token inside a `blocking` attribute;
the rendering of the page will be blocked till the resource and its critical subresources are fetched and applied to the document. For example:

```html
<link blocking="render" rel="stylesheet" href="example.css" crossorigin />
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        Metadata content.
        If <code><a href="Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md">itemprop</a></code> is present:
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a> and
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th>Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th>Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th>Permitted parents</th>
      <td>
        Any element that accepts metadata elements.
        If <a href="Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md">itemprop</a> is present: any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a> with <code>href</code> attribute</td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th>DOM interface</th>
      <td>[HTMLLinkElement](../web-api/Web-API-HTMLLinkElement--1bb580b98a.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link)

## See also

- [Link](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md) HTTP header
- [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) HTTP header
