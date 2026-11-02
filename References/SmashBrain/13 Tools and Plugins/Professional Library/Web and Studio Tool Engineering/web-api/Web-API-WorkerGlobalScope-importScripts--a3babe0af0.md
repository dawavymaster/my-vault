---
title: 'MDN — WorkerGlobalScope: importScripts() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/importScripts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 935c0746d410e061a4f17e35f3fa44b6708956baeb6ca0edfe02a208b5d15576
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 846
---

# MDN — WorkerGlobalScope: importScripts() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Worker: Worker() constructor](Web-API-Worker-Worker--4ec6c69720.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Content-Security-Policy: default-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/importScripts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/importscripts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/importscripts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WorkerGlobalScope.importScripts`

## Reference text

*[worker availability: see upstream page]*

> [!WARNING]
> The parameters passed to this method represent the URLs of classic scripts to be imported into a worker.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by having a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that restricts the locations from which scripts can be loaded, and by always assigning [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`importScripts()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface synchronously imports one or more scripts into the scope of a [classic worker](Web-API-Worker-Worker--4ec6c69720.md) (a worker constructed from a classic script).

Note that the method cannot be used in [module workers](Web-API-Worker-Worker--4ec6c69720.md), which instead load dependencies using [`import` statements](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md).

## Syntax

```js-nolint
importScripts(url0)
importScripts(url0, url1)
importScripts(url0, url1, /* …, */ urlN)
```

### Parameters

- `urlN`
  - : A [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance or a string representing the URL of the script to be imported.
    The URL may be absolute or relative.
    If the URL is relative, it is relative to the worker entry script's URL.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NetworkError`
  - : Imported scripts were served without a `text/javascript` media (MIME) type or without one of the permitted [legacy JavaScript MIME types](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if any URL cannot be resolved.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the current [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) is a module (use [`import`](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md) instead).
    It may also happen if any parameter is not a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) and the site is [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).

## Description

The **`importScripts()`** method synchronously imports one or more scripts into the scope of a classic worker.

Unlike the initial classic module script, which must be same-origin with its document, this method can import cross-origin scripts unless blocked by a [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md), [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md), or some other security mechanism.
Note that because classic scripts are fetched in `no-cors` mode, they can be fetched cross-origin even if the server does not set the appropriate CORS headers.

### Security considerations

The parameters specify scripts to be imported into the scope of a classic worker.
If the URLs for the scripts are provided by a user, this is a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.

It is extremely risky to accept and execute arbitrary URLs from untrusted origins.
A website should control what scripts that are allowed to run using a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) with the [`script-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-worker-src--42b5bbb2d0.md) directive (or a fallback defined in [`default-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md)).
This can restrict scripts to those from the current origin, or a specific set of origins, or even particular files.

If you're using this property and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) (using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive), you will need to always assign [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings.
This ensures that the input is passed through a transformation function, which has the chance to reject or modify the URL before it is injected.

## Examples

### Basic usage

If you had some functionality written in a separate script called `foo.js` in the same directory as `worker.js`, you could import it into the worker using the following line:

```js
importScripts("foo.js");
```

`importScripts()` and `self.importScripts()` are effectively equivalent — both represent `importScripts()` being called from inside the worker's inner scope.

Note that in the next section we show you how to pass a `TrustedScriptURL` instead of a string.
This was omitted in this example for brevity, but is recommended in production code.

### Using TrustedScriptURL

To mitigate the risk of XSS, we should always assign `TrustedScriptURL` instances to each of the parameters.
We also need to do this if we're enforcing trusted types for other reasons and we want to allow some script sources that have been permitted (for example, by `CSP: script-src`).

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the trusted types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createScriptURL()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createScriptURL) method for transforming input strings into [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instances.

For the purpose of this example we'll assume that we want to allow a predefined set of URLs in the `scriptAllowList` array and log any other scripts.

```js
const scriptAllowList = [
  // Some list of allowed URLs
];
const policy = trustedTypes.createPolicy("script-url-policy", {
  createScriptURL(input) {
    if (scriptAllowList.includes(input)) {
      return input; // allow the script
    }
    console.log(`Script not in scriptAllowList: ${input}`);
    return ""; // Block the script
  },
});
```

Then we use the `policy` object to create a `TrustedScript` object from a potentially unsafe input string:

```js
// The potentially malicious string
// We won't be including untrustedScript in our scriptAllowList array
const untrustedScript = "https://evil.example.com/import_worker.js";

// Create a TrustedScriptURL instance using the policy
const trustedScriptURL = policy.createScriptURL(untrustedScript);
```

The `TrustedScriptURL` object can now be used when importing the script in a classic worker:

```js
importScripts(trustedScriptURL);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/importScripts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/importScripts)

## See also

- [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
