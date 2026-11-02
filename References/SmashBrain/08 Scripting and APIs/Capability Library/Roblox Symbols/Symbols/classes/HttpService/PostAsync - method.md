---
title: HttpService:PostAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HttpService/methods/HttpService:PostAsync
owner: HttpService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HttpService.yaml
source_sha256: ad954b84482e5a4f7af6fbd112a17cf3b497dd97c8430756b97e05382d483ee6
member_sha256: ad18a11e90d3a06c04e04cd644b44cafee930cacd314a9a6990cd43910e752c7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HttpService:PostAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#httpservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HttpService:PostAsync(url: Variant, data: string, content_type: HttpContentType = ApplicationJson, compress: boolean = False, headers: Variant) -> string
```

Sends an HTTP `POST` request.

This method sends an HTTP `POST` request. It functions similarly to
[RequestAsync()](RequestAsync%20-%20method.md) except that it accepts
HTTP request parameters as method parameters instead of a single
dictionary and returns only the body of the HTTP response. Generally, this
method is useful only as a shorthand and
[RequestAsync()](RequestAsync%20-%20method.md) should be used in most
cases.

When `true`, the `compress` parameter controls whether a large request
body is compressed using **gzip**.

The `url` parameter also accepts a [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md) value — use
[GetSecret](GetSecret%20-%20method.md) combined with
[AddPrefix](../../datatypes/Secret/AddPrefix%20-%20method.md) and
[AddSuffix](../../datatypes/Secret/AddSuffix%20-%20method.md)to safely embed secret credentials
(such as API keys) directly in the URL without exposing their values.

### Parameters

**url** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The destination address for the data.

**data** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The data being sent.

**content_type** — `HttpContentType` — [HttpContentType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HttpContentType.md)

Default field: `"ApplicationJson"`.

Modifies the value in the `Content-Type` header sent with the request.

**compress** — `boolean`

Default field: `false`.

Determines whether the data is compressed (**gzipped**) when sent.

**headers** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Used to specify some HTTP request headers.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The HTTP response sent back indicating the request result.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "HttpService-Pastebin"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HttpService#PostAsync) · [Exact member record](../../../Records/Members/a276c01af9d76f58279f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
