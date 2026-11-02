---
title: OpenCloudService:InvokeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/OpenCloudService/methods/OpenCloudService:InvokeAsync
owner: OpenCloudService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/OpenCloudService.yaml
source_sha256: cd2f05208388b264c9e2e3c4e5f7aaa43a010554754cf91a7d016c55d6a56b4a
member_sha256: 5b23c0964475d57ff0032085ead687cfc80aab9069b7ee1cc94cbc48fcbb9e55
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# OpenCloudService:InvokeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OpenCloudService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#opencloudservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "Deprecated"]`.

**Owner deprecation notice:**

This class is deprecated and should not be used for new work. Use
[HttpService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) instead and see the
[In-experience HTTP requests guide](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/http-service.md).

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
OpenCloudService:InvokeAsync(version: string, methodName: string, arguments: Dictionary, headers: Dictionary = nil) -> Dictionary
```

Deprecated. Dispatches a named Open Cloud call and returns its result.

Deprecated. Do not use for new work.

Dispatches a server-side Open Cloud call identified by `version` and
`methodName` with the given `arguments` and optional `headers`, and
returns the response dictionary.

### Deprecation notice

This method is deprecated. Do not use it for new work.

### Parameters

**version** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

API version string identifying the call surface.

**methodName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Name of the Open Cloud method to invoke.

**arguments** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of arguments forwarded with the call.

**headers** — `Dictionary`

Default field: `"nil"`.

Optional request headers dictionary.

### Returns

**Result 1** — `Dictionary`

A dictionary containing the response.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/OpenCloudService#InvokeAsync) · [Exact member record](../../../Records/Members/1a27d7bd49d6312923b8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
