---
title: MDN — Speculation-Rules header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Speculation-Rules
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5a36ba79ab9e7d713c97072fd599b12f691e7acba8e13b5ecdc66af0467192f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
upstream_status:
- experimental
---

# MDN — Speculation-Rules header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Request: destination property](../web-api/Web-API-Request-destination--0e9848a408.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [`<script type="speculationrules">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Speculation-Rules) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/speculation-rules/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/speculation-rules/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Speculation-Rules`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Speculation-Rules)

The HTTP **`Speculation-Rules`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) provides one or more URLs pointing to text resources containing speculation rule JSON definitions. When the response is an HTML document, these rules will be added to the document's speculation rule set. See the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) for more information.

The resource file containing the speculation rules JSON can have any valid name and extension, but it will be requested with a [`destination`](../web-api/Web-API-Request-destination--0e9848a408.md) type of [`speculationrules`](../web-api/Web-API-Request-destination--0e9848a408.md), and must be served with an `application/speculationrules+json` MIME type.

> [!NOTE]
> This mechanism provides an alternative to specifying the JSON definition inside an inline [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) element. Specifying an HTTP header is useful in cases where developers are not able to directly modify the document itself.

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
Speculation-Rules: <url-list>
```

## Directives

- `<url-list>`
  - : A comma-separated list of URLs pointing to text resources containing speculation rule JSON definitions. The JSON contained in the text files must follow the same rules as that contained inside inline `<script type="speculationrules">` elements. See [Speculation rules JSON representation](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) for the syntax reference.

## Examples

### Speculation-Rules field with a single file

The following response contains one file reference:

```http
Speculation-Rules: "/rules/prefetch.json"
```

### Speculation-Rules field with multiple files

The following response contains multiple file reference as a comma-separated list:

```http
Speculation-Rules: "/rules/prefetch.json","/rules/prerender.json"
```

> [!NOTE]
> The URL values must be contained in quotes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Speculation-Rules)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Speculation-Rules)

## See also

- [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md)
- [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md)
