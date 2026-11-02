---
title: MDN — `<script>` HTML script element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4d49867dcaee69c89c238a4726df6ef5e466fc0c995cb8c8df3b1ba7fec6c09
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3200
---

# MDN — `<script>` HTML script element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Async scripts for asm.js](../games/Games-Techniques-Async_scripts--a419d6eb59.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Document: DOMContentLoaded event](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/script/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/script/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.script`

## Reference text

The **`<script>`** [HTML](Web-HTML--861c0fcac6.md) element is used to embed executable code or data; this is typically used to embed or refer to JavaScript code. The `<script>` element can also be used with other languages, such as [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)'s GLSL shader programming language and [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON).

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `async`
  - : For classic scripts, if the `async` attribute is present, then the classic script will be fetched in parallel to parsing and evaluated as soon as it is available.

    For [module scripts](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), if the `async` attribute is present then the scripts and all their dependencies will be fetched in parallel to parsing and evaluated as soon as they are available.

    > [!WARNING]
    > This attribute must not be used if the `src` attribute is absent (i.e., for inline scripts) for classic scripts, in this case it would have no effect.

    This attribute allows the elimination of **parser-blocking JavaScript** where the browser would have to load and evaluate scripts before continuing to parse. `defer` has a similar effect in this case.

    If the attribute is specified with the `defer` attribute, the element will act as if only the `async` attribute is specified.

    This is a boolean attribute: the presence of a boolean attribute on an element represents the true value, and the absence of the attribute represents the false value.

    See [Browser compatibility](#browser_compatibility) for notes on browser support. See also [Async scripts for asm.js](../games/Games-Techniques-Async_scripts--a419d6eb59.md).

- `attributionsrc` *[deprecated]* [Upstream template: non-standard_inline]
  - : Specifies that you want the browser to send an [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header along with the script resource request. On the server-side this is used to trigger sending an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) or [Attribution-Reporting-Register-Trigger](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Trigger) header in the response, to register a JavaScript-based [attribution source](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_sources#javascript-based_event_sources) or [attribution trigger](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_triggers#javascript-based_attribution_triggers), respectively. Which response header should be sent back depends on the value of the `Attribution-Reporting-Eligible` header that triggered the registration.

    > [!NOTE]
    > Alternatively, JavaScript-based attribution sources or triggers can be registered by sending a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) request containing the `attributionReporting` option (either set directly on the `fetch()` call or on a [Request](../web-api/Web-API-Request--770242b0f7.md) object passed into the `fetch()` call), or by sending an [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) with [setAttributionReporting()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setAttributionReporting) invoked on the request object.

    There are two versions of this attribute that you can set:
    - Boolean, i.e., just the `attributionsrc` name. This specifies that you want the [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header sent to the same server as the `src` attribute points to. This is fine when you are handling the attribution source or trigger registration on the same server. When registering an attribution trigger this property is optional, and an empty string value will be used if it is omitted.
    - Value containing one or more URLs, for example:

      ```html
      [Embedded interactive content — see upstream page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)
      ```

      This is useful in cases where the requested resource is not on a server you control, or you just want to handle registering the attribution source on a different server. In this case, you can specify one or more URLs as the value of `attributionsrc`. When the resource request occurs the [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header will be sent to the URL(s) specified in `attributionSrc` in addition to the resource origin. These URLs can then respond with an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) or [Attribution-Reporting-Register-Trigger](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Trigger) header as appropriate to complete registration.

      > [!NOTE]
      > Specifying multiple URLs means that multiple attribution sources can be registered on the same feature. You might for example have different campaigns that you are trying to measure the success of, which involve generating different reports on different data.

    See the [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) for more details.

- `blocking`
  - : This attribute explicitly indicates that certain operations should be blocked until the script has executed. The operations that are to be blocked must be a space-separated list of blocking tokens. Currently there is only one token:
    - `render`: The rendering of content on the screen is blocked.

    > [!NOTE]
    > Only `script` elements in the document's `<head>` can possibly block rendering. Scripts are not render-blocking by default; if a `script` element does not include `type="module"`, `async`, or `defer`, then it blocks _parsing_, not _rendering_. If such a `script` element is added dynamically via script, you must set `blocking = "render"` for it to block rendering.

- [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
  - : Normal `script` elements pass minimal information to the [window.onerror](../web-api/Web-API-Window-error_event--178b7d1c10.md) for scripts which do not pass the standard [CORS](../glossary/Glossary-CORS--da176def7b.md) checks. To allow error logging for sites which use a separate domain for static media, use this attribute. See [CORS settings attributes](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for a more descriptive explanation of its valid arguments.
- `defer`
  - : This Boolean attribute is set to indicate to a browser that the script is meant to be executed after the document has been parsed, but before firing [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event.

    Scripts with the `defer` attribute will prevent the `DOMContentLoaded` event from firing until the script has loaded and finished evaluating.

    > [!WARNING]
    > This attribute must not be used if the `src` attribute is absent (i.e., for inline scripts), in this case it would have no effect.
    >
    > The `defer` attribute has no effect on [module scripts](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) — they defer by default.

    Scripts with the `defer` attribute will execute in the order in which they appear in the document.

    This attribute allows the elimination of **parser-blocking JavaScript** where the browser would have to load and evaluate scripts before continuing to parse. `async` has a similar effect in this case.

    If the attribute is specified with the `async` attribute, the element will act as if only the `async` attribute is specified.

- [`fetchpriority`](Web-HTML-Reference-Attributes-fetchpriority--bb3ed88f8c.md)
  - : Provides a hint of the relative priority to use when fetching an external script. Allowed values:
    - `high`
      - : Fetch the external script at a high priority relative to other external scripts.
    - `low`
      - : Fetch the external script at a low priority relative to other external scripts.
    - `auto`
      - : Don't set a preference for the fetch priority.
        This is the default.
        It is used if no value or an invalid value is set.
- [`integrity`](Web-HTML-Reference-Attributes-integrity--5fb68f4b0c.md)
  - : This attribute contains one or more [hashes](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the script. It is used to ensure that the content of the script is what the developer expects it to be, and has not been replaced with a malicious script in a [supply chain attack](../web-security/Web-Security-Attacks-Supply_chain_attacks--a4d837a183.md). The attribute must not be specified when the `src` attribute is absent. See also [Subresource Integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md).
- `nomodule`
  - : This Boolean attribute is set to indicate that the script should not be executed in browsers that support [ES modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) — in effect, this can be used to serve fallback scripts to older browsers that do not support modular JavaScript code.
- `nonce`
  - : A cryptographic [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) (number used once) to allow scripts in a [script-src Content-Security-Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md). The server must generate a unique nonce value each time it transmits a policy. It is critical to provide a nonce that cannot be guessed as bypassing a resource's policy is otherwise trivial.
- `referrerpolicy`
  - : Indicates which [referrer](../web-api/Web-API-Document-referrer--67570b8b30.md) to send when fetching the script, or resources fetched by the script:
    - `no-referrer`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent to [origin](../glossary/Glossary-Origin--63ebd9f4a6.md)s without [TLS](../glossary/Glossary-TLS--e0a20952b0.md) ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)).
    - `origin`: The sent referrer will be limited to the origin of the referring page: its [scheme](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), [host](https://developer.mozilla.org/en-US/docs/Glossary/host), and [port](https://developer.mozilla.org/en-US/docs/Glossary/port).
    - `origin-when-cross-origin`: The referrer sent to other origins will be limited to the scheme, the host, and the port. Navigations on the same origin will still include the path.
    - `same-origin`: A referrer will be sent for [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy), but cross-origin requests will contain no referrer information.
    - `strict-origin`: Only send the origin of the document as the referrer when the protocol security level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination (HTTPS→HTTP).
    - `strict-origin-when-cross-origin` (default): Send a full URL when performing a same-origin request, only send the origin when the protocol security level stays the same (HTTPS→HTTPS), and send no header to a less secure destination (HTTPS→HTTP).
    - `unsafe-url`: The referrer will include the origin _and_ the path (but not the [fragment](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/hash), [password](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/password), or [username](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/username)). **This value is unsafe**, because it leaks origins and paths from TLS-protected resources to insecure origins.

    > [!NOTE]
    > An empty string value (`""`) is both the default value, and a fallback value if `referrerpolicy` is not supported. If `referrerpolicy` is not explicitly specified on the `<script>` element, it will adopt a higher-level referrer policy, i.e., one set on the whole document or domain. If a higher-level policy is not available, the empty string is treated as being equivalent to `strict-origin-when-cross-origin`.

- `src`
  - : This attribute specifies the URI of an external script; this can be used as an alternative to embedding a script directly within a document.
- [`type`](Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md)
  - : This attribute indicates the type of script represented.
    The value of this attribute will be one of the following:
    - **Attribute is not set (default), an empty string, or a JavaScript MIME type**
      - : Indicates that the script is a "classic script", containing JavaScript code.
        Authors are encouraged to omit the attribute if the script refers to JavaScript code rather than specify a MIME type.
        JavaScript MIME types are [listed in the IANA media types specification](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
    - [`importmap`](Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md)
      - : This value indicates that the body of the element contains an import map.
        The import map is a JSON object that developers can use to control how the browser resolves module specifiers when importing [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md).
    - `module`
      - : This value causes the code to be treated as a JavaScript module.
        The processing of the script contents is deferred.
        The `charset` and `defer` attributes have no effect.
        For information on using `module`, see our [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) guide.
        Unlike classic scripts, module scripts require the use of the CORS protocol for cross-origin fetching.
    - [`speculationrules`](Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) *[experimental]*
      - : This value indicates that the body of the element contains speculation rules.
        Speculation rules take the form of a JSON object that determine what resources should be prefetched or prerendered by the browser. This is part of the [Speculation Rules API](https://developer.mozilla.org/en-US/docs/Web/API/Speculation%20Rules%20API).
    - **Any other value**
      - : The embedded content is treated as a data block, and won't be processed by the browser.
        Developers must use a valid MIME type that is not a JavaScript MIME type to denote data blocks.
        All of the other attributes will be ignored, including the `src` attribute.

### Deprecated attributes

- `charset` *[deprecated]*
  - : If present, its value must be an [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) case-insensitive match for `utf-8`. It's unnecessary to specify the `charset` attribute, because documents must use UTF-8, and the `script` element inherits its character encoding from the document.
- `language` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Like the `type` attribute, this attribute identifies the scripting language in use. Unlike the `type` attribute, however, this attribute's possible values were never standardized. The `type` attribute should be used instead.

## Notes

Scripts without [`async`](#async), [`defer`](#defer) or `type="module"` attributes, as well as inline scripts without the `type="module"` attribute, are fetched and executed immediately before the browser continues to parse the page.

The script should be served with the `text/javascript` MIME type, but browsers are lenient and only block them if the script is served with an image type (`image/*`), a video type (`video/*`), an audio type (`audio/*`), or `text/csv`.
If the script is blocked, an [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) event is sent to the element; otherwise, a [load](../web-api/Web-API-HTMLElement-load_event--984fb0bc41.md) event is sent.

## Examples

### Basic usage

This example shows how to import (an external) script using the `<script>` element:

```html
<script src="javascript.js"></script>
```

The following example shows how to put (an inline) script inside the `<script>` element:

```html
<script>
  alert("Hello World!");
</script>
```

### async and defer

Scripts loaded using the `async` attribute will download the script without blocking the page while the script is being fetched.
However, once the download is complete, the script will execute, which blocks the page from rendering. This means that the rest of the content on the web page is prevented from being processed and displayed to the user until the script finishes executing.
You get no guarantee that scripts will run in any specific order.
It is best to use `async` when the scripts in the page run independently from each other and depend on no other script on the page.

Scripts loaded with the `defer` attribute will load in the order they appear on the page.
They won't run until the page content has all loaded, which is useful if your scripts depend on the DOM being in place (e.g., they modify one or more elements on the page).

Here is a visual representation of the different script loading methods and what that means for your page:

[Source image: How the three script loading method work: default has parsing blocked while JavaScript is fetched and executed. With async, the parsing pauses for execution only. With defer, parsing isn't paused, but execution on happens after everything is else is parsed.](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/async-defer.jpg)

_This image is from the [HTML spec](https://html.spec.whatwg.org/images/asyncdefer.svg), copied and cropped to a reduced version, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license terms._

For example, if you have the following script elements:

```html
<script async src="js/vendor/jquery.js"></script>
<script async src="js/script2.js"></script>
<script async src="js/script3.js"></script>
```

You can't rely on the order the scripts will load in.
`jquery.js` may load before or after `script2.js` and `script3.js` and if this is the case, any functions in those scripts depending on `jquery` will produce an error because `jquery` will not be defined at the time the script runs.

`async` should be used when you have a bunch of background scripts to load in, and you just want to get them in place as soon as possible.
For example, maybe you have some game data files to load, which will be needed when the game actually begins, but for now you just want to get on with showing the game intro, titles, and lobby, without them being blocked by script loading.

Scripts loaded using the `defer` attribute (see below) will run in the order they appear in the page and execute them as soon as the script and content are downloaded:

```html
<script defer src="js/vendor/jquery.js"></script>
<script defer src="js/script2.js"></script>
<script defer src="js/script3.js"></script>
```

In the second example, we can be sure that `jquery.js` will load before `script2.js` and `script3.js` and that `script2.js` will load before `script3.js`.
They won't run until the page content has all loaded, which is useful if your scripts depend on the DOM being in place (e.g., they modify one or more elements on the page).

To summarize:

- `async` and `defer` both instruct the browser to download the script(s) in a separate thread, while the rest of the page (the DOM, etc.) is downloading, so the page loading is not blocked during the fetch process.
- scripts with an `async` attribute will execute as soon as the download is complete.
  This blocks the page and does not guarantee any specific execution order.
- scripts with a `defer` attribute will load in the order they are in and will only execute once everything has finished loading.
- If your scripts should be run immediately and they don't have any dependencies, then use `async`.
- If your scripts need to wait for parsing and depend on other scripts and/or the DOM being in place, load them using `defer` and put their corresponding `<script>` elements in the order you want the browser to execute them.

### Module fallback

Browsers that support the `module` value for the [`type`](Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md) attribute ignore any script with a `nomodule` attribute. That enables you to use module scripts while providing `nomodule`-marked fallback scripts for non-supporting browsers.

```html
<script type="module" src="main.js"></script>
<script nomodule src="fallback.js"></script>
```

### Importing modules with importmap

When importing modules in scripts, if you don't use the [`type=importmap`](Web-HTML-Reference-Elements-script-type-importmap--2aed43c83e.md) feature, then each module must be imported using a module specifier that is either an absolute or relative URL.
In the example below, the first module specifier is an absolute URL, while the second (`"./shapes/square.js"`) resolves relative to the base URL of the document.

```js
import { name as circleName } from "https://example.com/shapes/circle.js";
import { name as squareName, draw } from "./shapes/square.js";
```

An import map allows you to provide a mapping that, if matched, can replace the text in the module specifier.
The import map below defines keys `circle` and `square` that can be used as aliases for the module specifiers shown above.

```html
<script type="importmap">
  {
    "imports": {
      "circle": "https://example.com/shapes/circle.js",
      "square": "./shapes/square.js"
    }
  }
</script>
```

This allows us to import modules using names in the module specifier (rather than absolute or relative URLs).

```js
import { name as circleName } from "circle";
import { name as squareName, draw } from "square";
```

For more examples of what you can do with import maps, see the [Importing modules using import maps](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) section in the JavaScript modules guide.

### Embedding data in HTML

You can also use the `<script>` element to embed data in HTML with server-side rendering by specifying a valid non-JavaScript MIME type in the `type` attribute.

```html
<!-- Generated by the server -->
<script id="data" type="application/json">
  {
    "userId": 1234,
    "userName": "Maria Cruz",
    "memberSince": "2000-01-01T00:00:00.000Z"
  }
</script>

<!-- Static -->
<script>
  const userInfo = JSON.parse(document.getElementById("data").text);
  console.log("User information: %o", userInfo);
</script>
```

### Blocking rendering till a script is fetched and executed

You can include `render` token inside a `blocking` attribute;
the rendering of the page will be blocked till the script is fetched and executed. In the example below, we block rendering on an async script,
so that the script doesn't block parsing but is guaranteed to be evaluated before rendering starts.

```html
<script blocking="render" async src="async-script.js"></script>
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Metadata content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>Dynamic script such as <code>text/javascript</code>.</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">metadata content</a>,
        or any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLScriptElement](../web-api/Web-API-HTMLScriptElement--17974507d7.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)

## See also

- [document.currentScript](https://developer.mozilla.org/en-US/docs/Web/API/document/currentScript)
- [Flavio Copes' article on loading JavaScript efficiently and explaining the differences between `async` and `defer`](https://thevalleyofcode.com/javascript-async-defer/)
- [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) guide
