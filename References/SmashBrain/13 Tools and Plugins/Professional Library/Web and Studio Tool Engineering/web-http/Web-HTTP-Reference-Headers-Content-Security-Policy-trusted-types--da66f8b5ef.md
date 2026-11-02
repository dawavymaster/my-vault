---
title: 'MDN — Content-Security-Policy: trusted-types directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/trusted-types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca607b37cc5cd0288e47d77cfd871d433c6b691d032e2d546dc12bf3ec24c59b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — Content-Security-Policy: trusted-types directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TrustedTypePolicyFactory: createPolicy() method](../web-api/Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md) · [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy: require-trusted-types-for directive](Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) · [Function() constructor](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) · [eval()](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/trusted-types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/trusted-types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/trusted-types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.trusted-types`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`trusted-types`** directive is used to specify an allowlist of [Trusted Type policy names](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) that a website can create using [`trustedTypes.createPolicy()`](../web-api/Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md).

This prevents website code from creating unexpected policies, making it easier to audit trusted type code (`createPolicy()` will throw an exception if it is passed a name which was not listed in `trusted-types`).

> [!NOTE]
> The [`require-trusted-types-for`](Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) directive must be set to enable enforcement of trusted types, and the [`trusted-types-eval` keyword](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) is used to relax restrictions on [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) and [`Function()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) when trusted types are enabled.
>
> See [Trusted Type API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) for more information.

## Syntax

```http
Content-Security-Policy: trusted-types;
Content-Security-Policy: trusted-types 'none';
Content-Security-Policy: trusted-types <policyName>;
Content-Security-Policy: trusted-types <policyName> <policyName> 'allow-duplicates';
```

- \<policyName>
  - : A valid policy name consists only of alphanumeric characters, or one of `-#=_/@.%`. A star (`*`) as a policy name instructs the user agent to allow any unique policy name (`allow-duplicates` may relax that further).
- `'none'`
  - : Disallows creating any Trusted Type policy (same as not specifying any _\<policyName>_).
- `'allow-duplicates'`
  - : Allows for creating policies with a name that was already used.

## Examples

```js
// Content-Security-Policy: trusted-types foo bar 'allow-duplicates';

if (typeof trustedTypes !== "undefined") {
  const policyFoo = trustedTypes.createPolicy("foo", {});
  const policyFoo2 = trustedTypes.createPolicy("foo", {});
  const policyBaz = trustedTypes.createPolicy("baz", {}); // Throws and dispatches a SecurityPolicyViolationEvent.
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/trusted-types)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/trusted-types)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
  - [`require-trusted-types-for` directive](Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md)
  - [`trusted-types-eval` keyword](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md)
  - [Injection sink interfaces](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md)
- [Cross-Site Scripting (XSS)](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting)
