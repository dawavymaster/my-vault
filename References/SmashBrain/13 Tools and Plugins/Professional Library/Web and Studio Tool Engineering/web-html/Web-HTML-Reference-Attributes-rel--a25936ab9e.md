---
title: MDN — `rel` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 199bc22b8e3c0184aa1dbb6b458c023a2d25c21490bf05493821c3beb6090bfa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3075
---

# MDN — `rel` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [Window: opener property](../web-api/Web-API-Window-opener--18af04cafb.md) · [`cursor` CSS property](../web-css/Web-CSS-Reference-Properties-cursor--b04630c553.md) · [`crossorigin` HTML attribute](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.link.rel', 'html.elements.a.rel', 'html.elements.area.rel', 'html.elements.form.rel']`

## Reference text

The **`rel`** attribute defines the relationship between a linked resource and the current document. Valid on [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), and [form](Web-HTML-Reference-Elements-form--e617bd7006.md), the supported values depend on the element on which the attribute is found.

The type of relationships is given by the value of the `rel` attribute, which, if present, must have a value that is an unordered set of unique space-separated keywords. Differently from a `class` name, which does not express semantics, the `rel` attribute must express tokens that are semantically valid for both machines and humans. The current registries for the possible values of the `rel` attribute are the [IANA link relation registry](https://www.iana.org/assignments/link-relations), the [HTML Living Standard](https://html.spec.whatwg.org/multipage/links.html#linkTypes), and the freely-editable [existing-rel-values page](https://microformats.org/wiki/existing-rel-values) in the microformats wiki, [as suggested](https://html.spec.whatwg.org/multipage/links.html#other-link-types) by the Living Standard. If a `rel` attribute not present in one of the three sources above is used some HTML validators (such as the [W3C Markup Validation Service](https://validator.w3.org/)) will generate a warning.

The following table lists some of the most important existing keywords. Every keyword within a space-separated value should be unique within that value.

| `rel` value                                                                                      | Description                                                                                                                                                                                                                                                                                        | [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) | [a](Web-HTML-Reference-Elements-a--07936cb586.md) and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) | [form](Web-HTML-Reference-Elements-form--e617bd7006.md) |
| ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | ------------------------------------------------ | ----------------------- |
| [`alternate`](#alternate)                                                                        | Alternate representations of the current document.                                                                                                                                                                                                                                                 | Link                    | Link                                             | Not allowed             |
| [`author`](#author)                                                                              | Author of the current document or article.                                                                                                                                                                                                                                                         | Link                    | Link                                             | Not allowed             |
| [`bookmark`](#bookmark)                                                                          | Permalink for the nearest ancestor section.                                                                                                                                                                                                                                                        | Not allowed             | Link                                             | Not allowed             |
| [`canonical`](#canonical)                                                                        | Preferred URL for the current document.                                                                                                                                                                                                                                                            | Link                    | Not allowed                                      | Not allowed             |
| [`compression-dictionary`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/compression-dictionary) | Link to a [compression dictionary](https://developer.mozilla.org/en-US/docs/Glossary/Compression%20dictionary%20transport) that can be used to compress future downloads for resources on this site.                                                                                                                                     | Link                    | Not allowed                                      | Not allowed             |
| [`dns-prefetch`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/dns-prefetch)                     | Tells the browser to preemptively perform DNS resolution for the target resource's origin.                                                                                                                                                                                                         | External Resource       | Not allowed                                      | Not allowed             |
| [`external`](#external)                                                                          | The referenced document is not part of the same site as the current document.                                                                                                                                                                                                                      | Not allowed             | Annotation                                       | Annotation              |
| [`expect`](#expect)                                                                              | When used with [`blocking="render"`](Web-HTML-Reference-Elements-link--3d96bb0983.md), allows the page to be [render-blocked](https://developer.mozilla.org/en-US/docs/Glossary/Render_blocking) until the essential parts of the document are parsed so it will render consistently.                                     | Link                    | Not allowed                                      | Not allowed             |
| [`help`](#help)                                                                                  | Link to context-sensitive help.                                                                                                                                                                                                                                                                    | Link                    | Link                                             | Link                    |
| [`icon`](#icon)                                                                                  | An icon representing the current document.                                                                                                                                                                                                                                                         | External Resource       | Not allowed                                      | Not allowed             |
| [`license`](#license)                                                                            | Indicates that the main content of the current document is covered by the copyright license described by the referenced document.                                                                                                                                                                  | Link                    | Link                                             | Link                    |
| [`manifest`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/manifest)                             | Web app manifest.                                                                                                                                                                                                                                                                                  | Link                    | Not allowed                                      | Not allowed             |
| [`me`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/me)                                         | Indicates that the current document represents the person who owns the linked content.                                                                                                                                                                                                             | Link                    | Link                                             | Not allowed             |
| [`modulepreload`](Web-HTML-Reference-Attributes-rel-modulepreload--64702adf22.md)                   | Tells to browser to preemptively fetch the script and store it in the document's module map for later evaluation. Optionally, the module's dependencies can be fetched as well.                                                                                                                    | External Resource       | Not allowed                                      | Not allowed             |
| [`next`](#next)                                                                                  | Indicates that the current document is a part of a series and that the next document in the series is the referenced document.                                                                                                                                                                     | Link                    | Link                                             | Link                    |
| [`nofollow`](#nofollow)                                                                          | Indicates that the current document's original author or publisher does not endorse the referenced document.                                                                                                                                                                                       | Not allowed             | Annotation                                       | Annotation              |
| [`noopener`](Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md)                             | Creates a top-level browsing context that is not an auxiliary browsing context if the hyperlink would create either of those, to begin with (i.e., has an appropriate `target` attribute value).                                                                                                   | Not allowed             | Annotation                                       | Annotation              |
| [`noreferrer`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/noreferrer)                         | No `Referer` header will be included. Additionally, has the same effect as `noopener`.                                                                                                                                                                                                             | Not allowed             | Annotation                                       | Annotation              |
| [`opener`](#opener)                                                                              | Creates an auxiliary browsing context if the hyperlink would otherwise create a top-level browsing context that is not an auxiliary browsing context (i.e., has `"_blank"` as `target` attribute value).                                                                                           | Not allowed             | Annotation                                       | Annotation              |
| [`pingback`](#pingback)                                                                          | Gives the address of the pingback server that handles pingbacks to the current document.                                                                                                                                                                                                           | External Resource       | Not allowed                                      | Not allowed             |
| [`preconnect`](Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md)                         | Specifies that the user agent should preemptively connect to the target resource's origin.                                                                                                                                                                                                         | External Resource       | Not allowed                                      | Not allowed             |
| [`prefetch`](Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md)                             | Specifies that the user agent should preemptively fetch and cache the target resource as it is likely to be required for a followup navigation.                                                                                                                                                    | External Resource       | Not allowed                                      | Not allowed             |
| [`preload`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md)                               | Specifies that the user agent must preemptively fetch and cache the target resource for current navigation according to the potential destination given by the [`as`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute (and the priority associated with the corresponding destination). | External Resource       | Not allowed                                      | Not allowed             |
| [`prerender`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/prerender) *[deprecated]*     | Specifies that the user agent should preemptively fetch the target resource and process it in a way that helps deliver a faster response in the future. This feature is superseded by the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md).                                      | External Resource       | Not allowed                                      | Not allowed             |
| [`prev`](#prev)                                                                                  | Indicates that the current document is a part of a series and that the previous document in the series is the referenced document.                                                                                                                                                                 | Link                    | Link                                             | Link                    |
| [`privacy-policy`](#privacy-policy)                                                              | Gives a link to information about the data collection and usage practices that apply to the current document.                                                                                                                                                                                      | Link                    | Link                                             | Not allowed             |
| [`search`](#search)                                                                              | Gives a link to a resource that can be used to search through the current document and its related pages.                                                                                                                                                                                          | Link                    | Link                                             | Link                    |
| [`stylesheet`](#stylesheet)                                                                      | Imports a style sheet.                                                                                                                                                                                                                                                                             | External Resource       | Not allowed                                      | Not allowed             |
| [`tag`](#tag)                                                                                    | Gives a tag (identified by the given address) that applies to the current document.                                                                                                                                                                                                                | Not allowed             | Link                                             | Not allowed             |
| [`terms-of-service`](#terms-of-service)                                                          | Link to the agreement, or terms of service, between the document's provider and users who wish to use the document.                                                                                                                                                                                | Link                    | Link                                             | Not allowed             |

The `rel` attribute is relevant to the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), and [form](Web-HTML-Reference-Elements-form--e617bd7006.md) elements, but some values only relevant to a subset of those elements. Like all HTML keyword attribute values, these values are case-insensitive.

The `rel` attribute has no default value. If the attribute is omitted or if none of the values in the attribute are supported, then the document has no particular relationship with the destination resource other than there being a hyperlink between the two. In this case, on [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) and [form](Web-HTML-Reference-Elements-form--e617bd7006.md), if the `rel` attribute is absent, has no keywords, or if not one or more of the space-separated keywords above, then the element does not create any links. [a](Web-HTML-Reference-Elements-a--07936cb586.md) and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) will still create links, but without a defined relationship.

## Value

- `alternate`
  - : Indicates an alternate representation of the current document. Valid for [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), the meaning depends on the values of the other attributes.
    - With the [`stylesheet`](#stylesheet) keyword on a `<link>`, it creates an [alternate stylesheet](Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md).

      ```html
      <!-- a persistent style sheet -->
      <link rel="stylesheet" href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/default.css" />
      <!-- alternate style sheets -->
      <link
        rel="alternate stylesheet"
        href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/highcontrast.css"
        title="High contrast" />
      ```

    - With an [`hreflang`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute that differs from the document language, it indicates a translation.
    - With the [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute value of `"application/rss+xml"` or `"application/atom+xml"`, it creates a hyperlink referencing a syndication feed.

      ```html
      <link
        rel="alternate"
        type="application/atom+xml"
        href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/posts.xml"
        title="Blog" />
      ```

    - Otherwise, it creates a hyperlink referencing an alternate representation of the current document, whose nature is given by the [`hreflang`](Web-HTML-Reference-Elements-link--3d96bb0983.md) and [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attributes.
      - If `hreflang` is given alongside `alternate`, and the value of `hreflang` is different from the current document's language, it indicates that the referenced document is a translation.
      - If `type` is given alongside `alternate`, it indicates that the referenced document is an alternative format (such as a PDF).
      - The `hreflang` and `type` attributes may both be given alongside `alternate`.

      ```html
      <link
        rel="alternate"
        href="https://developer.mozilla.org/fr/html/print"
        hreflang="fr"
        type="text/html"
        media="print"
        title="French HTML (for printing)" />
      <link
        rel="alternate"
        href="https://developer.mozilla.org/fr/pdf"
        hreflang="fr"
        type="application/pdf"
        title="French PDF" />
      ```

- `author`
  - : Indicates the referenced document provides further information about the author of the current document or article. Relevant for [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements.

    With [a](Web-HTML-Reference-Elements-a--07936cb586.md) and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), it indicates the linked document (or `mailto:`) provides information about the author of the nearest [article](Web-HTML-Reference-Elements-article--4ec738c942.md) ancestor if there is one, otherwise the entire document.

    With [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), it represents the author of the entire document.

    > [!NOTE]
    > For historical reasons, the obsolete attribute value `rev="made"` is treated as `rel="author"`.

- `bookmark`
  - : Relevant as the `rel` attribute value for the [a](Web-HTML-Reference-Elements-a--07936cb586.md) and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements. Gives a permalink for the nearest ancestor [article](Web-HTML-Reference-Elements-article--4ec738c942.md) element, if there is one. If there is no ancestor `<article>` element, gives a permalink for the section the linking element is most closely associated with.
- `canonical`
  - : Valid for [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), it defines the preferred URL for the current document, which helps search engines reduce duplicate content.
- `compression-dictionary` *[experimental]*
  - : Valid for [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), it defines a [compression dictionary](https://developer.mozilla.org/en-US/docs/Glossary/Compression%20dictionary%20transport) that can be used to compress future downloads for resources on this site so the download sizes of those resources are smaller than standard compression.
- `dns-prefetch`
  - : Relevant for the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element both in the [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md) and [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md), it tells the browser to preemptively perform DNS resolution for the target resource's origin. Useful for resources the user will likely need, it helps reduce latency and thereby improves performance when the user does access the resources as the browser preemptively performed DNS resolution for the origin of the specified resource. See [dns-prefetch](../web-performance/Web-Performance-Guides-dns-prefetch--803244afc9.md) described in [resource hints](https://w3c.github.io/resource-hints/).
- `external`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), it indicates the referenced document is not part of the current site. This can be used with attribute selectors to style external links in a way that indicates to the user that they will be leaving the current site.
- `expect`
  - : Allows the page to be [render-blocked](https://developer.mozilla.org/en-US/docs/Glossary/Render_blocking) until the essential parts of the document are parsed so it will render consistently. Note that render-blocking occurs only when supplemented with the [`blocking="render"`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute.

    > [!NOTE]
    > See [Stabilizing page state to make cross-document transitions consistent](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) for more information on its use.

- `help`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), the `help` keyword indicates that the linked to content provides context-sensitive help, providing information for the parent of the element defining the hyperlink, and its children. When used within `<link>`, the help is for the whole document. When included with [a](Web-HTML-Reference-Elements-a--07936cb586.md) and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) and supported, the default [cursor](../web-css/Web-CSS-Reference-Properties-cursor--b04630c553.md) will be `help` instead of `pointer`.
- `icon`
  - : Valid with [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), the linked resource represents the icon, a resource for representing the page in the user interface, for the current document.

    The most common use for the `icon` value is the favicon:

    ```html
    <link rel="icon" href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/favicon.ico" />
    ```

    If there are multiple `<link rel="icon">`s, the browser uses their [`media`](Web-HTML-Reference-Elements-link--3d96bb0983.md), [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md), and [`sizes`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attributes to select the most appropriate icon. If several icons are equally appropriate, the last one is used. If the most appropriate icon is later found to be inappropriate, for example because it uses an unsupported format, the browser proceeds to the next-most appropriate, and so on.

    > [!NOTE]
    > The [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute is not supported for `rel="icon"` in Chromium-based browsers. See the [open Chromium issue](https://crbug.com/1121645).

    > [!NOTE]
    > Apple's iOS does not use this link type, nor the [`sizes`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute, like others mobile browsers do, to select a webpage icon for Web Clip or a start-up placeholder.
    > Instead it uses the non-standard [`apple-touch-icon`](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html#//apple_ref/doc/uid/TP40002051-CH3-SW4) and [`apple-touch-startup-image`](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html#//apple_ref/doc/uid/TP40002051-CH3-SW6) respectively.

    > [!NOTE]
    > The `shortcut` link type is often seen before `icon`, but this link type is non-conforming, ignored and **web authors must not use it anymore**.

- `license`
  - : Valid on the [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) elements, the `license` value indicates that the hyperlink leads to a document describing the licensing information; that the main content of the current document is covered by the copyright license described by the referenced document. If not inside the [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) element, the standard doesn't distinguish between a hyperlink applying to a specific part of the document or to the document as a whole. Only the data on the page can indicate this.

    ```html
    <link rel="license" href="#license" />
    ```

    > [!NOTE]
    > Although recognized, the synonym `copyright` is incorrect and must be avoided.

- `manifest`
  - : [Web app manifest](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md). Requires the use of the CORS protocol for cross-origin fetching.
- `modulepreload`
  - : Useful for improved performance, and relevant to the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) anywhere in the document, setting `rel="modulepreload"` tells the browser to preemptively fetch the script (and dependencies) and store it in the document's module map for later evaluation. `modulepreload` links can ensure network fetching is done with the module ready (but not evaluated) in the module map before it is necessarily needed. See also [`modulepreload`](Web-HTML-Reference-Attributes-rel-modulepreload--64702adf22.md).
- `next`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), the `next` values indicates that the current document is a part of a series, and that the next document in the series is the referenced document. When included in a `<link>`, browsers may assume that document will be fetched next, and treat it as a resource hint.
- `nofollow`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), the `nofollow` keyword tells search engine spiders to ignore the link relationship. The nofollow relationship may indicate the current document's owner does not endorse the referenced document. It is often included by Search Engine Optimizers pretending their link farms are not spam pages.
- `noopener`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), creates a top-level browsing context that is not an auxiliary browsing context if the hyperlink would create either of those to begin with (i.e., has an appropriate `target` attribute value). In other words, it makes the link behave as if [`window.opener`](../web-api/Web-API-Window-opener--18af04cafb.md) were null and `target="_parent"` were set.

    This is the opposite of [`opener`](#opener).

- `noreferrer`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), including this value makes the referrer unknown (no `Referer` header will be included), and creates a top-level browsing context as if `noopener` were also set.
- `opener`
  - : Creates an auxiliary browsing context if the hyperlink would otherwise create a top-level browsing context that is not an auxiliary browsing context (i.e., has `"_blank"` as `target` attribute value). Effectively, the opposite of [noopener](#noopener).
- `pingback`
  - : Gives the address of the pingback server that handles pingbacks to the current document. See the [Pingback specification](https://www.hixie.ch/specs/pingback/pingback).
- `preconnect`
  - : Provides a hint to the browser suggesting that it open a connection to the linked website in advance, without disclosing any private information or downloading any content, so that when the link is followed the linked content can be fetched more quickly.
- `prefetch`
  - : Specifies that the user agent should preemptively fetch and cache the target resource as it is likely to be required for a followup navigation.
    See [prefetch](../glossary/Glossary-Prefetch--4c7ac8b4d3.md) for more information.
- `preload`
  - : Specifies that the user agent must preemptively fetch and cache the target resource for current navigation according to the potential destination given by the [`as`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute (and the priority associated with the corresponding destination). See the page for the [`preload`](Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) value.
- `prerender` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Specifies that the user agent should preemptively fetch the target resource and process it in a way that helps deliver a faster response in the future, for example by fetching its subresources or performing some rendering. This feature is superseded by the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md).
- `prev`
  - : Similar to the [`next`](#next) keyword, relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), the `prev` values indicates that the current document is a part of a series, and that the link references a previous document in the series is the referenced document.

    Note: The synonym `previous` is incorrect and should not be used.

- `privacy-policy`
  - : Valid for [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), and [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) elements, the `privacy-policy` value indicates that the referenced document is the Privacy Policy which describes the data collection and usage practices of the current document.

- `search`
  - : Relevant to [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements, the `search` keywords indicates that the hyperlink references a document whose interface is specially designed for searching in the current document, site, and related resources, providing a link to a resource that can be used to search.

    If the [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute is set to `application/opensearchdescription+xml` the resource is an [OpenSearch](../web-xml/Web-XML-Guides-OpenSearch--da77479084.md) plugin that can be easily added to the interface of Firefox.

- `stylesheet`
  - : Valid for the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element, it imports an external resource to be used as a stylesheet. The [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute is not needed if it's a `text/css` stylesheet, as that is the default value. If it's not a stylesheet of type `text/css` it is best to declare the type.

    While this attribute defines the link as being a stylesheet, the interaction with other attributes and other key terms within the rel value impact whether the stylesheet is downloaded and/or used.

    When used with the [`alternate`](#alternate) keyword, it defines an alternative style sheet. In this case, include a non-empty [`title`](Web-HTML-Reference-Elements-link--3d96bb0983.md).

    The external stylesheet will not be used or even downloaded if the media does not match the value of the [`media`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute.

    Requires the use of the CORS protocol for cross-origin fetching.

- `tag`
  - : Valid for the [a](Web-HTML-Reference-Elements-a--07936cb586.md), and [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements, it gives a tag (identified by the given address) that applies to the current document. The tag value denotes that the link refers to a document describing a tag applying to the document on which it is located. This link type is not meant for tags within a tag cloud, as those tags apply to a group of pages, whereas the `tag` value of the `rel` attribute is for a single document.

- `terms-of-service`
  - : Valid for [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), and [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) elements, the `terms-of-service` value indicates that the referenced document is the Terms of Service that describes the agreements between the current document's provider and users who wish to use the document provided.

### Non-standard values

- [`apple-touch-icon`](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html#//apple_ref/doc/uid/TP40002051-CH3-SW4)
  - : Specifies the icon for a web application on an iOS device.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel)

## See also

- [HTMLLinkElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/relList)
- [HTMLAnchorElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/relList)
- [HTMLAreaElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/relList)
