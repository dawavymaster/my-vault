---
title: MDN — TrustedTypePolicyFactory
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb651df1021635922d5e7294278e64b8f72f61efb2b7c4f2147272ff35435d1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — TrustedTypePolicyFactory

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) · [TrustedTypePolicyFactory: createPolicy() method](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedtypepolicyfactory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedtypepolicyfactory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TrustedTypePolicyFactory`

## Reference text

*[worker availability: see upstream page]*

The **`TrustedTypePolicyFactory`** interface of the [Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted%20Types%20API) creates policies and allows the verification of Trusted Type objects against created policies.

## Instance properties

- [TrustedTypePolicyFactory.emptyHTML](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/emptyHTML) *[read-only]*
  - : Returns a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) object containing an empty string.
- [TrustedTypePolicyFactory.emptyScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/emptyScript) *[read-only]*
  - : Returns a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object containing an empty string.
- [TrustedTypePolicyFactory.defaultPolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/defaultPolicy) *[read-only]*
  - : Returns the default [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) or null if this is empty.

## Instance methods

- [TrustedTypePolicyFactory.createPolicy()](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md)
  - : Creates a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) object that implements the rules passed as `policyOptions`.
- [TrustedTypePolicyFactory.isHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/isHTML)
  - : When passed a value checks that it is a valid [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) object.
- [TrustedTypePolicyFactory.isScript()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/isScript)
  - : When passed a value checks that it is a valid [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object.
- [TrustedTypePolicyFactory.isScriptURL()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/isScriptURL)
  - : When passed a value checks that it is a valid [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) object.
- [TrustedTypePolicyFactory.getAttributeType()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/getAttributeType)
  - : Allows web developers to check whether a Trusted Type is required for an element and attribute, and if so which one.
- [TrustedTypePolicyFactory.getPropertyType()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/getPropertyType)
  - : Allows web developers to check whether a Trusted Type is required for a property, and if so which one.

## Examples

The below code creates a policy with the name `"myEscapePolicy"` with a function defined for `createHTML()` which sanitizes HTML.

We then use the policy to sanitize a string, creating a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) object, `escaped`. This object can be tested with [isHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/isHTML) to ensure that it was created by one of our policies.

```js
const escapeHTMLPolicy = trustedTypes.createPolicy("myEscapePolicy", {
  createHTML: (string) => string.replace(/</g, "&lt;"),
});

const escaped = escapeHTMLPolicy.createHTML("<img src=x onerror=alert(1)>");

console.log(trustedTypes.isHTML(escaped)); // true;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory)
