---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/ui/clipping.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/clipping.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/clipping.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

By default, [GuiObject](../../reference/engine/classes/GuiObject.md) containers **clip** their content (descendant [GuiObjects](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29) through the [ClipsDescendants](../../reference/engine/classes/GuiObject.md) boolean. If you want descendants to appear outside of a container's bounds, simply set [ClipsDescendants](../../reference/engine/classes/GuiObject.md) to `false`.





	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/ClipsDescendants-On.png)
		
[ClipsDescendants](../../reference/engine/classes/GuiObject.md) = `true`

	





	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/ClipsDescendants-Off.png)
		
[ClipsDescendants](../../reference/engine/classes/GuiObject.md) = `false`

	






Importantly, [StarterGui.ClipsDescendantsSupportsRotation](../../reference/engine/classes/StarterGui.md) must be `true` for clipping to work on **rotated** descendants (non‑zero [Rotation](https://create.roblox.com/docs/reference/engine/classes/GuiObject.md%29) within the container. However, clipping **by** a rotated container (clipping container itself is rotated) or by rounded corners ([UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner.md%29) is not supported. If you need clipping on rotated or rounded containers, consider [CanvasGroup](../../reference/engine/classes/CanvasGroup.md).





	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Clipping-Descendants-Rotated.png)
		
[ClipsDescendants](../../reference/engine/classes/GuiObject.md) = `true`
[Rotation](../../reference/engine/classes/GuiObject.md) = `0`

	





	

	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Clipping-Parent-Rotated.png)
		
[ClipsDescendants](../../reference/engine/classes/GuiObject.md) = `true`
[Rotation](../../reference/engine/classes/GuiObject.md) = `10`

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
