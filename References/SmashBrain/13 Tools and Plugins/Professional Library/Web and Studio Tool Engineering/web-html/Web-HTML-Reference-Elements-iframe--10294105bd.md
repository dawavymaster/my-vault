---
title: MDN — `<iframe>` HTML inline frame element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6049497caedb204f8b270a5495976b311944b3f0e0788eeb43d0e417d9c4c0ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3279
---

# MDN — `<iframe>` HTML inline frame element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Document: referrer property](../web-api/Web-API-Document-referrer--67570b8b30.md) · [Element: requestFullscreen() method](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/iframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/iframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.iframe`

## Reference text

The **`<iframe>`** [HTML](Web-HTML--861c0fcac6.md) element represents a nested [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context), embedding another document into the current one.

[MDN InteractiveExample — HTML Demo: &lt;iframe&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

```html interactive-example
<iframe
  id="inlineFrameExample"
  title="Inline Frame Example"
  width="300"
  height="200"
  src="https://www.openstreetmap.org/export/embed.html?bbox=-0.004017949104309083%2C51.47612752641776%2C0.00030577182769775396%2C51.478569861898606&amp;layer=mapnik">
</iframe>
```

```css interactive-example
iframe {
  border: 1px solid black;
  width: 100%; /* takes precedence over the width set with the HTML width attribute */
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `allow`
  - : Specifies a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) for the `<iframe>`. The policy defines what features are available to the `<iframe>` (for example, access to the microphone, camera, battery, web-share, etc.) based on the origin of the request.

    See [iframes](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) in the `Permissions-Policy` topic for examples.

    > [!NOTE]
    > A Permissions Policy specified by the `allow` attribute implements a further restriction on top of the policy specified in the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header. It doesn't replace it.

- `allowfullscreen`
  - : Set to `true` if the `<iframe>` can activate fullscreen mode by calling the [requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) method.

    > [!NOTE]
    > This attribute is considered a legacy attribute and redefined as `allow="fullscreen *"`.

- `allowpaymentrequest` *[deprecated]* [Upstream template: non-standard_inline]
  - : Set to `true` if a cross-origin `<iframe>` should be allowed to invoke the [Payment Request API](../web-api/Web-API-Payment_Request_API--129b808d4e.md).

    > [!NOTE]
    > This attribute is considered a legacy attribute and redefined as `allow="payment *"`.

- `browsingtopics` [Upstream template: non-standard_inline] *[deprecated]*
  - : A boolean attribute that, if present, specifies that the selected topics for the current user should be sent with the request for the `<iframe>`'s source.

- `credentialless` *[experimental]*
  - : Set to `true` to make the `<iframe>` credentialless, meaning that its content will be loaded in a new, ephemeral context. It doesn't have access to the network, cookies, and storage data associated with its origin. It uses a new context local to the top-level document lifetime. In return, the [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md) (COEP) embedding rules can be lifted, so documents with COEP set can embed third-party documents that do not. See [IFrame credentialless](../web-http/Web-HTTP-Guides-IFrame_credentialless--846f76948f.md) for more details.

- `csp` *[experimental]*
  - : A [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) enforced for the embedded resource. See [HTMLIFrameElement.csp](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/csp) for details.

- `height`
  - : The height of the frame in CSS pixels. Default is `150`.
- `loading`
  - : Indicates when the browser should load the iframe:
    - `eager`
      - : Load the iframe immediately on page load (this is the default value).
    - `lazy`
      - : Defer loading of the iframe until it reaches a calculated distance from the [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport), as defined by the browser.
        The intent is to avoid using the network and storage bandwidth required to fetch the frame until the browser is reasonably certain that it will be needed.
        This improves the performance and cost in most typical use cases, in particular by reducing initial page load times.

        Loading is only deferred when JavaScript is enabled. This is an anti-tracking measure, because if a user agent supported lazy loading when scripting is disabled, it would still be possible for a site to track a user's approximate scroll position throughout a session, by strategically placing iframes in a page's markup such that a server can track how many iframes are requested and when.

- `name`
  - : A targetable name for the embedded browsing context. This can be used in the `target` attribute of the [a](Web-HTML-Reference-Elements-a--07936cb586.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md), or [base](Web-HTML-Reference-Elements-base--1ad2123a63.md) elements; the `formtarget` attribute of the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) or [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements; or the `windowName` parameter in the [window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md) method. In addition, the name becomes a property of the [Window](../web-api/Web-API-Window--0813be973f.md) and [Document](../web-api/Web-API-Document--50ea3a2869.md) objects, containing a reference to the embedded window or the element itself.

- `privateToken` *[experimental]*
  - : Contains a string representation of an options object representing a [private state token](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) operation; this object has the same structure as the `RequestInit` dictionary's [`privateToken`](../web-api/Web-API-RequestInit--7425107633.md) property. IFrames containing this attribute can initiate operations such as issuing or redeeming tokens when their embedded content is loaded.

- `referrerpolicy`
  - : Indicates which [referrer](../web-api/Web-API-Document-referrer--67570b8b30.md) to send when fetching the frame's resource:
    - `no-referrer`
      - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade`
      - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent to [origin](../glossary/Glossary-Origin--63ebd9f4a6.md)s without [TLS](../glossary/Glossary-TLS--e0a20952b0.md) ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)).
    - `origin`
      - : The sent referrer will be limited to the origin of the referring page: its [scheme](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), [host](https://developer.mozilla.org/en-US/docs/Glossary/host), and [port](https://developer.mozilla.org/en-US/docs/Glossary/port).
    - `origin-when-cross-origin`
      - : The referrer sent to other origins will be limited to the scheme, the host, and the port. Navigations on the same origin will still include the path.
    - `same-origin`
      - : A referrer will be sent for [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy), but cross-origin requests will contain no referrer information.
    - `strict-origin`
      - : Only send the origin of the document as the referrer when the protocol security level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination (HTTPS→HTTP).
    - `strict-origin-when-cross-origin` (default)
      - : Send a full URL when performing a same-origin request, only send the origin when the protocol security level stays the same (HTTPS→HTTPS), and send no header to a less secure destination (HTTPS→HTTP).
    - `unsafe-url`
      - : The referrer will include the origin _and_ the path (but not the [fragment](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hash), [password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/password), or [username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/username)). **This value is unsafe**, because it leaks origins and paths from TLS-protected resources to insecure origins.

- `sandbox`
  - : Controls the restrictions applied to the content embedded in the `<iframe>`. The value of the attribute can either be empty to apply all restrictions, or space-separated tokens to lift particular restrictions:
    - `allow-downloads`
      - : Allows downloading files through an [a](Web-HTML-Reference-Elements-a--07936cb586.md) or [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) element with the [download](Web-HTML-Reference-Elements-a--07936cb586.md) attribute, as well as through the navigation that leads to a download of a file. This works regardless of whether the user clicked on the link, or JS code initiated it without user interaction.
    - `allow-forms`
      - : Allows the page to submit forms. If this keyword is not used, a form will be displayed as normal, but submitting it will not trigger input validation, send data to a web server, or close a dialog.
    - `allow-modals`
      - : Allows the page to open modal windows by [Window.alert()](../web-api/Web-API-Window-alert--b0356be752.md), [Window.confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md), [Window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print) and [Window.prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md), while opening a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) is allowed regardless of this keyword. It also allows the page to receive [BeforeUnloadEvent](https://developer.mozilla.org/en-US/docs/Web/API/BeforeUnloadEvent) event.
    - `allow-orientation-lock`
      - : Lets the resource [lock the screen orientation](https://developer.mozilla.org/en-US/docs/Web/API/Screen/lockOrientation).
    - `allow-pointer-lock`
      - : Allows the page to use the [Pointer Lock API](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md).
    - `allow-popups`
      - : Allows popups (created, for example, by [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md) or `target="_blank"`). If this keyword is not used, such functionality will silently fail.
    - `allow-popups-to-escape-sandbox`
      - : Allows a sandboxed document to open a new browsing context without forcing the sandboxing flags upon it. This will allow, for example, a third-party advertisement to be safely sandboxed without forcing the same restrictions upon the page the ad links to. If this flag is not included, a redirected page, popup window, or new tab will be subject to the same sandbox restrictions as the originating `<iframe>`.
    - `allow-presentation`
      - : Allows embedders to have control over whether an iframe can start a [presentation session](https://developer.mozilla.org/en-US/docs/Web/API/PresentationRequest).
    - `allow-same-origin`
      - : If this token is not used, the resource is treated as being from a special origin that always fails the [same-origin policy](https://developer.mozilla.org/en-US/docs/Glossary/same-origin%20policy) (potentially preventing access to [data storage/cookies](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) and some JavaScript APIs).
        > [!NOTE]
        > When `allow-same-origin` is present, a same-origin parent document can still access and interact with the iframe's DOM even if `allow-scripts` is not set. The `allow-scripts` token only controls script execution within the embedded browsing context and does not affect DOM access from the parent.
    - `allow-scripts`
      - : Allows the page to run scripts (but not create pop-up windows). If this keyword is not used, this operation is not allowed.
    - `allow-storage-access-by-user-activation` *[experimental]*
      - : Allows a document loaded in the `<iframe>` to use the [Storage Access API](https://developer.mozilla.org/en-US/docs/Web/API/Storage%20Access%20API) to request access to unpartitioned cookies.
    - `allow-top-navigation`
      - : Lets the resource navigate the top-level browsing context (the one named `_top`).
    - `allow-top-navigation-by-user-activation`
      - : Lets the resource navigate the top-level browsing context, but only if initiated by a user gesture.
    - `allow-top-navigation-to-custom-protocols`
      - : Allows navigations to non-`http` protocols built into browser or [registered by a website](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md). This feature is also activated by `allow-popups` or `allow-top-navigation` keyword.

    > [!NOTE]
    >
    > - The `sandbox` attribute can block the browser's built-in PDF viewer. See [Embedding PDFs](#embedding_pdfs).
    > - When the embedded document has the same origin as the embedding page, it is **strongly discouraged** to use both `allow-scripts` and `allow-same-origin`, as that lets the embedded document remove the `sandbox` attribute — making it no more secure than not using the `sandbox` attribute at all.
    > - Sandboxing is useless if the attacker can display content outside a sandboxed `iframe` — such as if the viewer opens the frame in a new tab. Such content should be also served from a _separate origin_ to limit potential damage.

    > [!NOTE]
    > When redirecting the user, opening a popup window, or opening a new tab from an embedded page within an `<iframe>` with the `sandbox` attribute, the new browsing context is subject to the same `sandbox` restrictions. This can create issues — for example, if a page embedded within an `<iframe>` without a `sandbox="allow-forms"` or `sandbox="allow-popups-to-escape-sandbox"` attribute set on it opens a new site in a separate tab, form submission in that new browsing context will silently fail.

- `src`
  - : The URL of the page to embed. Use a value of `about:blank` to embed an empty page that conforms to the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md). Also note that programmatically removing an `<iframe>`'s src attribute (e.g., via [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute)) causes `about:blank` to be loaded in the frame in Firefox (from version 65), Chromium-based browsers, and Safari/iOS.

    > [!NOTE]
    > The `about:blank` page uses the embedding document's URL as its base URL when resolving any relative URLs, such as anchor links.

- `srcdoc`
  - : Inline HTML to embed, overriding the `src` attribute. Its content should follow the syntax of a full HTML document, which includes the doctype directive, `<html>`, `<body>` tags, etc., although most of them can be omitted, leaving only the body content. This doc will have `about:srcdoc` as its location. If a browser does not support the `srcdoc` attribute, it will fall back to the URL in the `src` attribute.

    > [!NOTE]
    > The `about:srcdoc` page uses the embedding document's URL as its base URL when resolving any relative URLs, such as anchor links.

- `width`
  - : The width of the frame in CSS pixels. Default is `300`.

### Deprecated attributes

These attributes are deprecated and may no longer be supported by all user agents. You should not use them in new content, and try to remove them from existing content.

- `align` *[deprecated]*
  - : The alignment of this element with respect to the surrounding context.
- `frameborder` *[deprecated]*
  - : The value `1` (the default) draws a border around this frame. The value `0` removes the border around this frame, but you should instead use the CSS property [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) to control `<iframe>` borders.
- `longdesc` *[deprecated]*
  - : A URL of a long description of the frame's content. Due to widespread misuse, this is not helpful for non-visual browsers.
- `marginheight` *[deprecated]*
  - : The amount of space in pixels between the frame's content and its top and bottom borders.
- `marginwidth` *[deprecated]*
  - : The amount of space in pixels between the frame's content and its left and right borders.
- `scrolling` *[deprecated]*
  - : Indicates when the browser should provide a scrollbar for the frame:
    - `auto`
      - : Only when the frame's content is larger than its dimensions.
    - `yes`
      - : Always show a scrollbar.
    - `no`
      - : Never show a scrollbar.

## Usage notes

Each embedded browsing context has its own [document](../web-api/Web-API-Document--50ea3a2869.md) and allows URL navigations. The navigations of each embedded browsing context are linearized into the [session history](../web-api/Web-API-History--03b1b9a6f2.md) of the _topmost_ browsing context. The browsing context that embeds the others is called the _parent browsing context_. The _topmost_ browsing context — the one with no parent — is usually the browser window, represented by the [Window](../web-api/Web-API-Window--0813be973f.md) object.

> [!WARNING]
> Because each browsing context is a complete document environment, every `<iframe>` in a page requires increased memory and other computing resources. While theoretically you can use as many `<iframe>`s as you like, check for performance problems.

### Scripting

Inline frames, like [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) elements, are included in the [window.frames](https://developer.mozilla.org/en-US/docs/Web/API/window/frames) pseudo-array.

With the DOM [HTMLIFrameElement](../web-api/Web-API-HTMLIFrameElement--cd95a900af.md) object, scripts can access the [window](../web-api/Web-API-Window--0813be973f.md) object of the framed resource via the [contentWindow](../web-api/Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md) property. The [contentDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentDocument) property refers to the `document` inside the `<iframe>`, same as `contentWindow.document`.

From the inside of a frame, a script can get a reference to its parent window with [window.parent](https://developer.mozilla.org/en-US/docs/Web/API/window/parent).

Script access to a frame's content is subject to the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md).
Scripts cannot access most properties in other `window` objects if the script was loaded from a different origin, including scripts inside a frame accessing the frame's parent.
Cross-origin communication can be achieved using [Window.postMessage()](../web-api/Web-API-Window-postMessage--9e3b12bb0e.md).

#### Top navigation in cross-origin frames

Scripts running in a same-origin frame can access the [Window.top](https://developer.mozilla.org/en-US/docs/Web/API/Window/top) property and set [window.top.location](../web-api/Web-API-Window-location--ecdb89d87d.md) to redirect the top-level page to a new location.
This behavior is referred to as "top navigation".

A cross-origin frame is allowed to redirect the top-level page using `top` only if the frame has [sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/sticky%20activation).
If top navigation is blocked, browsers may either prompt for user permission to redirect or report the error in the developer console (or both).
This restriction by browsers is called _framebusting intervention_.
What this means is that a cross-origin frame can't immediately redirect the top-level page — the user must have previously interacted with the frame or granted permission to redirect.

A sandboxed frame blocks all top navigation unless the `sandbox` attribute values are set to [`allow-top-navigation`](#allow-top-navigation) or [`allow-top-navigation-by-user-activation`](#allow-top-navigation-by-user-activation).
Note that top-navigation permissions are inherited, so a nested frame can perform a top navigation only if its parent frames are also allowed to.

### Embedding PDFs

An `<iframe>` can display a PDF using the browser's built-in PDF viewer. Unlike [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md), it does not support child content as a fallback if the PDF cannot be displayed. Provide a link outside the `<iframe>` so users can open the PDF separately.

The [`sandbox`](#sandbox) attribute can prevent the built-in PDF viewer from loading, even with `allow-scripts` or `allow-downloads`. It is not a portable way to add restrictions to a native PDF preview. The browser's PDF viewer already sandboxes all executable content.

### Positioning and scaling

Being a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements), the `<iframe>` allows the position of the embedded document within its box to be adjusted using the [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) property.

> [!NOTE]
> The [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property has no effect on `<iframe>` elements.

### `error` and `load` event behavior

The `error` and `load` events fired on `<iframe>`s could be used to probe the URL space of the local network's HTTP servers. Therefore, as a security precaution user agents do not fire the [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) event on `<iframe>`s, and the [load](../web-api/Web-API-HTMLElement-load_event--984fb0bc41.md) event is always triggered even if the `<iframe>` content fails to load.

### Responsive `<iframe>` sizing

For security and privacy reasons, `<iframe>` elements do not by default expose any information to the parent document about the size of the content in the document they are embedding.

To enable responsive sizing of `<iframe>` elements based on their content, the [`<meta name="responsive-embedded-sizing">`](Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) tag can be included in an embedded document to opt it in to sharing its size information with the parent document. The [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property can then be set on the `<iframe>` to cause it to adopt the same horizontal or vertical size as the embedded document's actual content size. This ensures that `<iframe>` content fits seamlessly into its embedder, avoiding unnecessary scrollbars.

To resize the `<iframe>` dynamically as the embedded document changes layout size, you can call the [Window.requestResize()](../web-api/Web-API-Window-requestResize--cc00748f9d.md) method from the embedded document to make it report an updated size.

## Accessibility

People navigating with assistive technology such as a screen reader can use the [`title` attribute](Web-HTML-Reference-Global_attributes-title--47469b3d06.md) on an `<iframe>` to label its content. The title's value should concisely describe the embedded content:

```html
<iframe
  title="Wikipedia page for Avocados"
  src="https://en.wikipedia.org/wiki/Avocado"></iframe>
```

Without this title, they have to navigate into the `<iframe>` to determine what its embedded content is. This context shift can be confusing and time-consuming, especially for pages with multiple `<iframe>`s and/or if embeds contain interactive content like video or audio.

## Examples

### A basic \<iframe>

This example embeds the page at <https://example.org> in an iframe. This is a common use case of iframes: to embed content from another site. For example, the live sample itself, and the [try it](#try_it) example at the top, are both `<iframe>` embeds of content from another MDN site.

#### HTML

```html
<iframe
  src="https://example.org"
  title="iframe Example 1"
  width="400"
  height="300">
</iframe>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

### Embedding source code in an \<iframe>

This example directly renders source code in an iframe. This can be used as a technique to prevent script injection when displaying user-generated content, when combined with the `sandbox` attribute.

Note that when using `srcdoc`, any relative URLs in the embedded content will be resolved relative to the URL of the embedding page. If you want to use anchor links that point to places in the embedded content, you need to explicitly specify `about:srcdoc` as the base URL.

#### HTML

```html-nolint
<article>
  <footer>Nine minutes ago, <i>jc</i> wrote:</footer>
  <iframe
    sandbox
    srcdoc="<p>There are two ways to use the <code>iframe</code> element:</p>
<ol>
<li><a href=&quot;about:srcdoc#embed_another&quot;>To embed content from another page</a></li>
<li><a href=&quot;about:srcdoc#embed_user&quot;>To embed user-generated content</a></li>
</ol>
<h2 id=&quot;embed_another&quot;>Embedding content from another page</h2>
<p>Use the <code>src</code> attribute to specify the URL of the page to embed:</p>
<pre><code>&amp;lt;iframe src=&quot;https://example.org&quot;&amp;gt;&amp;lt;/iframe&amp;gt;</code></pre>
<h2 id=&quot;embed_user&quot;>Embedding user-generated content</h2>
<p>Use the <code>srcdoc</code> attribute to specify the content to embed. This post is already an example!</p>
"
    width="500"
    height="250"
></iframe>
</article>
```

Here's how to write escape sequences when using `srcdoc`:

- First, write the HTML out, escaping anything you would escape in a normal HTML document (such as `<`, `>`, `&`, etc.).
- `&lt;` and `<` represent the exact same character in the `srcdoc` attribute. Therefore, to make it an actual escape sequence in the HTML document, replace any ampersands (`&`) with `&amp;`. For example, `&lt;` becomes `&amp;lt;`, and `&amp;` becomes `&amp;amp;`.
- Replace any double quotes (`"`) with `&quot;` to prevent the `srcdoc` attribute from being prematurely terminated (if you use `'` instead, then you should replace `'` with `&apos;` instead). This step happens after the previous one, so `&quot;` generated in this step doesn't become `&amp;quot;`.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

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
        >, embedded content, interactive content, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tags are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>Any element that accepts embedded content.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md"><code>document</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md"><code>img</code></a>, <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>,
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLIFrameElement](../web-api/Web-API-HTMLIFrameElement--cd95a900af.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe)

## See also

- [CSP: frame-ancestors](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-frame-ancestor--e158d466e1.md)
- [Privacy, permissions, and information security](../web-privacy/Web-Privacy--0ba38ab3ea.md)
- [Local network access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
