---
title: Output — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/output.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/output.md
license: CC-BY-4.0 prose; MIT code samples
---

# Output

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/output.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Output** window, accessible from Studio's **Window** menu or **Script** tab toolbar, displays errors captured from running scripts, messages from Roblox Engine, messages from calls to `print()`, and errors from calls to `warn()`.

Plugins can interact with the **Output** window through [LogService](../reference/engine/classes/LogService.md) which can record and clear the window's contents. You can customize the output through the following elements:

[Upstream media: Sections of Output window indicated by lettered pointers](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Output-Window-Diagram.png)



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A.png)

	

	Filters output by type, such as **Error** or **Warning**.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B.png)

	

	Filters output by context, such as **Client**, **Server**, or **User Plugin**.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-C.png)

	

	Filters output by the text entered into the field, such as an object name.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-D.png)

	

	Clears all output messages from the window. This action has a shortcut of <kbd>Ctrl</kbd><kbd>K</kbd> on Windows or <kbd>⌘</kbd><kbd>K</kbd> on Mac.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-E.png)

	

	Controls the level of detail displayed for each output message.<ul><li>**Show Timestamp** &mdash; Shows a detailed timestamp in `HH:MM:SS.SSS` format.</li><li>**Show Context** &mdash; Shows the message context, such as **Client** or **Server**.</li><li>**Show Source** &mdash; If applicable, shows the associated script name and line number.</li><li>**Show Tables Expanded by Default** &mdash; For outputted tables, contents are expanded by default.</li><li>**Show Memory Address for Expandable Tables** &mdash; For expandable tables, shows the internal memory address, such as `0xb4f0417581144ec5`.</li><li>**Log Mode** &mdash; Simplifies output by removing options, such as expandable trees.</li></ul>

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
