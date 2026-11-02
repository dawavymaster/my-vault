---
title: 'MDN — Range: createContextualFragment() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/createContextualFragment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66f2f90f883ee2aeda77bc741fbcce16bf882439d1d215c6595c12ec93e0b73a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 610
---

# MDN — Range: createContextualFragment() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Range](Web-API-Range--ab92e795b9.md) · [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/createContextualFragment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/createcontextualfragment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/createcontextualfragment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Range.createContextualFragment`

## Reference text

> [!WARNING]
> This method parses its input as HTML or XML, writing the result into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) that might subsequently be injected into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can reduce the risk by assigning [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
> This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup, such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and event handler attributes.

The **`Range.createContextualFragment()`** method of the [Range](Web-API-Range--ab92e795b9.md) interface returns a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) representing the parsed input HTML or XML.

## Syntax

```js-nolint
createContextualFragment(input)
```

### Parameters

- `input`
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or string that represents the text and tags to be converted to a document fragment.

### Return value

A [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The **`Range.createContextualFragment()`** method returns a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) by invoking the HTML fragment parsing algorithm or the XML fragment parsing algorithm with the start of the range (the _parent_ of the selected node) as the context node.

The HTML fragment parsing algorithm is used if the range belongs to a `Document` whose HTMLness bit is set.
In the HTML case, if the context node would be `html`, for historical reasons the fragment parsing algorithm is invoked with `body` as the context instead.

### Security considerations

The method does not perform any sanitization of the input to remove XSS-unsafe elements such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), or event handler content attributes.
If the input is provided by a user, and the returned [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) is subsequently injected into the DOM, this method can become a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.

For example, the following code would inject the potentially dangerous user-provided string into the DOM.

```js example-bad
const untrustedCode = "<script>alert('Potentially evil code!');</script>";

const range = document.createRange();
// Make the parent of the first div in the document become the context node
range.selectNode(document.getElementsByTagName("div").item(0));
const documentFragment = range.createContextualFragment(untrustedCode);
document.body.appendChild(documentFragment);
```

When inserting HTML into a page using `createContextualFragment()`, you should pass [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforce trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup before it is injected.

## Examples

### Using `createContextualFragment()` with `TrustedHTML`

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we define a policy named `some-content-policy` to create [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects from the input (we should also enforce the `some-content-policy` using CSP).
The code implements a no-op policy in order to allow this example to work without a third-party dependency.
Your own application code should use a third-party library such as the "DOMPurify" library to return sanitized content from the untrusted input.

```js
const policy = trustedTypes.createPolicy("some-content-policy", {
  createHTML(input) {
    return input; // Do not do this in your own code!
    // Instead do something like:
    // return DOMPurify.sanitize(input);
  },
});

const unsafeText = "<script>alert('Potentially evil code!');</script>";
const trustedHTML = policy.createHTML(unsafeText);
```

We can then create a `DocumentFragment` using our trusted version of the original text, and safely append it to the document:

```js
const range = document.createRange();

// Make the parent of the first div in the document become the context node
range.selectNode(document.getElementsByTagName("div").item(0));
const documentFragment = range.createContextualFragment(trustedHTML);
document.body.appendChild(documentFragment);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/createContextualFragment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/createContextualFragment)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)
