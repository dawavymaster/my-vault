---
title: MDN — `<a>` HTML anchor element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e23ec2c0fd7060b94b9c4a9b7c4df7ada7ae0a41d27b2233cc4a45fe35e26b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2968
---

# MDN — `<a>` HTML anchor element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [Creating links](../learn_web_development/Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Blob: type property](../web-api/Web-API-Blob-type--050c82230b.md) · [HTMLAnchorElement](../web-api/Web-API-HTMLAnchorElement--788be217c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/a/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/a/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.a`

## Reference text

The **`<a>`** [HTML](Web-HTML--861c0fcac6.md) element (or _anchor_ element), with [its `href` attribute](#href), creates a hyperlink to web pages, files, email addresses, locations in the same page, or anything else a URL can address.

Content within each `<a>` _should_ indicate the link's destination. If the `href` attribute is present, pressing the enter key while focused on the `<a>` element will activate it.

[MDN InteractiveExample — HTML Demo: &lt;a&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

```html interactive-example
<p>You can reach Michael at:</p>

<ul>
  <li><a href="https://example.com">Website</a></li>
  <li><a href="mailto:m.bluth@example.com">Email</a></li>
  <li><a href="tel:+123456789">Phone</a></li>
</ul>
```

```css interactive-example
li {
  margin-bottom: 0.5rem;
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `attributionsrc` *[deprecated]* [Upstream template: non-standard_inline]
  - : Specifies that you want the browser to send an [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header. On the server-side this is used to trigger sending an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) header in the response, to register a [navigation-based attribution source](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_sources#navigation-based_attribution_sources).

    The browser stores the source data associated with the navigation-based attribution source (as provided in the [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) response header) when the user clicks the link. See the [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) for more details.

    There are two versions of this attribute that you can set:
    - Boolean, i.e., just the `attributionsrc` name. This specifies that you want the [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header sent to the same server as the `href` attribute points to. This is fine when you are handling the attribution source registration on the same server.
    - Value containing one or more URLs, for example:

      ```html
      attributionsrc="https://a.example/register-source
      https://b.example/register-source"
      ```

      This is useful in cases where the requested resource is not on a server you control, or you just want to handle registering the attribution source on a different server. In this case, you can specify one or more URLs as the value of `attributionsrc`. When the resource request occurs, the [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header will be sent to the URL(s) specified in `attributionsrc` in addition to the resource origin. These URLs can then respond with the [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) to complete registration.

      > [!NOTE]
      > Specifying multiple URLs means that multiple attribution sources can be registered on the same feature. You might for example have different campaigns that you are trying to measure the success of, which involve generating different reports on different data.

    `<a>` elements cannot be used as attribution triggers, only sources.

- `download`
  - : Causes the browser to treat the linked URL as a download. Can be used with or without a `filename` value:
    - Without a value, the browser will suggest a filename/extension, generated from various sources:
      - The [Content-Disposition](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) HTTP header
      - The final segment in the URL [path](../web-api/Web-API-URL-pathname--dde869973e.md)
      - The [media type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) (from the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header, the start of a [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md), or [Blob.type](../web-api/Web-API-Blob-type--050c82230b.md) for a [`blob:` URL](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md))

    - `filename`: defining a value suggests it as the filename. `/` and `\` characters are converted to underscores (`_`). Filesystems may forbid other characters in filenames, so browsers will adjust the suggested name if necessary. This adjustment happens when the download is triggered and is not observable via the [HTMLAnchorElement.download](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/download) property.

    > [!NOTE]
    >
    > - `download` only works for [same-origin URLs](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md), same-origin [`blob:`](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md), and [`data:`](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md) schemes. For other URLs, the `download` attribute is ignored and a normal navigation happens, although the target page may still use `Content-Disposition` to instruct a download.
    > - How browsers treat downloads varies by browser, user settings, and other factors. The user may be prompted before a download starts, or the file may be saved automatically, or it may open automatically, either in an external application or in the browser itself.
    > - The `download` attribute, when honored, overrides the `Content-Disposition: inline` behavior, but the `filename` parameter of `Content-Disposition` overrides the name in the `download` attribute.

- `href`
  - : The URL that the hyperlink points to. Links are not restricted to HTTP-based URLs — they can use any URL scheme supported by browsers:
    - Telephone numbers with `tel:` URLs
    - Email addresses with `mailto:` URLs
    - SMS text messages with `sms:` URLs
    - Executable code with [`javascript:` URLs](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md)
    - While web browsers may not support other URL schemes, websites can with [`registerProtocolHandler()`](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md)

    Moreover other URL features can locate specific parts of the resource, including:
    - Sections of a page with document fragments
    - Specific text portions with [text fragments](../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md)
    - Pieces of media files with media fragments

- `hreflang`
  - : Hints at the human language of the linked URL. No built-in functionality. Allowed values are the same as [the global `lang` attribute](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md).
- `interestfor` *[experimental]* [Upstream template: non-standard_inline]
  - : Defines the `<a>` element as an **interest invoker**. Its value is the `id` of the target element, which will be affected in some way (normally shown or hidden) when interest is shown or lost on the invoker element (for example, by hovering/unhovering or focusing/blurring it). See [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) for more details and examples.
- `ping`
  - : A space-separated list of URLs. When the link is followed, the browser will send [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` to the URLs. Typically for tracking.
- `referrerpolicy`
  - : How much of the [referrer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) to send when following the link.
    - `no-referrer`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent to [origin](../glossary/Glossary-Origin--63ebd9f4a6.md)s without [TLS](../glossary/Glossary-TLS--e0a20952b0.md) ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)).
    - `origin`: The sent referrer will be limited to the origin of the referring page: its [scheme](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), [host](https://developer.mozilla.org/en-US/docs/Glossary/host), and [port](https://developer.mozilla.org/en-US/docs/Glossary/port).
    - `origin-when-cross-origin`: The referrer sent to other origins will be limited to the scheme, the host, and the port. Navigations on the same origin will still include the path.
    - `same-origin`: A referrer will be sent for [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy), but cross-origin requests will contain no referrer information.
    - `strict-origin`: Only send the origin of the document as the referrer when the protocol security level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination (HTTPS→HTTP).
    - `strict-origin-when-cross-origin` (default): Send a full URL when performing a same-origin request, only send the origin when the protocol security level stays the same (HTTPS→HTTPS), and send no header to a less secure destination (HTTPS→HTTP).
    - `unsafe-url`: The referrer will include the origin _and_ the path (but not the [fragment](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hash), [password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/password), or [username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/username)). **This value is unsafe**, because it leaks origins and paths from TLS-protected resources to insecure origins.

- [`rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : The relationship of the linked URL as space-separated link types.
- `target`
  - : Where to display the linked URL, as the name for a _browsing context_ (a tab, window, or [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)). The following keywords have special meanings for where to load the URL:
    - `_self`: The current browsing context. (Default)
    - `_blank`: Usually a new tab, but users can configure browsers to open a new window instead.
    - `_parent`: The parent browsing context of the current one. If no parent, behaves as `_self`.
    - `_top`: The topmost browsing context. To be specific, this means the "highest" context that's an ancestor of the current one. If no ancestors, behaves as `_self`.
    - `_unfencedTop`: Allows embedded [fenced frames](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API) to navigate the top-level frame (i.e., traversing beyond the root of the fenced frame, unlike other reserved destinations). Note that the navigation will still succeed if this is used outside of a fenced frame context, but it will not act like a reserved keyword.

    > [!NOTE]
    > Setting `target="_blank"` on `<a>` elements implicitly provides the same `rel` behavior as setting [`rel="noopener"`](Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) which does not set `window.opener`.

- `type`
  - : Hints at the linked URL's format with a [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type). No built-in functionality.

### Deprecated attributes

- `charset` *[deprecated]*
  - : Hinted at the [character encoding](https://developer.mozilla.org/en-US/docs/Glossary/character%20encoding) of the linked URL.

    > [!NOTE]
    > This attribute is deprecated and **should not be used by authors**. Use the HTTP [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header on the linked URL.

- `coords` *[deprecated]*
  - : Used with [the `shape` attribute](#shape). A comma-separated list of coordinates.
- `name` *[deprecated]*
  - : Was required to define a possible target location in a page. In HTML 4.01, `id` and `name` could both be used on `<a>`, as long as they had identical values.

    > [!NOTE]
    > Use the global attribute [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) instead.

- `rev` *[deprecated]*
  - : Specified a reverse link; the opposite of [the `rel` attribute](#rel). Deprecated for being very confusing.
- `shape` *[deprecated]*
  - : The shape of the hyperlink's region in an image map.

    > [!NOTE]
    > Use the [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) element for image maps instead.

## Accessibility

### Strong link text

**The content inside a link should indicate where the link goes**, even out of context.

#### Inaccessible, weak link text

A sadly common mistake is to only link the words "click here" or "here":

```html example-bad
<p>Learn more about our products <a href="/products">here</a>.</p>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

#### Accessible, strong link text

Luckily, this is an easy fix, and it's actually shorter than the inaccessible version!

```html example-good
<p>Learn more <a href="/products">about our products</a>.</p>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

Assistive software has shortcuts to list all links on a page. However, strong link text benefits all users — the "list all links" shortcut emulates how sighted users quickly scan pages.

### onclick events

Anchor elements are often abused as fake buttons by setting their `href` to `#` or [`javascript:void(0)`](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md) to prevent the page from refreshing, then listening for their `click` events.

These bogus `href` values cause unexpected behavior when copying/dragging links, opening links in a new tab/window, bookmarking, or when JavaScript is loading, errors, or is disabled. They also convey incorrect semantics to assistive technologies, like screen readers.

Use a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) instead. In general, **you should only use a hyperlink for navigation to a real URL**.

### External links and linking to non-HTML resources

Links that open in a new tab/window via `target="_blank"`, or links that point to a download file should indicate what will happen when the link is followed.

People experiencing low vision conditions, navigating with the aid of screen reading technology, or with cognitive concerns may be confused when a new tab, window, or application opens unexpectedly. Older screen-reading software may not even announce the behavior.

#### Link that opens a new tab/window

```html
<a target="_blank" href="https://www.wikipedia.org">
  Wikipedia (opens in new tab)
</a>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

#### Link to a non-HTML resource

If an icon is used to signify link behavior, make sure it has an [`alt` attribute](Web-HTML-Reference-Elements-img--54b84efd38.md) to describe its purpose. In case the icon is missing, the `alt` attribute's content will still convey the link's behavior.

```html
<p>
  <a href="https://www.wikipedia.org/" target="_blank">
    Wikipedia
    <img src="new-tab.svg" width="14" alt="(Opens in new tab)" />
  </a>
  <br />
  <a href="2017-annual-report.ppt">
    2017 annual report
    <img src="powerpoint.svg" width="14" alt="(PowerPoint file)" />
  </a>
</p>
<p>
  <a href="https://www.wikipedia.org/" target="_blank">
    Wikipedia
    <img src="missing-icon.svg" width="14" alt="(Opens in new tab)" />
  </a>
  <br />
  <a href="2017-annual-report.ppt">
    2017 annual report
    <img src="missing-icon.svg" width="14" alt="(PowerPoint file)" />
  </a>
</p>
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

- [WebAIM: Links and Hypertext - Hypertext Links](https://webaim.org/techniques/hypertext/hypertext_links)
- [MDN / Understanding WCAG, Guideline 3.2](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Understandable--a99c2fe71c.md)
- [G200: Opening new windows and tabs from a link only when necessary](https://www.w3.org/TR/WCAG20-TECHS/G200.html)
- [G201: Giving users advanced warning when opening a new window](https://www.w3.org/TR/WCAG20-TECHS/G201.html)

### Skip links

A **skip link** is a link placed as early as possible in [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) content that points to the beginning of the page's main content. Usually, CSS hides a skip link offscreen until focused.

```html
<body>
  <a href="#content" class="skip-link">Skip to main content</a>

  <header>…</header>

  <!-- The skip link jumps to here -->
  <main id="content"></main>
</body>
```

```css
.skip-link {
  position: absolute;
  top: -3em;
  background: white;
}
.skip-link:focus {
  top: 0;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

Skip links let keyboard users bypass content repeated throughout multiple pages, such as header navigation.

Skip links are especially useful for people who navigate with the aid of assistive technology such as switch control, voice command, or mouth sticks/head wands, where the act of moving through repetitive links can be laborious.

- [WebAIM: "Skip Navigation" Links](https://webaim.org/techniques/skipnav/)
- [How-to: Use Skip Navigation links](https://www.a11yproject.com/posts/skip-nav-links/)
- [MDN / Understanding WCAG, Guideline 2.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Understanding Success Criterion 2.4.1](https://www.w3.org/TR/UNDERSTANDING-WCAG20/navigation-mechanisms-skip.html)

### Size and proximity

#### Size

Interactive elements, like links, should provide an area large enough that it is easy to activate them. This helps a variety of people, including those with motor control issues and those using imprecise inputs such as a touchscreen. A minimum size of 44×44 [CSS pixels](https://w3c.github.io/wcag/guidelines/22/#dfn-css-pixels) is recommended.

Text-only links in prose content are exempt from this requirement, but it's still a good idea to make sure enough text is hyperlinked to be easily activated.

- [Understanding Success Criterion 2.5.5: Target Size](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)
- [Target Size and 2.5.5](https://adrianroselli.com/2019/06/target-size-and-2-5-5.html)
- [Quick test: Large touch targets](https://www.a11yproject.com/posts/large-touch-targets/)

#### Proximity

Interactive elements, like links, placed in close visual proximity should have space separating them. Spacing helps people with motor control issues, who may otherwise accidentally activate the wrong interactive content.

Spacing may be created using CSS properties like [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md).

- [Hand tremors and the giant-button-problem](https://axesslab.com/hand-tremors/)

## Examples

### Linking to an absolute URL

#### HTML

```html
<a href="https://www.mozilla.com">Mozilla</a>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

### Linking to relative URLs

#### HTML

```html
<a href="//example.com">Scheme-relative URL</a>
<a href="/en-US/docs/Web/HTML">Origin-relative URL</a>
<a href="p">Directory-relative URL</a>
<a href="./p">Directory-relative URL</a>
<a href="../p">Parent-directory-relative URL</a>
```

```css hidden
a {
  display: block;
  margin-bottom: 0.5em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

### Linking to an element on the same page

```html
<!-- <a> element links to the section below -->
<p><a href="#Section_further_down">Jump to the heading below</a></p>

<!-- Heading to link to -->
<h2 id="Section_further_down">Section further down</h2>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

> [!NOTE]
> You can use `href="#top"` or the empty fragment (`href="#"`) to link to the top of the current page, [as defined in the HTML specification](https://html.spec.whatwg.org/multipage/browsing-the-web.html#scroll-to-the-fragment-identifier).

### Linking to an email address

To create links that open in the user's email program to let them send a new message, use the `mailto:` scheme:

```html
<a href="mailto:nowhere@mozilla.org">Send email to nowhere</a>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

For details about `mailto:` URLs, such as including a subject or body, see [Email links](../learn_web_development/Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) or [RFC 6068](https://www.rfc-editor.org/rfc/rfc6068.html).

### Linking to telephone numbers

```html
<a href="tel:+49.157.0156">+49 157 0156</a>
<a href="tel:+1(800)555-0123">(800) 555-0123</a>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

`tel:` link behavior varies with device capabilities:

- Cellular devices autodial the number.
- Most operating systems have programs that can make calls, like Skype or FaceTime.
- Websites can make phone calls with [registerProtocolHandler](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md), such as `web.skype.com`.
- Other behaviors include saving the number to contacts, or sending the number to another device.

See [RFC 3966](https://www.rfc-editor.org/rfc/rfc3966.html) for syntax, additional features, and other details about the `tel:` URL scheme.

### Using the download attribute to save a \<canvas> as a PNG

To save a [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element's contents as an image, you can create a link where the `href` is the canvas data as a `data:` URL created with JavaScript and the `download` attribute provides the file name for the downloaded PNG file:

#### Example painting app with save link

##### HTML

```html
<p>
  Paint by holding down the mouse button and moving it.
  <a href="" download="my_painting.png">Download my painting</a>
</p>

<canvas width="300" height="300"></canvas>
```

##### CSS

```css
html {
  font-family: sans-serif;
}
canvas {
  background: white;
  border: 1px dashed;
}
a {
  display: inline-block;
  background: #6699cc;
  color: white;
  padding: 5px 10px;
}
```

##### JavaScript

```js
const canvas = document.querySelector("canvas");
const c = canvas.getContext("2d");
c.fillStyle = "hotpink";
let isDrawing;

function draw(x, y) {
  if (isDrawing) {
    c.beginPath();
    c.arc(x, y, 10, 0, Math.PI * 2);
    c.closePath();
    c.fill();
  }
}

canvas.addEventListener("mousemove", (event) =>
  draw(event.offsetX, event.offsetY),
);
canvas.addEventListener("mousedown", () => (isDrawing = true));
canvas.addEventListener("mouseup", () => (isDrawing = false));

document
  .querySelector("a")
  .addEventListener(
    "click",
    (event) => (event.target.href = canvas.toDataURL()),
  );
```

##### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

## Security and privacy

`<a>` elements can have consequences for the security and privacy of users. See [`Referer` header: privacy and security concerns](../web-privacy/Web-Privacy-Guides-Referer_header-_privacy_and_security_concerns--d0d2e15f50.md) for information.

Using `target="_blank"` without [`rel="noreferrer"`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noreferrer) and [`rel="noopener"`](Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) makes the website vulnerable to [window.opener](../web-api/Web-API-Window-opener--18af04cafb.md) API exploitation attacks, although note that, in newer browser versions setting `target="_blank"` implicitly provides the same protection as setting `rel="noopener"`. See [browser compatibility](#browser_compatibility) for details.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >,
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >interactive content</a
        >, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Transparent</a
        >, except that no descendant may be
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >interactive content</a
        > or an
        <code>&lt;a&gt;</code> element, and no descendant may have a specified
        <a
          href="Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md"
          >tabindex</a
        > attribute.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >, but not other <code>&lt;a&gt;</code> elements.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a> when <code>href</code> attribute is
        present, otherwise
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"><code>generic</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <p>When <code>href</code> attribute is present:</p>
        <ul>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"><code>button</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md"><code>checkbox</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md"><code>menuitem</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md"><code>switch</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md"><code>tab</code></a></li>
          <li><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md"><code>treeitem</code></a></li>
        </ul>
        <p>When <code>href</code> attribute is not present:</p>
        <ul>
          <li>any</li>
        </ul>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLAnchorElement](../web-api/Web-API-HTMLAnchorElement--788be217c9.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a)

## See also

- [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) is similar to `<a>`, but for metadata hyperlinks that are invisible to users.
- [:link](../web-css/Web-CSS-Reference-Selectors--link--3a3d0d6009.md) is a CSS pseudo-class that will match `<a>` elements with URL in `href` attribute that was not yet visited by the user.
- [:visited](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md) is a CSS pseudo-class that will match `<a>` elements with URL in `href` attribute that was visited by the user in the past.
- [:any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link) is a CSS pseudo-class that will match `<a>` elements with `href` attribute.
- [Text fragments](../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md) are user-agent instructions added to URLs that allow content authors to link to specific text on a page, without IDs being required.
