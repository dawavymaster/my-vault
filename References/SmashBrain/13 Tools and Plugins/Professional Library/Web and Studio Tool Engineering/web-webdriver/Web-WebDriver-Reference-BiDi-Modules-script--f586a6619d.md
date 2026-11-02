---
title: MDN — script module
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db170762bb4be108da847c34c3d90c520b44cf4273bc6ff84f33888d78d028f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 871
---

# MDN — script module

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [JavaScript execution model](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`script.addPreloadScript` command](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md) · [`script.callFunction` command](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`
- browser-compat: `webdriver.bidi.script`

## Reference text

The **`script`** module contains commands and events for executing JavaScript and managing realms in the browser.

## Realms

JavaScript code runs in an execution environment called a [realm](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md), which has its own global object, such as [Window](../web-api/Web-API-Window--0813be973f.md) for a document.
Normally, a document has one realm, but it can have an additional realm for each of the workers and worklets it owns.

In WebDriver BiDi, each realm has a unique string identifier called a realm ID.
Each [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) (a tab or an iframe) has at least one realm.

### Types of realms

WebDriver BiDi defines the following realm type values, grouped by execution environment:

- `"window"` represents document realms, including [sandbox realms](#sandbox_realms).
- `"dedicated-worker"`, `"shared-worker"`, and `"service-worker"` represent the corresponding worker realms.
  `"worker"` represents any other worker realm.
- `"audio-worklet"` and `"paint-worklet"` represent the corresponding worklet realms.
  `"worklet"` represents any other worklet realm.

### Identifying realms

You can identify a realm in one of the following ways:

- By using its realm ID.
- By using the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) that contains it, since each context has a realm for its active document.

Worker and worklet realms have no context ID, so you can identify them only by their realm ID.

Commands such as [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) and [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) take a `target` parameter that accepts either a realm ID or a context ID.
When you pass a context ID, the script runs in the realm of the active document of that context.

Each cross-document navigation loads a new document with a new realm, so a realm ID from before the navigation is no longer valid.

### Sandbox realms

In WebDriver BiDi, a sandbox realm is a named realm that you create in a context.

By default, a script that you evaluate in a context runs in the realm of the active document.
This means that your script can accidentally change the globals that the page relies on, and the page can read or change the variables that your script defines.

A sandbox realm avoids this.
It has its own global object, separate from that of the active document and from that of every other sandbox realm in that context.
Scripts inside it can access the same DOM as the page's scripts, but they are not affected by changes the page makes to built-in objects and DOM APIs.
Variables defined by scripts inside a sandbox realm cannot be accessed by the page's scripts.

There is no separate command for creating a sandbox realm. You create one by passing a sandbox name alongside a context ID in the `target` parameter of the [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) or [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) command.
The browser creates the sandbox realm the first time you use that name in that context.
Each combination of a context and a sandbox name has one realm, so the same sandbox name in two contexts gives you two separate realms.

### How realms differ

Realms differ in their access to the DOM, in their isolation from the page's scripts, and in how you identify them:

| Realm                        | Access to DOM | Isolated from the page's scripts | How you identify it                         |
| ---------------------------- | ------------- | -------------------------------- | ------------------------------------------- |
| Realm of the active document | Yes           | No                               | Realm ID or context ID                      |
| Sandbox realm                | Yes           | Yes                              | Realm ID, or context ID with a sandbox name |
| Worker or worklet realm      | No            | Yes                              | Realm ID only                               |

## Preload scripts

In WebDriver BiDi, a preload script is a function that runs automatically before a new document's own scripts.
Registering a preload script does not run it in existing documents.

You can use a preload script to replace or monitor web platform APIs before the page uses them.
For example, you can monitor calls to [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) to record requests made through that API from the page's first script onward.

By default, the function runs in the new document's realm.
You can specify a sandbox name to run it in a [sandbox realm](#sandbox_realms) instead.

## Channels

Preload scripts and functions called with the `script.callFunction` command can send data to subscribed clients via channels.
You configure channels through the `arguments` parameter of [`script.addPreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md) or [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md).

## Commands

- [`script.addPreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md)
- [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md)
- [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md)
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md)
- [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md)
- [`script.removePreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-removePreloadScript--15787cc49b.md)

## Events

- [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md)
- [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script)
