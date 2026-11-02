---
title: PackageLink — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PackageLink.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PackageLink

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Links a [DataModel](DataModel.md) instance to a corresponding asset in the cloud.


The purpose of the [PackageLink](PackageLink.md) object is to link a [DataModel](DataModel.md)
instance to a corresponding asset in the cloud. This improves flows for
collaboration, version control, and sharing for models. The
[PackageLink](PackageLink.md) instance will be a child of the root of the entire package
hierarchy.

[PackageLinks](PackageLink.md) are not creatable through
[Scripts](Script.md). They can only be added through interaction with Studio
and can only be parented to [Instances](Instance.md) that can be published
independently of [DataModel](DataModel.md) publish. The [PackageLink](PackageLink.md) instance
will always be the first child shown in the tree view, regardless of sorting.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### PackageLink.AutoUpdate

When this property is set to true, the package associated with the given
[PackageLink](PackageLink.md) automatically updates to the latest version.


When this property is set to true, the package associated with the given
[PackageLink](PackageLink.md) will be automatically updated to the latest version.
By default, this property is false upon creation of a package.

This property lets you decide if a given package should be automatically
updated to the latest version when entering a given place. The game
periodically checks for new updates while a place is open.

This property is visible and configurable in the Properties window in
Studio.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### PackageLink.Creator

The creator of the package asset.


The creator of the package asset.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AssetRead"]

### PackageLink.DefaultName

Engine-managed name of the package's root instance as it was last
published, kept as a baseline for detecting local name changes.


Managed by the engine and not writable from scripts. Stores the name of
the package's root instance as recorded when the package was last
published or synced. It defaults to an empty string and is populated from
the base root node's name.

This value is the as-published baseline the engine compares against the
current instance name to detect local name customizations and preserve
them during a three-way merge when the package is updated.


**Type:** string

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### PackageLink.PackageAssetName

The asset name of the package.


The asset name of the package.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AssetRead"]

### PackageLink.PackageContent

Read-only [Content](../datatypes/Content.md) URL for the model asset backing this package.


A read-only [Content](../datatypes/Content.md) that references the package's model asset.
The value is the same asset that [PackageLink.PackageId](PackageLink.md) points to,
expressed as a [Content](../datatypes/Content.md) URL rather than a `ContentId` string.
This property cannot be written from a [Script](Script.md).


**Type:** Content

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["AssetRead"]

### PackageLink.PackageId

The ID of the asset this package corresponds to.


The ID of the asset this package corresponds to.


**Type:** ContentId

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["AssetRead"]

### PackageLink.PermissionLevel

The package permission for the current Studio user.


The package permission for the current Studio user.


**Type:** PackagePermission

**Tags:** ["ReadOnly", "NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AssetRead"]

### PackageLink.SerializedDefaultAttributes

Engine-managed serialized snapshot of the attributes on the package's root
instance as it was last published, kept as a baseline for detecting local
attribute changes.


Managed by the engine and not writable from scripts. Stores a serialized
(binary) snapshot of the attributes on the package's root instance as
recorded when the package was last published or synced. It defaults to an
empty value and is populated from the base root node's serialized
attributes.

This snapshot is the as-published baseline for a three-way merge: the
engine compares the root instance's current attributes against it to
preserve local customizations when the package is updated.


**Type:** BinaryString

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### PackageLink.Status

The status of the package.


The status of the package. It can be one of the following statuses: Up To
Date, Changed, New Version Available, Changed + New Version Available.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AssetRead"]

### PackageLink.VersionNumber

Refers to a revision of a specific package.


This property refers to a revision of a specific package


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Link

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AssetRead"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#packagelink) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
