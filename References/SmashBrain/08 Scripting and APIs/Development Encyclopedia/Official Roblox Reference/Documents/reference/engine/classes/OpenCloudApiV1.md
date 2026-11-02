---
title: OpenCloudApiV1 — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/OpenCloudApiV1.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudApiV1.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# OpenCloudApiV1

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/OpenCloudApiV1.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated Open Cloud API surface for in-experience cloud operations such as
user notifications.


Deprecated Open Cloud API class for in-experience cloud operations. Do not use
it for new work. Use [HttpService](HttpService.md) with the
[In-experience HTTP requests](../../../cloud-services/http-service.md)
workflow instead.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated", "Deprecated"]

**Deprecation Message:** This class is deprecated and should not be used for new work. Use
`Class.HttpService` instead and see the
[In-experience HTTP requests guide](../../../cloud-services/http-service.md).


**Memory Category:** Instances

## Methods

### OpenCloudApiV1:CreateModel

Creates and returns an `OpenCloudModel` container for a registered model
type name.


Deprecated. Creates and returns an `OpenCloudModel` container of the given
type name. The factory instantiates a model object that can hold Open
Cloud data structures (such as a user-notification payload) for use with
other [OpenCloudApiV1](OpenCloudApiV1.md) methods.

The `name` parameter must match a registered model type (for example,
`"UserNotification"`). The returned container wraps a typed model instance
whose properties are accessible from Luau via PascalCase keys.


**Parameters**

- name (`string`): The registered model type name (for example, `"UserNotification"`).


**Returns**

- result (`OpenCloudModel`): An `OpenCloudModel` container wrapping a typed model instance.


**Tags:** ["Deprecated", "CustomLuaState"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

### OpenCloudApiV1:CreateUserNotificationAsync

Deprecated method that attempted to send a user notification via Open
Cloud; always errors.


Deprecated. Attempted to send a notification to the specified user via the
Open Cloud Notifications API. Always errors with
`"API CreateUserNotificationAsync is not enabled."`

The `user` parameter is the target user identifier and `userNotification`
is an `OpenCloudModel` container (created via
[OpenCloudApiV1:CreateModel()](https://create.roblox.com/docs/reference/engine/classes/OpenCloudApiV1.md%29) populated with notification payload
fields.


**Parameters**

- user (`string`): The target user identifier.


- userNotification (`OpenCloudModel`): An `OpenCloudModel` container (from
[OpenCloudApiV1:CreateModel()](https://create.roblox.com/docs/reference/engine/classes/OpenCloudApiV1.md%29) populated with notification
payload fields.


**Returns**

- result (`OpenCloudModel`): Unused; the call always errors.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#opencloudapiv1) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
