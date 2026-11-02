---
title: FormFactorPart — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FormFactorPart.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FormFactorPart.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FormFactorPart

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FormFactorPart.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The FormFactorPart class is an abstract class. It inherits from the BasePart
class and adds the FormFactor property to classes that inherit from it.


The FormFactorPart class is an abstract class. It inherits from the
[BasePart](BasePart.md) class and adds the [FormFactorPart.FormFactor](FormFactorPart.md) property
to classes that inherit from it.


**Inherits:** [BasePart](BasePart.md)

**Descendants:** [Part](Part.md), [WedgePart](WedgePart.md)

**Tags:** ["NotCreatable"]

**Deprecation Message:** This class has been deprecated along with the
`Class.FormFactorPart.FormFactor` property.


**Memory Category:** Instances

## Properties

### FormFactorPart.FormFactor

This used to specify a grid constraint of the part's size. No longer does
anything.


**Type:** FormFactor

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property has been deprecated and should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Part

**Serialization:** {"can_load": true, "can_save": false}

### FormFactorPart.formFactor

Determines how a part acts when resized and the values that which its size
can take.


**Type:** FormFactor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property has been deprecated and should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Part

**Serialization:** {"can_load": true, "can_save": false}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
