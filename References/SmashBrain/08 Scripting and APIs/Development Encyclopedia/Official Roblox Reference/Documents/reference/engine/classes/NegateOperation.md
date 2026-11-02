---
title: NegateOperation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NegateOperation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NegateOperation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NegateOperation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NegateOperation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Result of a part that has been negated for use in solid modeling.


A **NegateOperation** is the result of a part that has been negated through
Studio's solid modeling **Negate** tool.

A negated part turns pink and translucent as an indicator of its state. If the
negated part is then unioned with a normal part using the **Union** tool,
sections where the negated part overlaps the normal part will be cut out.

Note that you can undo part negation by selecting the negated part and
clicking **Negate** again.

See [Solid Modeling](../../../parts/solid-modeling.md) to learn more about
Studio's solid modeling tools and methods.


**Inherits:** [PartOperation](PartOperation.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
