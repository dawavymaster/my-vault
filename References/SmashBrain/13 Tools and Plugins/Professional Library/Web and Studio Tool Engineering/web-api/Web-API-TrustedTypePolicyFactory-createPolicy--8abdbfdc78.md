---
title: 'MDN — TrustedTypePolicyFactory: createPolicy() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/createPolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 606385913b61083f7d31dd1aa482eec9f129a0d51b69fba031cfa984811d8d47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 320
---

# MDN — TrustedTypePolicyFactory: createPolicy() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) · [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content-Security-Policy: require-trusted-types-for directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) · [Content-Security-Policy: trusted-types directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-trusted-types--da66f8b5ef.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/createPolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedtypepolicyfactory/createpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trustedtypepolicyfactory/createpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.TrustedTypePolicyFactory.createPolicy`

## Reference text

*[worker availability: see upstream page]*

The **`createPolicy()`** method of the [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) interface creates a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) object that implements the rules passed as `policyOptions`.

## Syntax

```js-nolint
createPolicy(policyName, policyOptions)
```

### Parameters

- `policyName`
  - : A string with the name of the policy.
- `policyOptions` *[optional]*
  - : User-defined functions for converting strings into trusted values.
    - `createHTML(input[,args])`
      - : A callback function in the form of a string that contains code to run when creating a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) object.
    - `createScript(input[,args])`
      - : A callback function in the form of a string that contains code to run when creating a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object.
    - `createScriptURL(input[,args])`
      - : A callback function in the form of a string that contains code to run when creating a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) object.

### Return value

A [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if policy names are restricted by the [Content Security Policy `trusted-types` directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-trusted-types--da66f8b5ef.md) and this name is not on the allowlist.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the name is a duplicate and the [Content Security Policy trusted-types directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-trusted-types--da66f8b5ef.md) is not using `allow-duplicates`.

## Examples

### Creating a policy for HTML sinks

The below code creates a policy with the name `"myEscapePolicy"` with a function defined for `createHTML()` which sanitizes HTML.

```js
const escapeHTMLPolicy = trustedTypes.createPolicy("myEscapePolicy", {
  createHTML: (string) => string.replace(/</g, "&lt;"),
});
```

### Creating a default policy

On a site where Trusted Types are enforced via a Content Security Policy with the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) directive set to `script`, any injection script that accepts a script expects a Trusted Type object. In the case that a string is inserted instead, a [default policy](Web-API-Trusted_Types_API--9ff0a779ed.md) will be used.

The default policy logs a message to the console to remind the developer to refactor this part of the application to use a Trusted Type object. It also appends details of the use of the default policy, type, and injection sink to the returned value.

```js
trustedTypes.createPolicy("default", {
  createScriptURL(s, type, sink) {
    console.log("Please refactor.");
    return `${s}?default-policy-used&type=${encodeURIComponent(
      type,
    )}&sink=${encodeURIComponent(sink)}`;
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/createPolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicyFactory/createPolicy)
