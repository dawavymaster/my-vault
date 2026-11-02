---
title: ServiceProvider:FindService — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ServiceProvider/methods/ServiceProvider:FindService
owner: ServiceProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ServiceProvider.yaml
source_sha256: 9d69cf395ce1a1921d0983b3a856d084a5280d675fd8de146cfb0b72bf25e6b6
member_sha256: 6cda2bf3a504148241bdd97cda32e5a618ddb3bb24c4692497c13b96d0e1c65a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ServiceProvider:FindService — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#serviceprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ServiceProvider:FindService(className: string) -> Instance
```

Returns the service specified by the given className if it's already
created, errors for an invalid name.

Returns the service with the given class name only if it has already been
created. Unlike [ServiceProvider:GetService()](GetService%20-%20method.md), this method does not
create the service when it does not yet exist; it returns `nil` instead.
If `className` is not a valid service name, the method throws an error.

This method is thread-safe and can be called from any thread context. It
is useful when you need to check whether a service is present without
triggering its initialization, for example during cleanup or conditional
logic that should not force service creation.

### Parameters

**className** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The class name of the service to find.

### Returns

**Result 1** — `Instance`

The service instance if it has already been created, or nil if the
service does not yet exist.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ServiceProvider-FindService1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ServiceProvider#FindService) · [Exact member record](../../../Records/Members/d072975dcd83c330d7de.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
