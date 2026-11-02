---
title: MDN — `session.new` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/new
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3fa6e8fd0a525ee16abc2fa1587ca6c7fd09fa44ecc016ae16720a139e4a1b6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 783
---

# MDN — `session.new` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`session.status` command](Web-WebDriver-Reference-BiDi-Modules-session-status--3bf18a7eed.md) · [WebDriver capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) · [Set Window Rect](Web-WebDriver-Reference-Classic-Commands-SetWindowRect--4291dd9c54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/new) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/new/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/new/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.session.new`

## Reference text

The `session.new` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`session`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session) module creates a new BiDi session with the browser.

Since this command is used to create a new session, it runs without an already active session. (In BiDi, such a command is called a static command.)

> [!NOTE]
> A session created this way is only accessible over WebSocket and cannot be managed using classic WebDriver HTTP commands.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "session.new",
  "params": {
    "capabilities": {}
  }
}

/* With required and optional parameters */
{
  "method": "session.new",
  "params": {
    "capabilities": {
      "alwaysMatch": {
        "acceptInsecureCerts": true,
        "proxy": {
          "proxyType": "manual",
          "httpProxy": "127.0.0.1:80"
        },
        "unhandledPromptBehavior": {
          "default": "accept"
        }
      },
      "firstMatch": [
        {
          "browserName": "firefox",
          "platformName": "mac"
        },
        {
          "browserName": "chrome",
          "platformName": "windows"
        }
      ]
    }
  }
}
```

### Parameters

The `params` field contains:

- `capabilities`
  - : An object that specifies the requested features for the session. It can include the following fields:
    - [`alwaysMatch`](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) *[optional]*
      - : An object that specifies the requested features that must all be satisfied by the browser for session creation.
        If the browser cannot satisfy all requested features in this object, the session is not created.
    - [`firstMatch`](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) *[optional]*
      - : An array of objects, each specifying an alternative set of requested features for session creation.
        The browser tries each set in the order specified and creates a session using the first where all requested features can be satisfied.
        If the browser cannot satisfy all requested features in any of the sets, the session is not created.

The `alwaysMatch` and `firstMatch` objects can include the following features:

- [`acceptInsecureCerts`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/acceptInsecureCerts) *[optional]*
  - : A boolean that controls whether untrusted TLS certificates (for example, self-signed or expired) are accepted for the duration of the session.
- `browserName` *[optional]*
  - : A string that specifies the name of the browser to use (for example, `"firefox"` or `"chrome"`).
- `browserVersion` *[optional]*
  - : A string that specifies the browser version to match (for example, `"120.0"`).
- `platformName` *[optional]*
  - : A string that specifies the operating system to match (for example, `"windows"`, `"mac"`, `"android"`, or `"linux"`).
- `proxy` *[optional]*
  - : An object that specifies the proxy configuration the browser should use for network requests.
- `unhandledPromptBehavior` *[optional]*
  - : An object that specifies the default behavior when a user prompt (such as an `alert`, `confirm`, or `prompt` dialog) is encountered during a command.

### Return value

The following fields in the `result` object of the response describe the characteristics of the created session:

- `capabilities`
  - : An object that describes the capabilities that were negotiated and are active for the session. It includes the following fields:
    - [`acceptInsecureCerts`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/acceptInsecureCerts)
      - : A boolean that indicates whether untrusted TLS certificates (for example, self-signed or expired) are accepted for the duration of the session.
    - `browserName`
      - : A string that contains the name of the browser.
    - `browserVersion`
      - : A string that contains the version of the browser.
    - `platformName`
      - : A string that contains the name of the operating system.
    - `proxy` *[optional]*
      - : An object that describes the active proxy configuration.
        An empty object (`{}`) indicates no proxy is configured.
    - `setWindowRect`
      - : A boolean that indicates whether the browser window can be resized and repositioned using the [Set Window Rect](Web-WebDriver-Reference-Classic-Commands-SetWindowRect--4291dd9c54.md) command.
    - `unhandledPromptBehavior` *[optional]*
      - : An object that describes the default behavior when a user prompt (such as an `alert`, `confirm`, or `prompt` dialog) is encountered during a command. This field is present only when specified in the `capabilities` parameter.
    - `userAgent`
      - : A string that contains the browser's user agent string (for example, `"Mozilla/5.0 (X11; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0"`).
    - [`webSocketUrl`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Capabilities/webSocketUrl) *[optional]*
      - : A string that contains the WebSocket URL for the session.
- `sessionId`
  - : A string that contains the unique identifier for the newly created session.

The browser may also return vendor-specific capabilities prefixed with a browser identifier (for example, `moz:buildID` for Firefox).

### Errors

- `session not created`
  - : A session already exists, or the browser is unable to create a new session (for example, because a requested capability cannot be satisfied).

## Examples

### Creating a session with default capabilities

With a WebDriver BiDi connection established, send the following message to create a new session with default capabilities:

```json
{
  "id": 1,
  "method": "session.new",
  "params": {
    "capabilities": {}
  }
}
```

The browser responds with the session identifier and the negotiated capabilities:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "sessionId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "capabilities": {
      "acceptInsecureCerts": false,
      "browserName": "firefox",
      "browserVersion": "147.0.4",
      "platformName": "mac",
      "setWindowRect": true,
      "userAgent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:147.0) Gecko/20100101 Firefox/147.0",
      "proxy": {}
    }
  }
}
```

### Creating a session with required capabilities

To require a specific browser and accept insecure certificates using `alwaysMatch`, send the following message:

```json
{
  "id": 1,
  "method": "session.new",
  "params": {
    "capabilities": {
      "alwaysMatch": {
        "browserName": "firefox",
        "acceptInsecureCerts": true
      }
    }
  }
}
```

If the browser can satisfy the requested capabilities, it responds with the session identifier and negotiated capabilities as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "sessionId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "capabilities": {
      "acceptInsecureCerts": true,
      "browserName": "firefox",
      "browserVersion": "147.0.4",
      "platformName": "mac",
      "setWindowRect": true,
      "userAgent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:147.0) Gecko/20100101 Firefox/147.0",
      "proxy": {}
    }
  }
}
```

### Attempting to create a session when one already exists

In browsers that don't support multiple sessions (e.g., Firefox), sending `session.new` when a session is already active results in an error response:

```json
{
  "type": "error",
  "id": 1,
  "error": "session not created",
  "message": "Maximum number of active sessions",
  "stacktrace": ""
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/new)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/new)

## See also

- [`session.status`](Web-WebDriver-Reference-BiDi-Modules-session-status--3bf18a7eed.md) command
- [`session.end`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/end) command
- [Combining `alwaysMatch` and `firstMatch`](Web-WebDriver-Reference-Capabilities--bda879e5b2.md)
