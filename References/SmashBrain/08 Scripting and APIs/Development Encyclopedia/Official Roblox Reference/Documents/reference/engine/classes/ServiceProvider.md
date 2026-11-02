---
title: ServiceProvider — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ServiceProvider.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ServiceProvider

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServiceProvider.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A ServiceProvider is an abstract class, which stores, and provides certain
singleton classes, depending on what inherited class you are using its members
with.


A ServiceProvider is an abstract base class that manages a registry of
singleton service instances. The [DataModel](DataModel.md) (accessible in Lua as
`game`) is the primary ServiceProvider in an experience. Services are created
lazily the first time they are requested via
[ServiceProvider:GetService()](ServiceProvider.md) and remain available for the lifetime of
the DataModel.

You do not create ServiceProvider instances directly; instead you interact
with its members through the DataModel.


**Inherits:** [Instance](Instance.md)

**Descendants:** [DataModel](DataModel.md), [GenericSettings](GenericSettings.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Methods

### ServiceProvider:FindService

Returns the service specified by the given className if it's already
created, errors for an invalid name.


Returns the service with the given class name only if it has already been
created. Unlike [ServiceProvider:GetService()](ServiceProvider.md), this method does not
create the service when it does not yet exist; it returns `nil` instead.
If `className` is not a valid service name, the method throws an error.

This method is thread-safe and can be called from any thread context. It
is useful when you need to check whether a service is present without
triggering its initialization, for example during cleanup or conditional
logic that should not force service creation.


**Code Samples:** ["ServiceProvider-FindService1"]

**Parameters**

- className (`string`): The class name of the service to find.


**Returns**

- result (`Instance`): The service instance if it has already been created, or nil if the
service does not yet exist.


**Security:** None

**Thread Safety:** Safe

### ServiceProvider:GetService

Returns the service with the requested class name, creating it if it does
not exist.


Returns a service with the class name requested. When called with the name
of a service (such as [Debris](https://create.roblox.com/docs/reference/engine/classes/Debris.md%29) it will return the instance of that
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


**Code Samples:** ["ServiceProvider-GetService1"]

**Parameters**

- className (`string`): The class name of the requested service.


**Returns**

- result (`Instance`): An instance of the requested service.


**Security:** None

**Thread Safety:** Unsafe

### ServiceProvider:getService

**Parameters**

- className (`string`): 

**Returns**

- result (`Instance`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated function is a variant of
`Class.ServiceProvider:GetService()` which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

### ServiceProvider:service

**Parameters**

- className (`string`): 

**Returns**

- result (`Instance`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.ServiceProvider:GetService()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

## Events

### ServiceProvider.Close

Fires when the current place is exited.


Fires when the game instance is shutting down, immediately before services
and instances are torn down. On the server this occurs when the last
player leaves or the server is closed; on the client it fires when the
player leaves the experience.

Connect to this event to perform final cleanup such as saving player data
with [DataStoreService](DataStoreService.md). Handlers run synchronously — the engine
waits for all connected callbacks to return before proceeding with
shutdown.


**Code Samples:** ["ServiceProvider-Close1"]

**Security:** None

### ServiceProvider.ServiceAdded

Fired when a service is created.


Fires after a service is added to the DataModel. The `service` parameter
is the [Instance](Instance.md) of the newly added service. Because services are
created lazily (the first time [ServiceProvider:GetService()](ServiceProvider.md) is
called for them), this event lets you react to a service becoming
available without polling for it.


**Parameters**

- service (`Instance`): The instance of the service that was added.


**Security:** None

### ServiceProvider.ServiceRemoving

Fired when a service is about to be removed.


Fires just before a service is removed from the DataModel. The `service`
parameter is the [Instance](Instance.md) that is about to be removed. This event
fires during DataModel teardown, giving listeners a chance to disconnect
from the service or release references before the service is destroyed.


**Parameters**

- service (`Instance`): The Instance of the service that is about to be removed.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#serviceprovider) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
