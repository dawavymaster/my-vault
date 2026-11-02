---
title: 'MDN — IDBTransaction: durability property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 847fd322f22e08aae26eb0b4b1c4dfd02a86a95ffe7fa4654d11cb264430e67c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — IDBTransaction: durability property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IDBDatabase: transaction() method](Web-API-IDBDatabase-transaction--e994a09e82.md) · [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbtransaction/durability/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/idbtransaction/durability/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IDBTransaction.durability`

## Reference text

*[secure context required]*

The **`durability`** read-only property of the [IDBTransaction](Web-API-IDBTransaction--344b88fbb7.md) interface returns the durability hint the transaction was created with.
This is a hint to the user agent of whether to prioritize performance or durability when committing the transaction.

The value of this property is defined in the [`options.durability`](Web-API-IDBDatabase-transaction--e994a09e82.md) parameter when creating a transaction using [IDBDatabase.transaction()](Web-API-IDBDatabase-transaction--e994a09e82.md).

## Value

Any of the following literal [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md):

- `"strict"`
  - : The user agent may consider that the transaction has successfully committed only after verifying that all outstanding changes have been successfully written to a persistent storage medium.
- `"relaxed"`
  - : The user agent may consider that the transaction has successfully committed as soon as all outstanding changes have been written to the operating system, without subsequent verification.
- `"default"`
  - : The user agent should use its default durability behavior for the storage bucket.
    This is the default for transactions if not otherwise specified.

## Examples

For a full working example, see our [To-do Notifications](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) app ([view example live](https://mdn.github.io/dom-examples/to-do-notifications/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability)
