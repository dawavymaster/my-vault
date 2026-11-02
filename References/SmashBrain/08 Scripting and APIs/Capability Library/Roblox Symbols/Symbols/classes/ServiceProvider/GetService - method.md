---
title: ServiceProvider:GetService — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ServiceProvider/methods/ServiceProvider:GetService
owner: ServiceProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ServiceProvider.yaml
source_sha256: 9d69cf395ce1a1921d0983b3a856d084a5280d675fd8de146cfb0b72bf25e6b6
member_sha256: 845ccbf88f6cfe1e906fefc2fa0700e720529f028b2bfe86e166e4e611198a31
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ServiceProvider:GetService — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#serviceprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ServiceProvider:GetService(className: string) -> Instance
```

Returns the service with the requested class name, creating it if it does
not exist.

Returns a service with the class name requested. When called with the name
of a service (such as [Debris](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Debris.md)) it will return the instance of that
service. If the service does not yet exist it will be created and the new
service is returned. This is the only way to create some services, and can
also be used for services that have unusual names, e.g. RunService's name
is "Run Service".

Note:

- This function will return `nil` if the className parameter is an
  existing class, but the class is not a service.
- If you attempt to fetch a service that is present under another Object,
  an error will be thrown stating that the "singleton serviceName already
  exists".

### Parameters

**className** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The class name of the requested service.

### Returns

**Result 1** — `Instance`

An instance of the requested service.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ServiceProvider-GetService1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ServiceProvider#GetService) · [Exact member record](../../../Records/Members/0960332a23776407a4a2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
