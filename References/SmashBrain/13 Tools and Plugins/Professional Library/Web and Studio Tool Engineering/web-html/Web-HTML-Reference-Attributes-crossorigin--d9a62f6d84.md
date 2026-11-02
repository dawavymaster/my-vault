---
title: MDN — `crossorigin` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 955d086185a33524fb32a06fd4bead31849558bd55dfad76c403a3233a207788
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — `crossorigin` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Window: error event](../web-api/Web-API-Window-error_event--178b7d1c10.md) · [Use cross-origin images in a canvas](Web-HTML-How_to-CORS_enabled_image--c7544e165a.md) · [`rel` HTML attribute](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) · [`<audio>` HTML embed audio element](Web-HTML-Reference-Elements-audio--6720109902.md) · [`<canvas>` HTML graphics canvas element](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/crossorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/crossorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.audio.crossorigin', 'html.elements.img.crossorigin', 'html.elements.link.crossorigin', 'html.elements.script.crossorigin', 'html.elements.video.crossorigin']`
- spec-urls: `https://html.spec.whatwg.org/multipage/urls-and-fetching.html#cors-settings-attributes`

## Reference text

The **`crossorigin`** attribute, valid on the [audio](Web-HTML-Reference-Elements-audio--6720109902.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md), and [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) elements, provides support for [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md), defining how the element handles cross-origin requests, thereby enabling the configuration of the CORS requests for the element's fetched data. Depending on the element, the attribute can be a CORS settings attribute.

The `crossorigin` content attribute on media elements is a CORS settings attribute.

These attributes are [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md), and have the following possible values:

- `anonymous`
  - : Request uses CORS headers and credentials flag is set to `'same-origin'`. There is no exchange of **user credentials** via cookies, client-side TLS certificates or HTTP authentication, unless destination is the same origin.
- `use-credentials`
  - : Request uses CORS headers, credentials flag is set to `'include'` and **user credentials** are always included.
- `""`
  - : Setting the attribute name to an empty value, like `crossorigin` or `crossorigin=""`, is the same as `anonymous`.

An invalid keyword and an empty string will be handled as the `anonymous` keyword.

By default (that is, when the attribute is not specified), CORS is not used at all. The user agent will not ask for permission for full access to the resource and in the case of a cross-origin request, certain limitations will be applied based on the type of element concerned:

<table class="no-markdown">
  <tbody>
    <tr>
      <td class="header">Element</td>
      <td class="header">Restrictions</td>
    </tr>
    <tr>
      <td><code>img</code>, <code>audio</code>, <code>video</code></td>
      <td>
        When resource is placed in [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), element is marked as <a href="Web-HTML-How_to-CORS_enabled_image--c7544e165a.md"><em>tainted</em></a>.
      </td>
    </tr>
    <tr>
      <td><code>script</code></td>
      <td>
        Access to error logging via [window.onerror](../web-api/Web-API-Window-error_event--178b7d1c10.md) will be limited.
      </td>
    </tr>
    <tr>
      <td><code>link</code></td>
      <td>
        Request with no appropriate <code>crossorigin</code> header may be discarded.
      </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> The `crossorigin` attribute is not supported for [`rel="icon"`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md) in Chromium-based browsers. See the [open Chromium issue](https://crbug.com/1121645).

## Examples

### `crossorigin` with the `<script>` element

You can use the following [script](Web-HTML-Reference-Elements-script--95b9671d49.md) element to tell a browser to execute the `https://example.com/example-framework.js` script without sending user-credentials.

```html
<script
  src="https://example.com/example-framework.js"
  crossorigin="anonymous"></script>
```

### Web manifest with credentials

The `use-credentials` value must be used when fetching a [manifest](../web-progressive_web_apps/Web-Progressive_web_apps-Manifest--65949041a0.md) that requires credentials, even if the file is from the same origin.

```html
<link rel="manifest" href="/app.webmanifest" crossorigin="use-credentials" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/crossorigin)

## See also

- [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTML attribute: `rel`](Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
