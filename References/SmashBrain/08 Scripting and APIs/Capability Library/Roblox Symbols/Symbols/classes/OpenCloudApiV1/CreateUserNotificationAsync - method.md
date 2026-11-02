---
title: OpenCloudApiV1:CreateUserNotificationAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/OpenCloudApiV1/methods/OpenCloudApiV1:CreateUserNotificationAsync
owner: OpenCloudApiV1
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/OpenCloudApiV1.yaml
source_sha256: 29f44f05191cdef6590c6c8593b848dd3906bc3178c7d751220548f9d427d9b8
member_sha256: cb8dfec32f4fb66e485da631d1b2f5e35eb506049a979326715790206b420603
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudApiV1.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# OpenCloudApiV1:CreateUserNotificationAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OpenCloudApiV1.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#opencloudapiv1) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated", "Deprecated"]`.

**Owner deprecation notice:**

This class is deprecated and should not be used for new work. Use
[HttpService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) instead and see the
[In-experience HTTP requests guide](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/http-service.md).

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
OpenCloudApiV1:CreateUserNotificationAsync(user: string, userNotification: OpenCloudModel) -> OpenCloudModel
```

Deprecated method that attempted to send a user notification via Open
Cloud; always errors.

Deprecated. Attempted to send a notification to the specified user via the
Open Cloud Notifications API. Always errors with
`"API CreateUserNotificationAsync is not enabled."`

The `user` parameter is the target user identifier and `userNotification`
is an `OpenCloudModel` container (created via
[OpenCloudApiV1:CreateModel()](CreateModel%20-%20method.md)) populated with notification payload
fields.

### Deprecation notice

This method is deprecated. Do not use it for new work.

### Parameters

**user** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The target user identifier.

**userNotification** — `OpenCloudModel`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An `OpenCloudModel` container (from
[OpenCloudApiV1:CreateModel()](CreateModel%20-%20method.md)) populated with notification
payload fields.

### Returns

**Result 1** — `OpenCloudModel`

Unused; the call always errors.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudApiV1.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/OpenCloudApiV1#CreateUserNotificationAsync) · [Exact member record](../../../Records/Members/ba4b4e366a6860f10f18.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
