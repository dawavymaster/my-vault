---
title: 'MDN — HTMLIFrameElement: allow property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a2dce477aa3a2fa464e95b2e9e472435acedaf2716ca4280635503782ad5ec3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — HTMLIFrameElement: allow property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/allow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/allow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLIFrameElement.allow`

## Reference text

The **`allow`** property of the [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md) interface indicates the [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) specified for this `<iframe>` element. The policy defines what features are available to the `<iframe>` element (for example, access to the `microphone`, `camera`, `battery`, `web-share`, etc.) based on the origin of the request.

The Permissions Policy specified by the `allow` attribute implements a further restriction on top of the policy specified in the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header. It doesn't replace it.

See [`<iframe>`'s Permissions Policy syntax](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more details.

It reflects the `allow` attribute of the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element.

## Value

A string indicates the [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) specified for this [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element, each policy must be separated by space.

## Examples

```html
<iframe
  id="el"
  src="https://example.com"
  allow="geolocation 'self' https://a.example.com https://b.example.com; fullscreen 'none'"></iframe>
```

```js
const el = document.getElementById("el");
console.log(el.allow); // Output: "geolocation 'self' https://a.example.com https://b.example.com; fullscreen 'none'"
```

See [Permissions Policy in `<iframe>` element](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) for more available examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/allow)

## See also

- [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
