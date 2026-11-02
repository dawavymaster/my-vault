---
title: CompletionAcceptanceBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CompletionAcceptanceBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionAcceptanceBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompletionAcceptanceBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionAcceptanceBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how the Script Editor inserts or replaces text when an autocomplete
suggestion is accepted with Enter or Tab.


Controls how the Script Editor treats existing text **after** the cursor when
you accept an autocomplete suggestion with Enter or Tab. Accepting a
completion always replaces the typed prefix **before** the cursor. The active
value is stored in [Studio.AutocompleteAcceptanceBehavior](../classes/Studio.md), which
defaults to [CompletionAcceptanceBehavior.InsertOnEnterReplaceOnTab](CompletionAcceptanceBehavior.md).


## Items

### Insert

Accepting a completion with either Enter or Tab inserts the suggestion
without replacing existing text after the cursor.


**Value:** 0

### Replace

Accepting a completion with either Enter or Tab replaces existing text
after the cursor with the full suggestion text.


**Value:** 1

### ReplaceOnEnterInsertOnTab

Pressing Enter replaces existing text after the cursor; pressing Tab
inserts without replacing text after the cursor.


**Value:** 2

### InsertOnEnterReplaceOnTab

Pressing Enter inserts without replacing text after the cursor; pressing
Tab replaces text after the cursor. This is the default of
[Studio.AutocompleteAcceptanceBehavior](../classes/Studio.md).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
