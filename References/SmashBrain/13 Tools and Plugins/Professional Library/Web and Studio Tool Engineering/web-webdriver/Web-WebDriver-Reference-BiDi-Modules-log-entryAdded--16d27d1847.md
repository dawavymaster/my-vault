---
title: MDN — `log.entryAdded` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/log/entryAdded
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ccd05a709523e6e581bfad6afae0580f6a17c87e15ceef78dc8b25cb469c11d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 732
---

# MDN — `log.entryAdded` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [console](../web-api/Web-API-console--614132cbee.md) · [console: assert() static method](../web-api/Web-API-console-assert_static--977cf8b301.md) · [console: debug() static method](../web-api/Web-API-console-debug_static--489ffba8a2.md) · [console: error() static method](../web-api/Web-API-console-error_static--3cb0cf764e.md) · [console: info() static method](../web-api/Web-API-console-info_static--00bbe7ac0d.md) · [console: log() static method](../web-api/Web-API-console-log_static--e8f16ac90e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/log/entryAdded) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/log/entryadded/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/log/entryadded/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.log.entryAdded_event`

## Reference text

The `log.entryAdded` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`log`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/log) module fires when a new log entry is created in the browser, from either a console API call or an unhandled JavaScript error.

## Event data

The `params` field in the event notification is a log entry object. Based on the source of the log, the log entry object has different types: `"console"` or `"javascript"`. Each type may provide additional fields specific to that source.

### Common fields

All log entry objects include the following fields:

- `level`
  - : A string that indicates the severity of the log entry. It has one of the following values:
    - `"debug"`: A debug-level message (from [console.debug()](../web-api/Web-API-console-debug_static--489ffba8a2.md) or [console.trace()](https://developer.mozilla.org/en-US/docs/Web/API/console/trace_static)).
    - `"info"`: An informational message (from [console.log()](../web-api/Web-API-console-log_static--e8f16ac90e.md), [console.info()](../web-api/Web-API-console-info_static--00bbe7ac0d.md), and [other console methods](../web-api/Web-API-console--614132cbee.md) that don't produce a more specific level).
    - `"warn"`: A warning message (from [console.warn()](../web-api/Web-API-console-warn_static--55fc79a209.md)).
    - `"error"`: An error message (from [console.error()](../web-api/Web-API-console-error_static--3cb0cf764e.md) or [console.assert()](../web-api/Web-API-console-assert_static--977cf8b301.md)).
- `source`
  - : An object that identifies the [realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) where the log entry was created. It contains the following fields:
    - `realm`
      - : A string that contains the ID of the realm.
    - `context` *[optional]*
      - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) in which the log entry was created.
    - `userContext` *[optional]*
      - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in which the script-related event occurred.
- `stackTrace` *[optional]*
  - : An object that represents the JavaScript stack at the point the log entry was created.
    It contains the following field:
    - `callFrames`
      - : An array of zero or more stack-frame objects.
        Each object contains the following fields:
        - `columnNumber`
          - : A non-negative integer that contains the zero-based column number of the executed code.
        - `functionName`
          - : A string that contains the name of the executing function.
        - `lineNumber`
          - : A non-negative integer that contains the zero-based line number of the executed code.
        - `url`
          - : A string that contains the URL of the script.
- `text`
  - : A string that contains the log message or `null` if not available. For console entries, it is the concatenation of all stringified arguments joined by spaces, and for JavaScript errors, it is generally the error message.
    The exact format is browser-dependent, so don't rely on this value for assertions in tests.
- `timestamp`
  - : A non-negative integer that represents the time when the log entry was created, as milliseconds elapsed since the epoch ([Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)).
- `type`
  - : A string that identifies the source of the log entry. It has one of the following values:
    - `"console"`: Indicates that the log entry was generated from a call to a console API method (for example, [console.log()](../web-api/Web-API-console-log_static--e8f16ac90e.md), [console.warn()](../web-api/Web-API-console-warn_static--55fc79a209.md)). Log entry objects of this type include [additional fields](#console_log_entry_fields).
    - `"javascript"`: Indicates that the log entry was generated from an unhandled JavaScript error.

### `"console"` log entry fields

In addition to the [common fields](#common_fields), log entry objects with `"type": "console"` also include:

- `args`
  - : An array of objects that represent the arguments passed to the console method. Each object has a `type` field (such as `"string"`, `"number"`, `"boolean"`, or `"array"`) and optional `value`, `handle`, and `internalId` fields.
- `method`
  - : A string that contains the name of the console method that was called (for example, `"log"`, `"error"`, `"assert"`, `"debug"`, `"trace"`, `"warn"`).

## Examples

### Receiving an event for a console log

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `log.entryAdded` active, the browser sends a `log.entryAdded` event when a script evaluates `console.log("hello", [1, true, "foo"])`:

```json
{
  "type": "event",
  "method": "log.entryAdded",
  "params": {
    "type": "console",
    "method": "log",
    "source": {
      "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
      "context": "6B3D5B3A-6571-432B-8E96-E53B5C2ECBB5"
    },
    "args": [
      {
        "type": "string",
        "value": "hello"
      },
      {
        "type": "array",
        "value": [
          { "type": "number", "value": 1 },
          { "type": "boolean", "value": true },
          { "type": "string", "value": "foo" }
        ]
      }
    ],
    "level": "info",
    "text": "hello 1,true,foo",
    "timestamp": 1712345678901,
    "stackTrace": {
      "callFrames": [
        {
          "columnNumber": 8,
          "functionName": "",
          "lineNumber": 1,
          "url": "https://example.com/app.js"
        }
      ]
    }
  }
}
```

### Receiving an event for a console warning

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `log.entryAdded` active, the browser sends a `log.entryAdded` event when a script evaluates `console.warn("something went wrong")`:

```json
{
  "type": "event",
  "method": "log.entryAdded",
  "params": {
    "type": "console",
    "method": "warn",
    "source": {
      "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
      "context": "6B3D5B3A-6571-432B-8E96-E53B5C2ECBB5"
    },
    "args": [
      {
        "type": "string",
        "value": "something went wrong"
      }
    ],
    "level": "warn",
    "text": "something went wrong",
    "timestamp": 1712345678950,
    "stackTrace": {
      "callFrames": [
        {
          "columnNumber": 8,
          "functionName": "",
          "lineNumber": 1,
          "url": "https://example.com/app.js"
        }
      ]
    }
  }
}
```

### Receiving an event for an unhandled JavaScript error

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `log.entryAdded` active, the browser sends a `log.entryAdded` event when an unhandled JavaScript error occurs:

```json
{
  "type": "event",
  "method": "log.entryAdded",
  "params": {
    "type": "javascript",
    "level": "error",
    "source": {
      "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
      "context": "6B3D5B3A-6571-432B-8E96-E53B5C2ECBB5"
    },
    "text": "ReferenceError: undefinedVariable is not defined",
    "timestamp": 1712345679100,
    "stackTrace": {
      "callFrames": [
        {
          "columnNumber": 27,
          "functionName": "",
          "lineNumber": 3,
          "url": "https://example.com/app.js"
        },
        {
          "columnNumber": 18,
          "functionName": "",
          "lineNumber": 3,
          "url": "https://example.com/app.js"
        }
      ]
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/log/entryAdded)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/log/entryAdded)

## See also

- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command
- [`console`](../web-api/Web-API-console--614132cbee.md) API
