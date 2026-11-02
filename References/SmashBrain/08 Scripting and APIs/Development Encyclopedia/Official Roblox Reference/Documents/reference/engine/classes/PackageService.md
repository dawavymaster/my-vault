---
title: PackageService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PackageService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PackageService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Manages Roblox Studio packages, tracking their metadata and versions and
handling updates to package contents.


[PackageService](PackageService.md) manages packages in Roblox Studio. A package is a
reusable asset built from an instance tree that keeps a link back to its
source asset so changes can be published to and pulled from every place that
uses it.

The service tracks lightweight metadata for each package, including its latest
published version number, the creator's identity, and the current user's
access permissions. It also drives operations on package contents: requesting
and loading a package's instances, checking whether a package has been
modified relative to its published version, and updating a package tree to a
newer version or reverting it to its published state.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
