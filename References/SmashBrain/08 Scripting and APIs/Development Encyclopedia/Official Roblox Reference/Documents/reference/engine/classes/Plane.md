---
title: Plane — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Plane.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plane.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Plane

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plane.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Constrains Attachment0 and Attachment1 such that both points lie in a plane
with origin at Attachment0's position and unit normal vector equal to
Attachment0's primary axis.


Constrains Attachment0 and Attachment1 such that both points lie in a plane
defined by Attachment0. The plane origin is at Attachment0 and the plane unit
normal is the primary axis of Attachment0. This means that Attachment0 and
Attachment1 will move to a position/orientation such that the distance between
Attachment1 and Attachment0, projected onto the Plane unit normal, is zero.


**Inherits:** [PlaneConstraint](PlaneConstraint.md)

**Tags:** ["Deprecated"]

**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
