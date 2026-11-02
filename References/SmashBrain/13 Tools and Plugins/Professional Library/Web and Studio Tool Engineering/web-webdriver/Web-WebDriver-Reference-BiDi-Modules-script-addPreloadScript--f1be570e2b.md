---
title: MDN — `script.addPreloadScript` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/addPreloadScript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1eead9fa8898665caf9a91ad54e9c9ec30296c6a9a38b14f642849f5fa652069
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1602
---

# MDN — `script.addPreloadScript` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/addPreloadScript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/addpreloadscript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/addpreloadscript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.script.addPreloadScript`

## Reference text

The `script.addPreloadScript` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module registers and configures a function to run before a new document's own scripts.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "script.addPreloadScript",
  "params": {
    "functionDeclaration": "() => { console.log('Document created'); }"
  }
}

/* With required and optional parameters */
{
  "method": "script.addPreloadScript",
  "params": {
    "arguments": [
      {
        "type": "channel",
        "value": {
          "channel": "readyStateChannel",
          "ownership": "root",
          "serializationOptions": {
            "includeShadowTree": "open",
            "maxDomDepth": 1,
            "maxObjectDepth": 2
          }
        }
      }
    ],
    "contexts": ["93ee5bd6-d256-4608-a002-9a8995cc0e5f"],
    "functionDeclaration": "(notify) => { notify(document.readyState); }",
    "sandbox": "myAutomationSandbox"
  }
}
```

### Parameters

The `params` field contains:

- `arguments` *[optional]*
  - : An array of objects that specifies the arguments passed to the [preload script](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
    The browser converts each object into a messaging function and passes them to the preload script in array order.
    Each call to one of these functions sends a [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) event to the subscribed client.
    If omitted or empty, the preload script is called without arguments.
    Each object contains the following fields:
    - `type`
      - : A string that has the value `channel`.
    - `value`
      - : An object that configures the [channel](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
        It contains the following fields:
        - `channel`
          - : A string that identifies the channel in the resulting [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) events.
        - `ownership` *[optional]*
          - : A string that specifies whether the browser keeps a reference to the object sent in each message so you can refer to it in subsequent commands.
            It can take one of the following values:
            - `none`: The browser does not keep a reference to the object, so the [`data`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message#data) field of the `script.message` event contains no `handle` field.
              This is the default.
            - `root`: The browser keeps the object alive and includes a `handle` field in the event's `data` field.
              You can pass the handle in the [`arguments`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) parameter of `script.callFunction` to work with the same object in another function.
              Release the handle when you no longer need it by using [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md).
              The browser also releases handles when the realm is destroyed.
        - `serializationOptions` *[optional]*
          - : An object that controls the amount of detail to include in the message data when the sent value is an object.
            It can contain the following fields:
            - `includeShadowTree` *[optional]*
              - : A string that specifies whether descendants of shadow roots are included in the message data when the sent value is a DOM node.
                It can take one of the following values:
                - `none`: Descendants of shadow roots are not included.
                  This is the default.
                - `all`: Descendants of both open shadow roots (accessible from JavaScript outside the root) and closed shadow roots (not accessible from JavaScript outside the root) are included.
                - `open`: Descendants of only open shadow roots are included.
            - `maxDomDepth` *[optional]*
              - : A non-negative integer, or `null` for unlimited, that specifies the number of levels of descendant nodes included in the message data.
                The default is `0`, which excludes descendants.
                This limit also applies to descendants of shadow roots included via `includeShadowTree`.
            - `maxObjectDepth` *[optional]*
              - : A non-negative integer, or `null` for unlimited, that specifies the number of levels of nested objects included in the message data.
                The default is `null`.
- `contexts` *[optional]*
  - : An array of one or more context ID strings that specifies the [top-level contexts](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) in which the script runs.
    The script also runs in the child contexts of those top-level contexts.
    This field cannot be used if [`userContexts`](#usercontexts) is specified.
    If both `contexts` and `userContexts` are omitted, the script runs in all contexts of the session.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `functionDeclaration`
  - : A string that contains the JavaScript source code for the function to call.
    The browser evaluates the string and calls the resulting function with the values specified in the [`arguments`](#arguments) parameter.
- `sandbox` *[optional]*
  - : A string that contains the name of the [sandbox realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) in which the script runs.
    The browser creates the sandbox realm if it doesn't already exist when the preload script runs.
    If omitted, the script runs in the document's default realm.
- `userContexts` *[optional]*
  - : An array of one or more user context ID strings that specifies the [user contexts](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in which the script runs.
    The script runs in every context that belongs to those user contexts, including contexts created later.
    This field cannot be used if [`contexts`](#contexts) is specified.
    User context IDs are returned by commands such as [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md).

### Return value

The `result` field in the response is an object with the following field:

- `script`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies the preload script.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown in any of the following cases:
    - A required parameter is missing, or a parameter has an invalid type.
    - Both [`contexts`](#contexts) and [`userContexts`](#usercontexts) are provided in the same request.
    - A context ID in [`contexts`](#contexts) refers to a child context instead of a top-level context.
- `no such frame`
  - : Thrown if no context with the specified ID in `contexts` is found.
- `no such user context`
  - : Thrown if no user context with the specified ID in `userContexts` is found.

## Description

A [preload script](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) runs when a new document is created in a context selected by the `contexts` or `userContexts` parameters.
If neither parameter is specified, the preload script runs in each new document created in any context of the session.
This includes child contexts, such as those created by [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements.
It runs before the document's own scripts.
Adding a preload script does not run it in existing documents.

The preload script remains registered until you remove it with [`script.removePreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-removePreloadScript--15787cc49b.md) or the session ends.

If the preload script fails because of a syntax error or a runtime exception, the browser reports the exception in the realm where it runs.
These failures are not included in the `script.addPreloadScript` response, and they don't prevent other preload scripts from running.

## Examples

### Logging each new document's URL

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Send the following message to register a preload script that logs the URL of each new document to the console:

```json
{
  "id": 1,
  "method": "script.addPreloadScript",
  "params": {
    "functionDeclaration": "() => { console.log('Document created:', location.href); }"
  }
}
```

The browser responds with the ID of the preload script as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "script": "d4b1a0f6-2a3c-4f7d-9e21-5c6b7a8d9e0f"
  }
}
```

When you subsequently navigate a context to a new document, the preload script logs the document's URL to the console before the document's own scripts run.

### Overriding an API in a context

Using the same connection and session as in the first example, assume you obtained a tab's context ID by using [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

Suppose a page uses [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) to check whether an offer has expired.
The offer expires on January 2, 2030, at midnight UTC.
You want to check that the page displays the expired state without waiting for the deadline to pass.
To simulate a time after the deadline, replace `Date.now()` with a function that returns the timestamp for January 3, 2030, at midnight UTC.

Send the following message to register this replacement as a preload script for new documents in that tab and its child contexts:

```json
{
  "id": 2,
  "method": "script.addPreloadScript",
  "params": {
    "contexts": ["93ee5bd6-d256-4608-a002-9a8995cc0e5f"],
    "functionDeclaration": "() => { Date.now = () => Date.UTC(2030, 0, 3); }"
  }
}
```

The browser responds with the ID of the preload script as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "script": "8f2c5d19-6b4e-4a80-b7c3-1d2e3f4a5b6c"
  }
}
```

After the registration succeeds, navigate the tab to the offer page by using [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md).
The preload script replaces `Date.now()` before the page's own scripts run, so when the page calls `Date.now()`, it receives a timestamp after the deadline.
This lets you test the page's behavior after the offer has expired.

### Getting data from a preload script

Using the same connection and session as in the first example, subscribe to [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) by using [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md).

Suppose you want the client to receive the document's URL when a tab navigates to `https://example.com/`.
Configure a channel named `newDocumentUrls` so the preload script can send the URL to the client.
The resulting `script.message` events include `newDocumentUrls` in their `channel` field, so the client can identify these URL reports.

Send the following message to register the preload script and configure the channel:

```json
{
  "id": 3,
  "method": "script.addPreloadScript",
  "params": {
    "arguments": [
      {
        "type": "channel",
        "value": {
          "channel": "newDocumentUrls"
        }
      }
    ],
    "functionDeclaration": "(report) => { report(window.location.href); }"
  }
}
```

The browser responds with the ID of the preload script as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {
    "script": "1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d"
  }
}
```

After the registration succeeds, navigate a tab to `https://example.com/`.
When the preload script runs in the new document, the browser passes a messaging function as its `report` argument.
Before the document's own scripts run, the preload script calls `report()` with the document's URL.
The client receives a [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) event containing the document's URL, the channel name `newDocumentUrls`, and the IDs of the source realm and context.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/addPreloadScript)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/addPreloadScript)

## See also

- [`script.removePreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-removePreloadScript--15787cc49b.md) command
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command
- [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) event
