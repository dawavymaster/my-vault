---
title: MDN — JSON type representation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/JSON_type_representation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98f6882e924ec7589b1a237d2456cb8bbb14d17284be32eb582120456647015f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — JSON type representation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](Glossary-Base64--04edb03913.md) · [PublicKeyCredential: parseCreationOptionsFromJSON() static method](../web-api/Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md) · [PublicKeyCredential: toJSON() method](../web-api/Web-API-PublicKeyCredential-toJSON--7d61c5da5d.md) · [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md) · [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/JSON_type_representation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/json_type_representation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/json_type_representation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

[JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) is a convenient and widely used format for serializing objects, arrays, numbers, strings, booleans, and null.
[JSON does not support all data types allowed by JavaScript](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), which means that JavaScript objects that use these incompatible types cannot be directly serialized to JSON.

The _JSON type representation_ of a JSON-incompatible object is an equivalent JavaScript object with properties encoded such that the information _can_ be serialized to JSON.
This typically has the same properties as the original object for compatible data types, while incompatible properties are converted/serialized to compatible types.
For example, buffer properties in the original object might be [base64url](Glossary-Base64--04edb03913.md)-encoded to strings in the JSON-type representation.

An object that cannot automatically be serialized to JSON using the [`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) method can define an instance method named `toJSON()` that returns the _JSON-type representation_ of the original object.
[`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) will then use `toJSON()` to get the object to stringify, instead of the original object.
[`PublicKeyCredential.toJSON()`](../web-api/Web-API-PublicKeyCredential-toJSON--7d61c5da5d.md) and [`Performance.toJSON()`](https://developer.mozilla.org/en-US/docs/Web/API/Performance/toJSON) are examples of this approach.

A JSON string serialized in this way can be deserialized back to the _JSON-type representation_ object using [`JSON.parse()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md).
It is common to provide a converter method, such as [PublicKeyCredential.parseCreationOptionsFromJSON()](../web-api/Web-API-PublicKeyCredential-parseCreationOptionsFromJSON_static--324ad0f798.md), to convert the _JSON-type representation_ back to the original object.
