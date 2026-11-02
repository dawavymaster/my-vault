---
title: User — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/User.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# User

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a user's domain-scoped identity within a specific domain.


The **User** data type represents a user's scoped identity within a specific
domain, such as an experience or OAuth application. It encapsulates a domain
user ID alongside the domain metadata that uniquely identifies that user
within that domain.

Unlike a numeric user ID alone, a [User](User.md) value carries its domain
context, making it unambiguous across experiences and apps. It is the standard
identifier for referencing users in new experience code and is available from
[Player.User](../classes/Player.md).

#### Domain User IDs

User IDs on Roblox are **domain-scoped**: a single account has a unique domain
user ID for each experience or app it interacts with. This ensures that user
activity in one experience cannot be correlated with activity in another by a
third party using the user ID alone.

A domain user ID is an integer that is unique within a given domain
(identified by [DomainType](../enums/DomainType.md) and domain ID). Domain user IDs are
guaranteed not to collide with existing global user IDs.

#### Serialization

[User](User.md) supports round-trip string serialization via
[ToString()](User.md) and
[fromString()](User.md). A [User](User.md) serialized with
`ToString()` and deserialized with `fromString()` produces an identical value.
The encoded string is stable, URL-safe, and compact. Use it when persisting or
transmitting user identity across systems.

#### Users vs. Players

A [User](User.md) represents persistent identity, not live server presence. It
can reference any account in the domain, whether or not that user is currently
connected. Use [Player](../classes/Player.md) when you need the in-server instance.


**Code Samples:** ["User-Overview"]

## Constructors

### User.fromId

Creates a [User](User.md) from a domain user ID within the current
experience.


Creates a new [User](User.md) from the given domain user ID, using the
current experience as the domain. The ID must be a valid domain user ID
(above the global user ID range).


**Parameters**

- domainUserId (`int64`): The domain-scoped user ID to construct the User from. Must be above
the global user ID range.


**Code Samples:** ["User-fromId"]

### User.fromString

Creates a [User](User.md) from its serialized string form.


Deserializes a [User](User.md) from a string previously produced by
[ToString()](User.md).


**Parameters**

- userString (`string`): A string previously produced by [ToString()](User.md).


**Code Samples:** ["User-fromString"]

## Properties

### User.Id

The domain user ID, unique within this domain.


The domain user ID for this user within the associated domain. This is an
integer that uniquely identifies the user within the specific domain type
and domain ID combination.


**Type:** int64

### User.DomainType

The type of domain that this domain user ID belongs to.


The [DomainType](../enums/DomainType.md) that identifies the kind of domain this domain user
ID belongs to. Currently supported values are [DomainType.EXPERIENCE](../enums/DomainType.md)
and [DomainType.OAUTH](../enums/DomainType.md).


**Type:** DomainType

### User.DomainId

The identifier of the specific domain instance.


The identifier of the specific domain instance that this user ID is scoped
to. For [DomainType.EXPERIENCE](../enums/DomainType.md), this is the universe ID. For
[DomainType.OAUTH](../enums/DomainType.md), this is the application ID.


**Type:** int64

## Methods

### User:ToString

Serializes this [User](User.md) into a stable string representation.


Serializes this [User](User.md) into a string that encodes the domain
type, domain ID, and domain user ID. The result is stable, URL-safe, and
compact. Use this when storing or transmitting user identity.

The string can be converted back to a [User](User.md) via
[fromString()](User.md).


**Returns**

- result (`string`): A stable, URL-safe encoded string representing the domain type, domain
ID, and domain user ID that can be deserialized back with
[fromString()](User.md).


**Code Samples:** ["User-ToString"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#user) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
