---
title: MDN — `browser.createUserContext` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/createUserContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bfce7f1e7d1d5408335beaff6e694cc262c3fa3dc37eb637ae5859ce7b615aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 445
---

# MDN — `browser.createUserContext` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) · [`browser.removeUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/createUserContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/createusercontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/createusercontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browser.createUserContext`

## Reference text

The `browser.createUserContext` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browser`](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) module creates a new [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in the browser.

## Syntax

```json-nolint
/* Without optional parameters */
{
  "method": "browser.createUserContext",
  "params": {}
}

/* With optional parameters */
{
  "method": "browser.createUserContext",
  "params": {
    "acceptInsecureCerts": true,
    "proxy": {
      "proxyType": "manual",
      "httpProxy": "127.0.0.1:80"
    },
    "unhandledPromptBehavior": {
      "default": "accept"
    }
  }
}
```

### Parameters

Set `params` to an empty object (`{}`) or include any of the following optional fields:

- [`acceptInsecureCerts`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/acceptInsecureCerts) *[optional]*
  - : A boolean that controls whether untrusted TLS certificates (for example, self-signed or expired) are accepted within this user context. When set, it overrides the [session-level](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) `acceptInsecureCerts` setting for this user context.
- `proxy` *[optional]*
  - : An object that specifies the proxy configuration the browser should use for network requests within this user context. When set, it overrides the [session-level](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) `proxy` setting for this user context.
- `unhandledPromptBehavior` *[optional]*
  - : An object that specifies the default behavior when a user prompt (such as an `alert`, `confirm`, or `prompt` dialog) is encountered within this user context. When set, it overrides the [session-level](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) `unhandledPromptBehavior` setting for this user context.

> [!NOTE]
> When a parameter is set, it applies to all existing and future tabs within this user context.

### Return value

The following field in the `result` object of the response describes the created user context:

- `userContext`
  - : A string that contains the ID that uniquely identifies the created user context.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
- `unsupported operation`
  - : `acceptInsecureCerts` is `true` but the browser does not support accepting insecure TLS connections, or `proxy` is specified but the browser cannot configure proxy settings for this user context or cannot apply the given proxy configuration.

## Examples

### Creating a user context with default settings

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to create a user context:

```json
{
  "id": 1,
  "method": "browser.createUserContext",
  "params": {}
}
```

The browser responds with a successful user context creation as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "userContext": "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"
  }
}
```

### Creating a user context with a proxy

Send the following message to create a user context that routes network requests through a proxy:

```json
{
  "id": 2,
  "method": "browser.createUserContext",
  "params": {
    "proxy": {
      "proxyType": "manual",
      "httpProxy": "127.0.0.1:80"
    }
  }
}
```

The browser responds with a successful user context creation as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "userContext": "7d9e2a1b-5c3f-4e6d-8a7b-2c1d0e9f8a7b"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/createUserContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/createUserContext)

## See also

- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) command
- [`browser.removeUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md) command
