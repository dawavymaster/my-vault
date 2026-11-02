---
title: TextFilterContext — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/TextFilterContext.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextFilterContext.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextFilterContext

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/TextFilterContext.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether text submitted to [TextService:FilterStringAsync()](../classes/TextService.md) or
[TextService:FilterAndTranslateStringAsync()](../classes/TextService.md) is intended for a public
or private audience, controlling the strictness of the text filtering backend.


Indicates whether text submitted to [TextService:FilterStringAsync()](../classes/TextService.md) or
[TextService:FilterAndTranslateStringAsync()](../classes/TextService.md) is intended for a public
or private audience, controlling the strictness of the text filtering backend.


## Items

### PublicChat

Indicates the string will be visible to all players or a broad public
audience, applying the strictest level of text filtering.


**Value:** 1

### PrivateChat

Indicates the string is part of a private conversation between specific
users, applying filtering appropriate for one-to-one or small-group
exchanges.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
