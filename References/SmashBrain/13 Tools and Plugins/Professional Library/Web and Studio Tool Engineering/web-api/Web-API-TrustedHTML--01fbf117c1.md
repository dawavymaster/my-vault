---
title: MDN — TrustedHTML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97dcb537c68b07a555c70b361752827b8013dcccf366e8360a969587a3b69063
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — TrustedHTML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [TrustedTypePolicyFactory: createPolicy() method](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedhtml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedhtml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TrustedHTML`

## Reference text

*[worker availability: see upstream page]*

The **`TrustedHTML`** interface of the [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted%20Types%20API) represents a string that a developer can insert into an [injection sink](Web-API-Trusted_Types_API--9ff0a779ed.md) that will render it as HTML. These objects are created via [TrustedTypePolicy.createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) and therefore have no constructor.

The value of a `TrustedHTML` object is set when the object is created and cannot be changed by JavaScript as there is no setter exposed.

## Instance methods

- [TrustedHTML.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML/toJSON)
  - : Returns a string representing the `TrustedHTML` object, which is the same value as [TrustedHTML.toString()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML/toString). Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [TrustedHTML.toString()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML/toString)
  - : A string containing the sanitized HTML.

## Examples

In the below example we create a policy that will create `TrustedHTML` objects using [TrustedTypePolicyFactory.createPolicy()](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md). We can then use [TrustedTypePolicy.createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) to create a sanitized HTML string to be inserted into the document.

The sanitized value can then be used with [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) to ensure that no new HTML elements can be injected.

```html
<div id="myDiv"></div>
```

```js
const escapeHTMLPolicy = trustedTypes.createPolicy("myEscapePolicy", {
  createHTML: (string) => string.replace(/</g, "&lt;"),
});

let el = document.getElementById("myDiv");
const escaped = escapeHTMLPolicy.createHTML("<img src=x onerror=alert(1)>");
console.log(escaped instanceof TrustedHTML); // true
el.innerHTML = escaped;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedHTML)

## See also

- [Prevent DOM-based cross-site scripting vulnerabilities with Trusted Types](https://web.dev/articles/trusted-types)
