---
title: MDN — Asynchronous
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Asynchronous
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c366c6c4c1d855d05050f0870de87883b56d57678f6a64ddc1e511c40a7897f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 385
---

# MDN — Asynchronous

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md) · [How to implement a promise-based API](../learn_web_development/Learn_web_development-Extensions-Async_JS-Implementing_a_promise---a74c1f050f.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Asynchronous) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/asynchronous/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/asynchronous/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The term **asynchronous** refers to two or more objects or events that do not exist or happen at the same time, that is, they are **not** [synchronous](https://developer.mozilla.org/en-US/docs/Glossary/synchronous). When multiple related things happen without any being dependent on the completion of previous happenings, they are asynchronous.

In computing, the word "asynchronous" is used in two major contexts, as explained below.

## In networking and communications

Asynchronous communication is a method of exchanging messages in which the sending, receiving, and processing of each message is not dependent on the sending, receipt, or processing of other messages. In asynchronous communication, each party receives and processes messages when convenient or possible to do so, rather than doing so immediately upon receipt. Additionally, messages may be sent without waiting for acknowledgement, with the understanding that if a problem occurs, the recipient will request corrections or otherwise handle the situation.

Email is a type of asynchronous human communication. A sender sends an email. The recipient reads the email and responds to it (or not) at their convenience, not necessarily right away. All parties can continue to send and receive messages at any time. Emails don't have to be scheduled in a particular sequence.

In asynchronous software, making a request, such as to a server, does not block other processes while waiting for the response. The software can continue performing other tasks. For example, in [promise-based APIs](../learn_web_development/Learn_web_development-Extensions-Async_JS-Implementing_a_promise---a74c1f050f.md), [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) objects are created for long operations. After the operation is complete, the promise is handled. With promises, the software doesn't have to wait for the operation to finish.

## In software design

Asynchronous software design expands upon the concept by building code that allows a program to ask that a task be performed alongside the original task (or tasks), without stopping to wait for the task to complete. When the secondary task is completed, the original task is notified using an agreed-upon mechanism so that it knows the work is done, and that the result, if any, is available.

There are a number of programming techniques for implementing asynchronous software. See the article [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md) for an introduction to them.

## See also

- [Learn: Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) (Learning Area)
- Related glossary terms:
  - [Synchronous](https://developer.mozilla.org/en-US/docs/Glossary/Synchronous)
