---
title: 'MDN — SharedWorker: SharedWorker() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/SharedWorker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e14cc8fabcc2d4d23e3a25e0973fa0fe97a30c67b85205d4f54ce90e2fc6790
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1081
---

# MDN — SharedWorker: SharedWorker() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RequestInit](Web-API-RequestInit--7425107633.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) · [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/SharedWorker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworker/sharedworker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworker/sharedworker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SharedWorker.SharedWorker`

## Reference text

> [!WARNING]
> The script passed to the `url` parameter is executed.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by having a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that restricts the locations from which scripts can be loaded, and by always assigning [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](Web-API-Worker-Worker--4ec6c69720.md) in the `Worker()` constructor for more information.

The **`SharedWorker()`** constructor creates a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) object that executes the script at the specified URL.

## Syntax

```js-nolint
new SharedWorker(url)
new SharedWorker(url, name)
new SharedWorker(url, options)
```

### Parameters

- `url`
  - : A [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) object or a string representing the URL of the script or module that the worker will execute.
    This must be same-origin with the caller's document, or a `blob:` or `data:` URL.
    The URL is resolved relative to the current HTML page's location.
- `name` *[optional]*
  - : A string specifying an identifying name for the [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) representing the scope of the worker, which is useful for creating new instances of the same `SharedWorker` and debugging.
- `options` *[optional]*
  - : An object containing option properties that can be set when creating the object instance.
    Available properties are as follows:
    - `type`
      - : A string specifying the type of worker to create.
        The value can be `classic` or `module`.
        The default used is `classic`.
    - `credentials`
      - : A string specifying whether the browser sends credentials when importing modules into a module worker.
        The allowed values are the same as can be passed to the [`fetch()` request](Web-API-RequestInit--7425107633.md): `omit`, `same-origin`, or `include`.
        The default is `same-origin` (only include credentials for same-origin requests).

        This is ignored for classic workers.

    - `name`
      - : A string specifying an
        identifying name for the [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) representing the scope of the worker, which is mainly useful for debugging purposes.
    - `extendedLifetime`
      - : A boolean indicating whether the shared worker is allowed to remain alive for a short period after all pages using it have been navigated away from or closed.

        This is provided to allow work to be done after the user navigates away from the page, such as writing state information to storage, or sending analytics data back to servers.
        The exact time that the worker is kept alive depends on the browser, and could be anywhere between 10 seconds and 5 minutes (Chrome uses 30 seconds).

        For more information see [Shared worker lifetime](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) in _Using web workers_.

    - `sameSiteCookies`
      - : A string indicating which [`SameSite` cookies](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) should be available to the worker.
        Can have one of the following two values:
        - 'all'
          - : `SameSite=Strict`, `SameSite=Lax`, and `SameSite=None` cookies will all be available to the worker.
            This option is only supported in first-party contexts, and is the default in first-party contexts.
        - 'none'
          - : Only `SameSite=None` cookies will be available to the worker.
            This option is supported in first-party and third-party contexts, and is the default in third-party contexts.

> [!WARNING]
> Once a shared worker with a particular URL and `name` is running, the `type`, `credentials`, and `extendedLifetime` options are fixed.
> Constructing a new shared worker for the same script and `name` will error if you specify different values for these options.
> If different options are required for the same script, then start two workers with different `name` values.

### Exceptions

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the document is not allowed to start workers, for example if the URL has an invalid syntax or if the same-origin policy is violated, or if the `sameSiteCookies` value is not supported in the given context.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the MIME type of the worker script is incorrect.
    It should _always_ be `text/javascript` (for historical reasons [other JavaScript MIME types](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) may be accepted).
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `url` cannot be parsed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `url` parameter is a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The **`SharedWorker()`** constructor creates a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) object that executes the classic script or module at the specified URL.

The script must be [same-origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) with the associated document, but may itself import scripts or modules that are cross-origin (if permitted by CORS and other restrictions).
If a cross-origin worker is required, users must load it from an intermediate same-origin worker or a blob.

For more information see [Description](Web-API-Worker-Worker--4ec6c69720.md) in the `Worker()` constructor.

## Examples

For brevity, the following examples don't use [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md).
In production your code should always use trusted types when passing data originating from users into injection sinks.

For an example, see [Using Trusted Types](Web-API-Worker-Worker--4ec6c69720.md) in the `Worker()` constructor examples.

### Basic usage

The following code snippet shows creation of a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) object using the `SharedWorker()` constructor and subsequent usage of the object:

```js
const myWorker = new SharedWorker("worker.js");

myWorker.port.start();

[first, second].forEach((input) => {
  input.onchange = () => {
    myWorker.port.postMessage([first.value, second.value]);
    console.log("Message posted to worker");
  };
});

myWorker.port.onmessage = (e) => {
  result1.textContent = e.data;
  console.log("Message received from worker");
};
```

For a full example, see our [Basic shared worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-shared-worker) ([run shared worker](https://mdn.github.io/dom-examples/web-workers/simple-shared-worker/).)

### Constructing an already running worker will reuse the existing worker

If you construct a new shared worker with the same options as an already running shared worker, it will reuse the existing shared worker.

```js
const worker1 = new SharedWorker("./worker.js");

// This will reuse worker1 for worker2
const worker2 = new SharedWorker("./worker.js");
```

### Constructing a shared worker with options

The following code snippet shows creation of a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) object using the `SharedWorker()` constructor with the `extendedLifetime` option.

```js
const worker = new SharedWorker("worker.js", { extendedLifetime: true });

worker.addEventListener("error", (event) => {});
```

If supported, this shared worker will continue to live on for a short period after the user has navigated away from the page.

### Shared workers with different options

This example shows how you can start shared workers with different constructor options, by giving each a unique name.

First we demonstrate what happens if you use the same script and `name` with different options.
This code would log `worker2 error on instantiation:` to the console because one instance sets the `extendedLifetime` option and the other doesn't.
The same thing would happen if we set different `type` or `credentials` values.

```js
const worker = new SharedWorker("worker.js", { extendedLifetime: true });

// Construct the same shared worker with different options.
const worker2 = new SharedWorker("worker.js");

// Handle constructor errors
worker2.addEventListener("error", (event) => {
  console.log(`worker2 error on instantiation: ${event}`);
});
```

The following code creates a second worker from the same script, but with a different name and options.
No error will be logged to the console as the shared workers are different.

```js
const worker = new SharedWorker("worker.js", { extendedLifetime: true });

// Start a second instance of worker.js
const worker2 = new SharedWorker("./worker.js", {
  name: "worker2",
  credentials: "omit",
});

worker2.port.start();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/SharedWorker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/SharedWorker)

## See also

- The [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) interface it belongs to.
