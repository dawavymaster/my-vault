---
title: MDN — <a>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/a
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e0e69ed38bec5275390bc260fa08fd3945efa41557302b8a625f1f53304c7f8b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1005
---

# MDN — <a>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [Blob: type property](../web-api/Web-API-Blob-type--050c82230b.md) · [MathMLAnchorElement](../web-api/Web-API-MathMLAnchorElement--a5546238a4.md) · [Navigator: registerProtocolHandler() method](../web-api/Web-API-Navigator-registerProtocolHandler--60b549d6ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/a) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/a/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/element/a/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `mathml-element`
- browser-compat: `mathml.elements.a`

## Reference text

The **`<a>`** [MathML](Web-MathML--414559e9bd.md) element enables hyperlinks to be created inside MathML formulae, linking different parts to different locations.

MathML's `<a>` element is a container, which means you can create a link around any MathML content. For layout purposes, it behaves like an [mrow](Web-MathML-Reference-Element-mrow--4190c8b6e9.md) element.

If the `href` attribute is present, pressing the enter key while focused on the `<a>` element will activate it.

## Attributes

This element's attributes include the [global MathML attributes](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md) as well as the following attributes:

- `download`
  - : Causes the browser to treat the linked URL as a download. Can be used with or without a `filename` value:
    - Without a value, the browser will suggest a filename/extension, generated from various sources:
      - The [Content-Disposition](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) HTTP header
      - The final segment in the URL [path](../web-api/Web-API-URL-pathname--dde869973e.md)
      - The [media type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) (from the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header, the start of a [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md), or [Blob.type](../web-api/Web-API-Blob-type--050c82230b.md) for a [`blob:` URL](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md))

    - `filename`: defining a value suggests it as the filename. `/` and `\` characters are converted to underscores (`_`). Filesystems may forbid other characters in filenames, so browsers will adjust the suggested name if necessary. This adjustment happens when the download is triggered and is not observable via the [MathMLAnchorElement.download](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/download) property.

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
  - : Hints at the human language of the linked URL. No built-in functionality. Allowed values are the same as [the global HTML `lang` attribute](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md).

- `ping`
  - : A space-separated list of URLs. When the link is followed, the browser will send [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` to the URLs. Typically for tracking.

- `referrerpolicy`
  - : How much of the [referrer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) to send when following the link, and under what circumstances.
    - `no-referrer`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
    - `no-referrer-when-downgrade`: The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent to [origin](../glossary/Glossary-Origin--63ebd9f4a6.md)s without [TLS](../glossary/Glossary-TLS--e0a20952b0.md) ([HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)).
    - `origin`: The sent referrer will be limited to the origin of the referring page: its [scheme](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), [host](https://developer.mozilla.org/en-US/docs/Glossary/host), and [port](https://developer.mozilla.org/en-US/docs/Glossary/port).
    - `origin-when-cross-origin`: The referrer sent to other origins will be limited to the scheme, the host, and the port. Navigations on the same origin will still include the path.
    - `same-origin`: A referrer will be sent for [same origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin%20policy), but cross-origin requests will contain no referrer information.
    - `strict-origin`: Only send the origin of the document as the referrer when the protocol security level stays the same (HTTPS→HTTPS), but don't send it to a less secure destination (HTTPS→HTTP).
    - `strict-origin-when-cross-origin` (default): Send a full URL when performing a same-origin request, only send the origin when the protocol security level stays the same (HTTPS→HTTPS), and send no header to a less secure destination (HTTPS→HTTP).
    - `unsafe-url`: The referrer will include the origin _and_ the path (but not the [fragment](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hash), [password](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/password), or [username](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/username)). **This value is unsafe**, because it leaks origins and paths from TLS-protected resources to insecure origins.

- `rel`
  - : The relationship of the linked URL as space-separated link types. See the [`rel` HTML attribute](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) page for more information.

- `target`
  - : Where to display the linked URL, as the name for a _browsing context_ (a tab, window, or [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)). The following keywords have special meanings for where to load the URL:
    - `_self`: The current browsing context. (Default)
    - `_blank`: Usually a new tab, but users can configure browsers to open a new window instead.
    - `_parent`: The parent browsing context of the current one. If no parent, behaves as `_self`.
    - `_top`: The topmost browsing context. To be specific, this means the "highest" context that's an ancestor of the current one. If no ancestors, behaves as `_self`.

- `type`
  - : Hints at the linked URL's format with a [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type). No built-in functionality.

## Examples

### Basic usage

This example marks up the [Gamma function](https://en.wikipedia.org/wiki/Gamma_function) in MathML. It includes several MathML `<a>` elements to link individual parts of the formula to their respective sections on the Wiki page.

#### MathML

```html live-sample___mathml-a
<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"
  ><semantics
    ><mrow
      ><a href="https://en.wikipedia.org/wiki/Gamma_function"
        ><mrow
          ><mi mathvariant="normal">Γ</mi><mo stretchy="false">(</mo><mi>t</mi
          ><mo stretchy="false">)</mo></mrow
        ></a
      ><mo>=</mo
      ><a href="https://en.wikipedia.org/wiki/Gamma_function#Main_definition"
        ><mrow
          ><msubsup
            ><mo>∫</mo><mn>0</mn><mrow><mo>+</mo><mn>∞</mn></mrow></msubsup
          ><msup
            ><mi>x</mi><mrow><mi>t</mi><mo>−</mo><mn>1</mn></mrow></msup
          ><msup
            ><mi>e</mi><mrow><mo>−</mo><mi>x</mi></mrow></msup
          ><mi>d</mi><mi>x</mi></mrow
        ></a
      ><mo>=</mo
      ><a
        href="https://en.wikipedia.org/wiki/Gamma_function#Euler's_definition_as_an_infinite_product"
        ><mrow
          ><mfrac><mn>1</mn><mi>t</mi></mfrac
          ><munderover
            ><mo>∏</mo><mrow><mi>n</mi><mo>=</mo><mn>1</mn></mrow
            ><mn>∞</mn></munderover
          ><mfrac
            ><msup
              ><mrow
                ><mo>(</mo
                ><mrow
                  ><mn>1</mn><mo>+</mo><mfrac><mn>1</mn><mi>n</mi></mfrac></mrow
                ><mo>)</mo></mrow
              ><mi>t</mi></msup
            ><mrow
              ><mn>1</mn><mo>+</mo><mfrac><mi>t</mi><mi>n</mi></mfrac></mrow
            ></mfrac
          ></mrow
        ></a
      ><a href="https://en.wikipedia.org/wiki/Asymptotic_analysis#Definition"
        ><mo>∼</mo></a
      ><a href="https://en.wikipedia.org/wiki/Gamma_function#Stirling's_formula"
        ><mrow
          ><msqrt
            ><mfrac
              ><mrow><mn>2</mn><mi>π</mi></mrow
              ><mi>t</mi></mfrac
            ></msqrt
          ><msup
            ><mrow
              ><mo>(</mo><mfrac><mi>t</mi><mi>e</mi></mfrac
              ><mo>)</mo></mrow
            ><mi>t</mi></msup
          ></mrow
        ></a
      ></mrow
    ></semantics
  ></math
>
```

```css hidden live-sample___mathml-a
math {
  font-size: 4vw;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/a)

## Technical summary

<table class="properties">
  <tr>
    <th scope="row">
      <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md">Implicit ARIA role</a>
    </th>
    <td>
      <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md">
        <code>generic</code>
      </a>
    </td>
  </tr>
  <tr>
    <th scope="row">DOM interface</th>
    <td>[MathMLAnchorElement](../web-api/Web-API-MathMLAnchorElement--a5546238a4.md)</td>
  </tr>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/a)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/a)

## See also

- [MathMLAnchorElement](../web-api/Web-API-MathMLAnchorElement--a5546238a4.md)
