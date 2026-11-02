---
title: DialogChoice — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DialogChoice.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DialogChoice.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DialogChoice

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DialogChoice.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to craft the further choices available to players who have started a
dialog conversation with an NPC.


Used to craft the further choices available to players who have started a
dialog conversation with an NPC.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### DialogChoice.GoodbyeChoiceActive

Toggles whether the goodbye option will be displayed.


Toggles whether the goodbye option will be displayed. If true, the dialog
will display the content of [DialogChoice.GoodbyeDialog](DialogChoice.md) as the last
option after other dialog choices. Clicking on the goodbye option will
exit the dialog.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### DialogChoice.GoodbyeDialog

Sets the sentence that the dialog will show to the player when the chat
ends.


Sets the sentence that the dialog will show to the player when the chat
ends


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### DialogChoice.ResponseDialog

Sets what the NPC will say when the player chooses this DialogChoice.


Sets what the NPC will say when the player chooses this DialogChoice.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### DialogChoice.UserDialog

Sets what the player will say when they choose this DialogChoice.


Sets what the player will say when they choose this DialogChoice.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#dialogchoice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
