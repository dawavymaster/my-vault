---
title: MDN — Sec-Speculation-Tags header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Speculation-Tags
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec83f3ed6ea998b090c28410f94b10ab5beaf7e8b972922fe77656d3bfd44a3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 434
upstream_status:
- experimental
---

# MDN — Sec-Speculation-Tags header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) · [`<script type="speculationrules">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Speculation-Tags) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-speculation-tags/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-speculation-tags/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Speculation-Tags`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Speculation-Tags)

The HTTP **`Sec-Speculation-Tags`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) contains one or more `tag` values from the [speculation rules](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) that resulted in the speculation. This allows a server to identify which rule(s) caused a speculation and potentially block them.

For example, a CDN may automatically insert speculation rules, but block speculations for resources not cached in the CDN to avoid unintended consequences. The `Sec-Speculation-Tags` header allows the CDN to differentiate between the rules it has inserted (which should be blocked in this case) and speculation rules added by the site owner (which should not be blocked).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Speculation-Tags: <tag-list>
```

## Directives

- `<tag-list>`
  - : A comma-separated list of tags indicating [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) rules that may have initiated this request. See [Speculation rules JSON representation](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md) for the syntax reference.

## Examples

### Speculation from a rule with no explicit tag

```html
<script type="speculationrules">
  {
    "prefetch": [
      {
        "urls": ["next.html", "next2.html"]
      }
    ]
  }
</script>
```

If a speculation happens due to a speculation rule with no tag, then `null` is sent in the `Sec-Speculation-Tags` header.

```http
Sec-Speculation-Tags: null
```

### Speculation from a rule with a tag

```html
<script type="speculationrules">
  {
    "prefetch": [
      {
        "tag": "my-rule",
        "urls": ["next.html", "next2.html"]
      }
    ]
  }
</script>
```

If a speculation happens due to a speculation rule with a tag, the tag name is sent in the `Sec-Speculation-Tags` header.

```http
Sec-Speculation-Tags: "my-rule"
```

### Speculation from a rule with multiple tags

The `tag` can be set at multiple levels:

```html
<script type="speculationrules">
  {
    "tag": "my-ruleset",
    "prefetch": [
      {
        "tag": "my-rule",
        "urls": ["next.html", "next2.html"]
      }
    ]
  }
</script>
```

All matching tags are sent in the `Sec-Speculation-Tags` header, so in this case, both `"my-ruleset"` and `"my-rule"` would be sent:

```http
Sec-Speculation-Tags: "my-ruleset", "my-rule"
```

### Speculation from multiple rules

```html
<script type="speculationrules">
  {
    "prefetch": [
      {
        "tag": "my-rule",
        "urls": ["next.html", "next2.html"],
        "eagerness": "moderate"
      }
    ]
  }
</script>
<script type="speculationrules">
  {
    "prefetch": [
      {
        "tag": "cdn-rule",
        "urls": ["next.html", "next.html"],
        "eagerness": "conservative"
      }
    ]
  }
</script>
```

In this example, if the speculation is initiated by the user hovering over the link for 200 milliseconds (`"eagerness": "moderate"`), then only the `my-rule` tag will be sent in the header:

```http
Sec-Speculation-Tags: "my-rule"
```

However, if the link is clicked immediately, without waiting for the 200 millisecond hover, then both rules would have triggered a speculation, therefore both tags will be included in the header:

```http
Sec-Speculation-Tags: "my-rule", "cdn-rule"
```

### Speculation from multiple rules with and without tags

```html
<script type="speculationrules">
  {
    "prefetch": [
      {
        "urls": ["next.html", "next2.html"],
        "eagerness": "moderate"
      }
    ]
  }
</script>
<script type="speculationrules">
  {
    "prefetch": [
      {
        "tag": "cdn-rule",
        "urls": ["next.html", "next.html"],
        "eagerness": "conservative"
      }
    ]
  }
</script>
```

Similar to the previous example, if the link is clicked immediately without waiting for the 200 millisecond hover, both rules would have triggered a speculation, therefore both tags will be included in the header. However, because the first rule does not include a `tag` field, it is represented in the header with a `null` value:

```http
Sec-Speculation-Tags: null, "cdn-rule"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Speculation-Tags)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Speculation-Tags)

## See also

- [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md)
- [`<script type="speculationrules">`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md)
