---
title: HttpService:GetSecret — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HttpService/methods/HttpService:GetSecret
owner: HttpService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HttpService.yaml
source_sha256: ad954b84482e5a4f7af6fbd112a17cf3b497dd97c8430756b97e05382d483ee6
member_sha256: 8ce4856ac943c7a3cdad18753ad8c5cdc9b031ca5349cb1b537783c7ba3b6d77
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HttpService:GetSecret — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#httpservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HttpService:GetSecret(key: string) -> Secret
```

Returns a [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md) from the secrets store.

This method returns a value previously added to the secrets store for the
experience. The secret content is not printable and not available when the
experience runs locally.

The returned [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md) can be transformed using built-in methods
such as [Secret:AddPrefix()](../../datatypes/Secret/AddPrefix%20-%20method.md). It is expected to be sent as a part
of an HTTP request.

For more information, see the
[usage guide](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/secrets.md).

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the secret to fetch, matching the identifier under which
it was added to the experience's secrets store.

### Returns

**Result 1** — `Secret` — [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md)

A [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md) wrapping the stored value associated with `key`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HttpService#GetSecret) · [Exact member record](../../../Records/Members/a76c0d07c638c56a1505.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
