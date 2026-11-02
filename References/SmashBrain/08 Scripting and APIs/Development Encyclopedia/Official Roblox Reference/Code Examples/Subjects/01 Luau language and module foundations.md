---
title: "01 Luau language and module foundations"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 01 Luau language and module foundations

Read for language semantics, tables, functions, scope and module boundaries before adapting a larger system. Short fragments are often successive teaching stages, not standalone modules.

These are imported documentation fragments, not reviewed implementations. State the input/output contract, trace one edge case, and compare the containing guide before combining examples.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

230 unique files are reachable through 231 source occurrences in 24 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### luau/comments.md

[Read the containing document](../../Documents/luau/comments.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/c7/comments--c712001bdb09bd3279f3.luau) · [all provenance](../Snippets/c7/comments--c712001bdb09bd3279f3.provenance.json) — Single-line comments
- [Fence 2 — 8 lines](../Snippets/14/comments--1484bf6efbc08d3964e8.luau) · [all provenance](../Snippets/14/comments--1484bf6efbc08d3964e8.provenance.json) — Block comments
- [Fence 3 — 3 lines](../Snippets/fb/comments--fb3063c0f58c61e41725.luau) · [all provenance](../Snippets/fb/comments--fb3063c0f58c61e41725.provenance.json) — Block comments
- [Fence 4 — 6 lines](../Snippets/e3/comments--e3431a393c269384a930.luau) · [all provenance](../Snippets/e3/comments--e3431a393c269384a930.provenance.json) — Comment directives
- [Fence 5 — 3 lines](../Snippets/40/comments--4028cf37d91e67a7884d.luau) · [all provenance](../Snippets/40/comments--4028cf37d91e67a7884d.provenance.json) — To-do comments

### luau/control-structures.md

[Read the containing document](../../Documents/luau/control-structures.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/73/control-structures--73ac5e77e1b0add9068b.luau) · [all provenance](../Snippets/73/control-structures--73ac5e77e1b0add9068b.provenance.json) — If statements
- [Fence 2 — 22 lines](../Snippets/ca/control-structures--caa17284a22ba286fe49.luau) · [all provenance](../Snippets/ca/control-structures--caa17284a22ba286fe49.provenance.json) — While loops
- [Fence 3 — 12 lines](../Snippets/a0/control-structures--a00f9943e6ddc5f4ba6b.luau) · [all provenance](../Snippets/a0/control-structures--a00f9943e6ddc5f4ba6b.provenance.json) — Infinite loops
- [Fence 4 — 21 lines](../Snippets/ba/control-structures--badb460892b0e55d846e.luau) · [all provenance](../Snippets/ba/control-structures--badb460892b0e55d846e.provenance.json) — Repeat loops
- [Fence 5 — 31 lines](../Snippets/9a/control-structures--9a48fe45a697e5588518.luau) · [all provenance](../Snippets/9a/control-structures--9a48fe45a697e5588518.provenance.json) — Numeric for loops
- [Fence 6 — 3 lines](../Snippets/d4/control-structures--d49523fda7b78bb319af.luau) · [all provenance](../Snippets/d4/control-structures--d49523fda7b78bb319af.provenance.json) — Generalized iteration
- [Fence 7 — 29 lines](../Snippets/35/control-structures--3545669429d2ce504b4f.luau) · [all provenance](../Snippets/35/control-structures--3545669429d2ce504b4f.provenance.json) — Generalized iteration
- [Fence 8 — 12 lines](../Snippets/4d/control-structures--4db3e49f68cd571a38b9.luau) · [all provenance](../Snippets/4d/control-structures--4db3e49f68cd571a38b9.provenance.json) — Arrays
- [Fence 9 — 20 lines](../Snippets/1c/control-structures--1c3097daf17db4c56bc9.luau) · [all provenance](../Snippets/1c/control-structures--1c3097daf17db4c56bc9.provenance.json) — Dictionaries
- [Fence 10 — 23 lines](../Snippets/15/control-structures--1501d597b0e73af9086a.luau) · [all provenance](../Snippets/15/control-structures--1501d597b0e73af9086a.provenance.json) — Break loops
- [Fence 11 — 9 lines](../Snippets/ce/control-structures--ce5b096ea506ea8938fb.luau) · [all provenance](../Snippets/ce/control-structures--ce5b096ea506ea8938fb.provenance.json) — Continue loops

### luau/enums.md

[Read the containing document](../../Documents/luau/enums.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/7e/enums--7e824d190dcc47e5eb21.luau) · [all provenance](../Snippets/7e/enums--7e824d190dcc47e5eb21.provenance.json) — Enum items
- [Fence 2 — 3 lines](../Snippets/ea/enums--ea2522dac5310c7e04dc.luau) · [all provenance](../Snippets/ea/enums--ea2522dac5310c7e04dc.provenance.json) — Data type
- [Fence 3 — 8 lines](../Snippets/8c/enums--8cdefe659147ec5e8990.luau) · [all provenance](../Snippets/8c/enums--8cdefe659147ec5e8990.provenance.json) — Data type

### luau/functions.md

[Read the containing document](../../Documents/luau/functions.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/9a/functions--9a0e8bf099a34b147a95.luau) · [all provenance](../Snippets/9a/functions--9a0e8bf099a34b147a95.provenance.json) — Basic functions
- [Fence 2 — 8 lines](../Snippets/c1/functions--c146bbf91cc722237a04.luau) · [all provenance](../Snippets/c1/functions--c146bbf91cc722237a04.provenance.json) — Parameters
- [Fence 3 — 21 lines](../Snippets/41/functions--4111651a35e0ba3dc198.luau) · [all provenance](../Snippets/41/functions--4111651a35e0ba3dc198.provenance.json) — Return
- [Fence 4 — 15 lines](../Snippets/5f/functions--5fc36e3dcf25a5de2166.luau) · [all provenance](../Snippets/5f/functions--5fc36e3dcf25a5de2166.provenance.json) — Methods
- [Fence 5 — 11 lines](../Snippets/3b/functions--3bf40cd051ec3c6a2168.luau) · [all provenance](../Snippets/3b/functions--3bf40cd051ec3c6a2168.provenance.json) — Define methods
- [Fence 6 — 7 lines](../Snippets/b9/functions--b97a08c8674baf5e4da1.luau) · [all provenance](../Snippets/b9/functions--b97a08c8674baf5e4da1.provenance.json) — Basic callbacks
- [Fence 7 — 7 lines](../Snippets/fa/functions--fa7c2a741d051f6579d4.luau) · [all provenance](../Snippets/fa/functions--fa7c2a741d051f6579d4.provenance.json) — Basic callbacks
- [Fence 8 — 7 lines](../Snippets/3a/functions--3ab88018c0d265ba3b02.luau) · [all provenance](../Snippets/3a/functions--3ab88018c0d265ba3b02.provenance.json) — Event handlers
- [Fence 9 — 10 lines](../Snippets/d3/functions--d334cf65e8b5d074ee9e.luau) · [all provenance](../Snippets/d3/functions--d334cf65e8b5d074ee9e.provenance.json) — Anonymous functions
- [Fence 10 — 3 lines](../Snippets/46/functions--46628248842446010290.luau) · [all provenance](../Snippets/46/functions--46628248842446010290.provenance.json) — Variadic functions
- [Fence 11 — 15 lines](../Snippets/61/functions--614c9eae6848eb03b008.luau) · [all provenance](../Snippets/61/functions--614c9eae6848eb03b008.provenance.json) — Define variadic functions
- [Fence 12 — 18 lines](../Snippets/90/functions--90378363916580d49909.luau) · [all provenance](../Snippets/90/functions--90378363916580d49909.provenance.json) — Forward arguments
- [Fence 13 — 3 lines](../Snippets/44/functions--449252e1b152f9843cd6.luau) · [all provenance](../Snippets/44/functions--449252e1b152f9843cd6.provenance.json) — Call a variadic function with arrays

### luau/metatables.md

[Read the containing document](../../Documents/luau/metatables.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/d7/metatables--d701bd5133a923ff1a4d.luau) · [all provenance](../Snippets/d7/metatables--d701bd5133a923ff1a4d.provenance.json) — Manipulate metatables
- [Fence 2 — 2 lines](../Snippets/29/metatables--293dd446d28d6caf086f.luau) · [all provenance](../Snippets/29/metatables--293dd446d28d6caf086f.provenance.json) — Manipulate metatables
- [Fence 3 — 1 lines](../Snippets/86/metatables--865dd99ec27c38d216de.luau) · [all provenance](../Snippets/86/metatables--865dd99ec27c38d216de.provenance.json) — Manipulate metatables
- [Fence 4 — 36 lines](../Snippets/3a/metatables--3a49641313ed9f790627.luau) · [all provenance](../Snippets/3a/metatables--3a49641313ed9f790627.provenance.json) — Metamethods
- [Fence 5 — 12 lines](../Snippets/85/metatables--85f87a9f7709e8dc3684.luau) · [all provenance](../Snippets/85/metatables--85f87a9f7709e8dc3684.provenance.json) — Apply the unary minus operator to tables
- [Fence 6 — 6 lines](../Snippets/11/metatables--11e70b3f01c6d2d10910.luau) · [all provenance](../Snippets/11/metatables--11e70b3f01c6d2d10910.provenance.json) — Index missing values from another table
- [Fence 7 — 2 lines](../Snippets/e7/metatables--e70e9225dd0740fba0e2.luau) · [all provenance](../Snippets/e7/metatables--e70e9225dd0740fba0e2.provenance.json) — Call a table like a function
- [Fence 8 — 12 lines](../Snippets/d8/metatables--d82195f6d77aceb0935c.luau) · [all provenance](../Snippets/d8/metatables--d82195f6d77aceb0935c.provenance.json) — Call a table like a function
- [Fence 9 — 6 lines](../Snippets/ca/metatables--ca802171f1628dea80bc.luau) · [all provenance](../Snippets/ca/metatables--ca802171f1628dea80bc.provenance.json) — Apply the addition operator to tables
- [Fence 10 — 24 lines](../Snippets/0a/metatables--0ac331255b3eda959e4a.luau) · [all provenance](../Snippets/0a/metatables--0ac331255b3eda959e4a.provenance.json) — Apply the addition operator to tables
- [Fence 11 — 10 lines](../Snippets/0c/metatables--0cb3c621dadae1ac94a4.luau) · [all provenance](../Snippets/0c/metatables--0cb3c621dadae1ac94a4.provenance.json) — Set values without invoking metamethods
- [Fence 12 — 10 lines](../Snippets/d1/metatables--d199ed7b1fd142246a3a.luau) · [all provenance](../Snippets/d1/metatables--d199ed7b1fd142246a3a.provenance.json) — Set values without invoking metamethods
- [Fence 13 — 12 lines](../Snippets/35/metatables--358849bfc239a4316ec3.luau) · [all provenance](../Snippets/35/metatables--358849bfc239a4316ec3.provenance.json) — Use weak tables
- [Fence 14 — 5 lines](../Snippets/00/metatables--00d9e3b37af1fdf03410.luau) · [all provenance](../Snippets/00/metatables--00d9e3b37af1fdf03410.provenance.json) — Use weak tables
- [Fence 15 — 8 lines](../Snippets/51/metatables--51fb830be14f4ab10c18.luau) · [all provenance](../Snippets/51/metatables--51fb830be14f4ab10c18.provenance.json) — Use weak tables
- [Fence 16 — 35 lines](../Snippets/4f/metatables--4f5475d270064c82a007.luau) · [all provenance](../Snippets/4f/metatables--4f5475d270064c82a007.provenance.json) — Basic methods
- [Fence 17 — 1 lines](../Snippets/7a/metatables--7a190b90dfa21242982c.luau) · [all provenance](../Snippets/7a/metatables--7a190b90dfa21242982c.provenance.json) — Create set
- [Fence 18 — 2 lines](../Snippets/bf/metatables--bf99b36c00a31ae9c510.luau) · [all provenance](../Snippets/bf/metatables--bf99b36c00a31ae9c510.provenance.json) — Add item
- [Fence 19 — 2 lines](../Snippets/b0/metatables--b02ea675b9cbda65cdf3.luau) · [all provenance](../Snippets/b0/metatables--b02ea675b9cbda65cdf3.provenance.json) — Remove item
- [Fence 20 — 7 lines](../Snippets/13/metatables--139891c08359f3dd3390.luau) · [all provenance](../Snippets/13/metatables--139891c08359f3dd3390.provenance.json) — Check for item
- [Fence 21 — 15 lines](../Snippets/78/metatables--78d1cbab016c42f2ff46.luau) · [all provenance](../Snippets/78/metatables--78d1cbab016c42f2ff46.provenance.json) — Intersection
- [Fence 22 — 17 lines](../Snippets/f1/metatables--f116ae1b04ace38c53b8.luau) · [all provenance](../Snippets/f1/metatables--f116ae1b04ace38c53b8.provenance.json) — Union
- [Fence 23 — 16 lines](../Snippets/f9/metatables--f9da31d6bf32d89334b4.luau) · [all provenance](../Snippets/f9/metatables--f9da31d6bf32d89334b4.provenance.json) — Subtraction

### luau/nil.md

[Read the containing document](../../Documents/luau/nil.md) before combining or changing these fragments.

- [Fence 1 — 16 lines](../Snippets/05/nil--05eac6d51272c6939704.luau) · [all provenance](../Snippets/05/nil--05eac6d51272c6939704.provenance.json) — Nil
- [Fence 2 — 17 lines](../Snippets/85/nil--85f407feffc80d98aa6f.luau) · [all provenance](../Snippets/85/nil--85f407feffc80d98aa6f.provenance.json) — Nil

### luau/numbers.md

[Read the containing document](../../Documents/luau/numbers.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/16/numbers--161efc17b0225e33070d.luau) · [all provenance](../Snippets/16/numbers--161efc17b0225e33070d.provenance.json) — Signed and unsigned
- [Fence 2 — 11 lines](../Snippets/5a/numbers--5a06d62d7b5d5701b0a6.luau) · [all provenance](../Snippets/5a/numbers--5a06d62d7b5d5701b0a6.provenance.json) — Type introspection
- [Fence 3 — 6 lines](../Snippets/f6/numbers--f69e99e422e13883bf10.luau) · [all provenance](../Snippets/f6/numbers--f69e99e422e13883bf10.provenance.json) — Round functions

### luau/operators.md

[Read the containing document](../../Documents/luau/operators.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/15/operators--151915b74c043a8c1166.luau) · [all provenance](../Snippets/15/operators--151915b74c043a8c1166.provenance.json) — and
- [Fence 2 — 9 lines](../Snippets/79/operators--792ceff78f6b3c7e75c2.luau) · [all provenance](../Snippets/79/operators--792ceff78f6b3c7e75c2.provenance.json) — and
- [Fence 3 — 14 lines](../Snippets/50/operators--500152d9de165d251f15.luau) · [all provenance](../Snippets/50/operators--500152d9de165d251f15.provenance.json) — or
- [Fence 4 — 11 lines](../Snippets/6c/operators--6c645869b84ff185dabe.luau) · [all provenance](../Snippets/6c/operators--6c645869b84ff185dabe.provenance.json) — or
- [Fence 5 — 5 lines](../Snippets/34/operators--34f7c5f503711b9e8fdf.luau) · [all provenance](../Snippets/34/operators--34f7c5f503711b9e8fdf.provenance.json) — not
- [Fence 6 — 10 lines](../Snippets/3d/operators--3dd2e8c7c11ae46f8d61.luau) · [all provenance](../Snippets/3d/operators--3dd2e8c7c11ae46f8d61.provenance.json) — not
- [Fence 7 — 9 lines](../Snippets/97/operators--97c252ed306392a99bf0.luau) · [all provenance](../Snippets/97/operators--97c252ed306392a99bf0.provenance.json) — not

### luau/scope.md

[Read the containing document](../../Documents/luau/scope.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/b7/scope--b7084b6d3afac7bf50ca.luau) · [all provenance](../Snippets/b7/scope--b7084b6d3afac7bf50ca.provenance.json) — Scope
- [Fence 3 — 16 lines](../Snippets/04/scope--042f6ea2be6776b0599f.luau) · [all provenance](../Snippets/04/scope--042f6ea2be6776b0599f.provenance.json) — Global scope
- [Fence 4 — 8 lines](../Snippets/fc/scope--fcf025f5878ff516f271.luau) · [all provenance](../Snippets/fc/scope--fcf025f5878ff516f271.provenance.json) — Local scope
- [Fence 5 — 16 lines](../Snippets/d6/scope--d6d1dcac5407a3d8e1f2.luau) · [all provenance](../Snippets/d6/scope--d6d1dcac5407a3d8e1f2.provenance.json) — Local scope
- [Fence 6 — 8 lines](../Snippets/5d/scope--5d36f08c681fd096e7f3.luau) · [all provenance](../Snippets/5d/scope--5d36f08c681fd096e7f3.provenance.json) — Capture
- [Fence 7 — 9 lines](../Snippets/94/scope--942a36b2a1a89060c187.luau) · [all provenance](../Snippets/94/scope--942a36b2a1a89060c187.provenance.json) — Shadow
- [Fence 8 — 20 lines](../Snippets/12/scope--1273692d705c9df0efb7.luau) · [all provenance](../Snippets/12/scope--1273692d705c9df0efb7.provenance.json) — Shadow

### luau/strings.md

[Read the containing document](../../Documents/luau/strings.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/c5/strings--c550e485df952be48951.luau) · [all provenance](../Snippets/c5/strings--c550e485df952be48951.provenance.json) — Declare strings
- [Fence 2 — 10 lines](../Snippets/7b/strings--7bf64b7fc052de719977.luau) · [all provenance](../Snippets/7b/strings--7bf64b7fc052de719977.provenance.json) — Declare strings
- [Fence 3 — 7 lines](../Snippets/67/strings--67d54097afbb4825bfb1.luau) · [all provenance](../Snippets/67/strings--67d54097afbb4825bfb1.provenance.json) — Declare strings
- [Fence 4 — 11 lines](../Snippets/b7/strings--b77991d193cf2bea880b.luau) · [all provenance](../Snippets/b7/strings--b77991d193cf2bea880b.provenance.json) — Combine strings
- [Fence 5 — 7 lines](../Snippets/c0/strings--c0ac268d2b343702fb6e.luau) · [all provenance](../Snippets/c0/strings--c0ac268d2b343702fb6e.provenance.json) — Combine strings
- [Fence 6 — 5 lines](../Snippets/37/strings--370a7c7773802c03cd94.luau) · [all provenance](../Snippets/37/strings--370a7c7773802c03cd94.provenance.json) — Convert strings
- [Fence 7 — 5 lines](../Snippets/10/strings--108602cb76f9dd6bb315.luau) · [all provenance](../Snippets/10/strings--108602cb76f9dd6bb315.provenance.json) — Escape strings
- [Fence 8 — 7 lines](../Snippets/d8/strings--d88fe3811ff261da3d78.luau) · [all provenance](../Snippets/d8/strings--d88fe3811ff261da3d78.provenance.json) — Escape strings
- [Fence 9 — 4 lines](../Snippets/51/strings--5121d938546c4280cfb2.luau) · [all provenance](../Snippets/51/strings--5121d938546c4280cfb2.provenance.json) — String interpolation
- [Fence 10 — 11 lines](../Snippets/11/strings--11b880c77277f8690848.luau) · [all provenance](../Snippets/11/strings--11b880c77277f8690848.provenance.json) — String interpolation
- [Fence 11 — 2 lines](../Snippets/98/strings--985c899835a5e1391126.luau) · [all provenance](../Snippets/98/strings--985c899835a5e1391126.provenance.json) — String interpolation
- [Fence 12 — 6 lines](../Snippets/e8/strings--e84a652bd2d39564747c.luau) · [all provenance](../Snippets/e8/strings--e84a652bd2d39564747c.provenance.json) — Math conversion
- [Fence 13 — 3 lines](../Snippets/85/strings--8593959bface6593db78.luau) · [all provenance](../Snippets/85/strings--8593959bface6593db78.provenance.json) — Comparisons
- [Fence 14 — 4 lines](../Snippets/c9/strings--c9729da8db23b7f5736b.luau) · [all provenance](../Snippets/c9/strings--c9729da8db23b7f5736b.provenance.json) — Direct matches
- [Fence 15 — 7 lines](../Snippets/49/strings--493eeaa8859b15878331.luau) · [all provenance](../Snippets/49/strings--493eeaa8859b15878331.provenance.json) — Magic characters
- [Fence 16 — 11 lines](../Snippets/77/strings--7752fba8ce791247e26e.luau) · [all provenance](../Snippets/77/strings--7752fba8ce791247e26e.provenance.json) — Anchors
- [Fence 17 — 9 lines](../Snippets/c5/strings--c5ee311fd69b54439047.luau) · [all provenance](../Snippets/c5/strings--c5ee311fd69b54439047.provenance.json) — Anchors
- [Fence 18 — 2 lines](../Snippets/42/strings--42bb93258d25be6fec86.luau) · [all provenance](../Snippets/42/strings--42bb93258d25be6fec86.provenance.json) — Class modifiers
- [Fence 19 — 5 lines](../Snippets/d3/strings--d34613875dd508cefee0.luau) · [all provenance](../Snippets/d3/strings--d34613875dd508cefee0.provenance.json) — Class modifiers
- [Fence 20 — 5 lines](../Snippets/7c/strings--7c4e8558552f307d97e6.luau) · [all provenance](../Snippets/7c/strings--7c4e8558552f307d97e6.provenance.json) — Class sets
- [Fence 21 — 10 lines](../Snippets/c5/strings--c5c584c9092d5ea5a81d.luau) · [all provenance](../Snippets/c5/strings--c5c584c9092d5ea5a81d.provenance.json) — String captures
- [Fence 22 — 6 lines](../Snippets/8f/strings--8fc34b7b66c8bea68f5b.luau) · [all provenance](../Snippets/8f/strings--8fc34b7b66c8bea68f5b.provenance.json) — String captures
- [Fence 23 — 11 lines](../Snippets/bc/strings--bc2af938bf3404a85af3.luau) · [all provenance](../Snippets/bc/strings--bc2af938bf3404a85af3.provenance.json) — String captures
- [Fence 24 — 10 lines](../Snippets/59/strings--59a246e82b80e427f476.luau) · [all provenance](../Snippets/59/strings--59a246e82b80e427f476.provenance.json) — String captures
- [Fence 25 — 8 lines](../Snippets/55/strings--55a4144c1dca6187c46b.luau) · [all provenance](../Snippets/55/strings--55a4144c1dca6187c46b.provenance.json) — String captures
- [Fence 26 — 5 lines](../Snippets/d9/strings--d9721bf86c962d68be48.luau) · [all provenance](../Snippets/d9/strings--d9721bf86c962d68be48.provenance.json) — String captures

### luau/tables.md

[Read the containing document](../../Documents/luau/tables.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/c9/tables--c9214d8d463b3ca4d235.luau) · [all provenance](../Snippets/c9/tables--c9214d8d463b3ca4d235.provenance.json) — Tables
- [Fence 2 — 3 lines](../Snippets/91/tables--913c448e4048391a3f05.luau) · [all provenance](../Snippets/91/tables--913c448e4048391a3f05.provenance.json) — Create arrays
- [Fence 3 — 6 lines](../Snippets/e3/tables--e3d1572bd020573f57ff.luau) · [all provenance](../Snippets/e3/tables--e3d1572bd020573f57ff.provenance.json) — Read from arrays
- [Fence 4 — 7 lines](../Snippets/74/tables--744a6ba0284f5d692fe8.luau) · [all provenance](../Snippets/74/tables--744a6ba0284f5d692fe8.provenance.json) — Write to arrays
- [Fence 5 — 11 lines](../Snippets/8d/tables--8dd58bbc6e69411c8ab6.luau) · [all provenance](../Snippets/8d/tables--8dd58bbc6e69411c8ab6.provenance.json) — Iterate over arrays
- [Fence 6 — 7 lines](../Snippets/ae/tables--aee993503709171b7983.luau) · [all provenance](../Snippets/ae/tables--aee993503709171b7983.provenance.json) — Insert items
- [Fence 7 — 7 lines](../Snippets/9f/tables--9f4545b5b1de0010b3a8.luau) · [all provenance](../Snippets/9f/tables--9f4545b5b1de0010b3a8.provenance.json) — Insert items
- [Fence 8 — 6 lines](../Snippets/77/tables--776a7d5b42cc0e6b3366.luau) · [all provenance](../Snippets/77/tables--776a7d5b42cc0e6b3366.provenance.json) — Remove items
- [Fence 9 — 5 lines](../Snippets/bf/tables--bf3dfe735f4ccee07133.luau) · [all provenance](../Snippets/bf/tables--bf3dfe735f4ccee07133.provenance.json) — Create dictionaries
- [Fence 10 — 6 lines](../Snippets/60/tables--60d87095f5e76f7626d7.luau) · [all provenance](../Snippets/60/tables--60d87095f5e76f7626d7.provenance.json) — Create dictionaries
- [Fence 11 — 12 lines](../Snippets/de/tables--dea20c5618ea87093152.luau) · [all provenance](../Snippets/de/tables--dea20c5618ea87093152.provenance.json) — Read from dictionaries
- [Fence 12 — 15 lines](../Snippets/f4/tables--f4643aa15db6ce1bff5a.luau) · [all provenance](../Snippets/f4/tables--f4643aa15db6ce1bff5a.provenance.json) — Write to dictionaries
- [Fence 13 — 15 lines](../Snippets/29/tables--29b02267c76c92b60c82.luau) · [all provenance](../Snippets/29/tables--29b02267c76c92b60c82.provenance.json) — Iterate over dictionaries
- [Fence 14 — 15 lines](../Snippets/6a/tables--6a9ae1ac0b1fe3617e4b.luau) · [all provenance](../Snippets/6a/tables--6a9ae1ac0b1fe3617e4b.provenance.json) — Remove key-value pairs
- [Fence 15 — 18 lines](../Snippets/cd/tables--cd2879818bb48d918e58.luau) · [all provenance](../Snippets/cd/tables--cd2879818bb48d918e58.provenance.json) — Tables as references
- [Fence 16 — 7 lines](../Snippets/b7/tables--b75c7388cf4185a01257.luau) · [all provenance](../Snippets/b7/tables--b75c7388cf4185a01257.provenance.json) — Shallow clones
- [Fence 17 — 16 lines](../Snippets/58/tables--58e8ffde6ae681c929b3.luau) · [all provenance](../Snippets/58/tables--58e8ffde6ae681c929b3.provenance.json) — Deep clones
- [Fence 18 — 14 lines](../Snippets/f1/tables--f12e6ff9a290da3551c0.luau) · [all provenance](../Snippets/f1/tables--f12e6ff9a290da3551c0.provenance.json) — Deep clones
- [Fence 19 — 8 lines](../Snippets/54/tables--54133282597bac4b0151.luau) · [all provenance](../Snippets/54/tables--54133282597bac4b0151.provenance.json) — Shallow freezes
- [Fence 20 — 12 lines](../Snippets/b5/tables--b51c164a64b02e509882.luau) · [all provenance](../Snippets/b5/tables--b51c164a64b02e509882.provenance.json) — Deep freezes
- [Fence 21 — 15 lines](../Snippets/dd/tables--dd8943e30bc503744000.luau) · [all provenance](../Snippets/dd/tables--dd8943e30bc503744000.provenance.json) — Deep freezes

### luau/tuples.md

[Read the containing document](../../Documents/luau/tuples.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/4b/tuples--4bf429f5d62123220b9b.luau) · [all provenance](../Snippets/4b/tuples--4bf429f5d62123220b9b.provenance.json) — Parameters
- [Fence 2 — 7 lines](../Snippets/04/tuples--04be2dd3512f3f240221.luau) · [all provenance](../Snippets/04/tuples--04be2dd3512f3f240221.provenance.json) — Returns

### luau/type-checking.md

[Read the containing document](../../Documents/luau/type-checking.md) before combining or changing these fragments.

- [Fence 1 — 1 lines](../Snippets/e1/type-checking--e1905cf8355f513757a4.luau) · [all provenance](../Snippets/e1/type-checking--e1905cf8355f513757a4.provenance.json) — Define a type
- [Fence 2 — 2 lines](../Snippets/85/type-checking--8590a4d970a09027b807.luau) · [all provenance](../Snippets/85/type-checking--8590a4d970a09027b807.provenance.json) — Types
- [Fence 3 — 3 lines](../Snippets/42/type-checking--42d7635e5b2018da907b.luau) · [all provenance](../Snippets/42/type-checking--42d7635e5b2018da907b.provenance.json) — Types
- [Fence 4 — 1 lines](../Snippets/ce/type-checking--ceaf09d58d3277058349.luau) · [all provenance](../Snippets/ce/type-checking--ceaf09d58d3277058349.provenance.json) — Types
- [Fence 5 — 4 lines](../Snippets/06/type-checking--06cfd90fb3953a302b7a.luau) · [all provenance](../Snippets/06/type-checking--06cfd90fb3953a302b7a.provenance.json) — Literal types
- [Fence 6 — 6 lines](../Snippets/78/type-checking--78119aab35ac7cd3a284.luau) · [all provenance](../Snippets/78/type-checking--78119aab35ac7cd3a284.provenance.json) — Type casts
- [Fence 7 — 3 lines](../Snippets/f3/type-checking--f3f158c0e3841f83696e.luau) · [all provenance](../Snippets/f3/type-checking--f3f158c0e3841f83696e.provenance.json) — Function typing
- [Fence 8 — 3 lines](../Snippets/aa/type-checking--aab0aa028e1dcc5f75e1.luau) · [all provenance](../Snippets/aa/type-checking--aab0aa028e1dcc5f75e1.provenance.json) — Function typing
- [Fence 9 — 2 lines](../Snippets/f3/type-checking--f39809865f2b7cd44fd0.luau) · [all provenance](../Snippets/f3/type-checking--f39809865f2b7cd44fd0.provenance.json) — Function typing
- [Fence 10 — 1 lines](../Snippets/9e/type-checking--9e5bd434b5a008913325.luau) · [all provenance](../Snippets/9e/type-checking--9e5bd434b5a008913325.provenance.json) — Function typing
- [Fence 11 — 3 lines](../Snippets/a2/type-checking--a21e46c7e4484e09e4b9.luau) · [all provenance](../Snippets/a2/type-checking--a21e46c7e4484e09e4b9.provenance.json) — Function typing
- [Fence 12 — 2 lines](../Snippets/bf/type-checking--bfda7798443a08a05ea4.luau) · [all provenance](../Snippets/bf/type-checking--bfda7798443a08a05ea4.provenance.json) — Define a functional type
- [Fence 13 — 2 lines](../Snippets/12/type-checking--12ecc539fa00b8dda734.luau) · [all provenance](../Snippets/12/type-checking--12ecc539fa00b8dda734.provenance.json) — Table types
- [Fence 14 — 6 lines](../Snippets/ef/type-checking--ef80a6b8a351e22430e2.luau) · [all provenance](../Snippets/ef/type-checking--ef80a6b8a351e22430e2.provenance.json) — Table types
- [Fence 15 — 10 lines](../Snippets/da/type-checking--dafa6008aa215630ff9f.luau) · [all provenance](../Snippets/da/type-checking--dafa6008aa215630ff9f.provenance.json) — Table types
- [Fence 16 — 9 lines](../Snippets/aa/type-checking--aa0f9663ec631df522f6.luau) · [all provenance](../Snippets/aa/type-checking--aa0f9663ec631df522f6.provenance.json) — Variadics
- [Fence 17 — 2 lines](../Snippets/7b/type-checking--7bf18c890a2adb6f775c.luau) · [all provenance](../Snippets/7b/type-checking--7bf18c890a2adb6f775c.provenance.json) — Variadics
- [Fence 18 — 1 lines](../Snippets/3d/type-checking--3d3485854db261c26835.luau) · [all provenance](../Snippets/3d/type-checking--3d3485854db261c26835.provenance.json) — Variadics
- [Fence 19 — 3 lines](../Snippets/23/type-checking--23685adb10980bef37cf.luau) · [all provenance](../Snippets/23/type-checking--23685adb10980bef37cf.provenance.json) — Variadics
- [Fence 20 — 1 lines](../Snippets/4b/type-checking--4bd52b2428400e3a0e72.luau) · [all provenance](../Snippets/4b/type-checking--4bd52b2428400e3a0e72.provenance.json) — Variadics
- [Fence 21 — 1 lines](../Snippets/e7/type-checking--e718c4e8e19895838147.luau) · [all provenance](../Snippets/e7/type-checking--e718c4e8e19895838147.provenance.json) — Variadics
- [Fence 22 — 7 lines](../Snippets/7f/type-checking--7f70fc74f127c97634ed.luau) · [all provenance](../Snippets/7f/type-checking--7f70fc74f127c97634ed.provenance.json) — Unions and intersections
- [Fence 23 — 4 lines](../Snippets/15/type-checking--15f1a297ea6b98c2c815.luau) · [all provenance](../Snippets/15/type-checking--15f1a297ea6b98c2c815.provenance.json) — Define an inferred type
- [Fence 24 — 8 lines](../Snippets/db/type-checking--dbaec3ff92819d59fef0.luau) · [all provenance](../Snippets/db/type-checking--dbaec3ff92819d59fef0.provenance.json) — Define an inferred type
- [Fence 25 — 4 lines](../Snippets/c6/type-checking--c637f3566bb691bed294.luau) · [all provenance](../Snippets/c6/type-checking--c637f3566bb691bed294.provenance.json) — Generics
- [Fence 26 — 4 lines](../Snippets/8a/type-checking--8a81bfb3d5278aa5cab8.luau) · [all provenance](../Snippets/8a/type-checking--8a81bfb3d5278aa5cab8.provenance.json) — Generics
- [Fence 27 — 1 lines](../Snippets/33/type-checking--3320c4306feb0448aff9.luau) · [all provenance](../Snippets/33/type-checking--3320c4306feb0448aff9.provenance.json) — Generics
- [Fence 28 — 4 lines](../Snippets/2b/type-checking--2b821f3c22565d73c506.luau) · [all provenance](../Snippets/2b/type-checking--2b821f3c22565d73c506.provenance.json) — Generics
- [Fence 29 — 1 lines](../Snippets/34/type-checking--340151af869da486e985.luau) · [all provenance](../Snippets/34/type-checking--340151af869da486e985.provenance.json) — Generics
- [Fence 30 — 4 lines](../Snippets/4e/type-checking--4e8e56105533feeaf1b0.luau) · [all provenance](../Snippets/4e/type-checking--4e8e56105533feeaf1b0.provenance.json) — Generics
- [Fence 31 — 9 lines](../Snippets/e1/type-checking--e1dae6ace361f9af3620.luau) · [all provenance](../Snippets/e1/type-checking--e1dae6ace361f9af3620.provenance.json) — Function generics

### luau/type-coercion.md

[Read the containing document](../../Documents/luau/type-coercion.md) before combining or changing these fragments.

- [Fence 1 — 5 lines](../Snippets/71/type-coercion--719fe0900c1e6b24c5cf.luau) · [all provenance](../Snippets/71/type-coercion--719fe0900c1e6b24c5cf.provenance.json) — Arithmetic
- [Fence 2 — 5 lines](../Snippets/9e/type-coercion--9e75f9fb36cc1db67fff.luau) · [all provenance](../Snippets/9e/type-coercion--9e75f9fb36cc1db67fff.provenance.json) — Concatenation
- [Fence 3 — 17 lines](../Snippets/8c/type-coercion--8c2236daa8db6fb3559b.luau) · [all provenance](../Snippets/8c/type-coercion--8c2236daa8db6fb3559b.provenance.json) — Enums
- [Fence 4 — 7 lines](../Snippets/1e/type-coercion--1e57c103a9edeaf10e73.luau) · [all provenance](../Snippets/1e/type-coercion--1e57c103a9edeaf10e73.provenance.json) — Time of day

### luau/variables.md

[Read the containing document](../../Documents/luau/variables.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/77/variables--77f9667766e365c78de1.luau) · [all provenance](../Snippets/77/variables--77f9667766e365c78de1.provenance.json) — Name variables
- [Fence 2 — 9 lines](../Snippets/64/variables--64d6f70a6f597b38caf8.luau) · [all provenance](../Snippets/64/variables--64d6f70a6f597b38caf8.provenance.json) — Assign values
- [Fence 3 — 7 lines](../Snippets/31/variables--31edbc79c6ae2a954766.luau) · [all provenance](../Snippets/31/variables--31edbc79c6ae2a954766.provenance.json) — Assign values to multiple variables
- [Fence 4 — 8 lines](../Snippets/b8/variables--b8de57503a666bd669c7.luau) · [all provenance](../Snippets/b8/variables--b8de57503a666bd669c7.provenance.json) — Change values
- [Fence 5 — 4 lines](../Snippets/5c/variables--5c7f09573560aca1e281.luau) · [all provenance](../Snippets/5c/variables--5c7f09573560aca1e281.provenance.json) — Const variables
- [Fence 6 — 6 lines](../Snippets/bd/variables--bd20a46f3c3fe9f31f78.luau) · [all provenance](../Snippets/bd/variables--bd20a46f3c3fe9f31f78.provenance.json) — Const variables
- [Fence 7 — 4 lines](../Snippets/68/variables--68a3737e4a6678cd790a.luau) · [all provenance](../Snippets/68/variables--68a3737e4a6678cd790a.provenance.json) — Const variables
- [Fence 8 — 4 lines](../Snippets/94/variables--947770858ea2fd70d6a3.luau) · [all provenance](../Snippets/94/variables--947770858ea2fd70d6a3.provenance.json) — Const variables

### reference/engine/globals/LuaGlobals.md

[Read the containing document](../../Documents/reference/engine/globals/LuaGlobals.md) before combining or changing these fragments.

- [Fence 1 — 6 lines](../Snippets/c2/luaglobals--c214e21d51cfc865a67c.luau) · [all provenance](../Snippets/c2/luaglobals--c214e21d51cfc865a67c.provenance.json) — _G
- [Fence 2 — 10 lines](../Snippets/94/luaglobals--943c30d010b1246349dc.luau) · [all provenance](../Snippets/94/luaglobals--943c30d010b1246349dc.provenance.json) — newproxy
- [Fence 3 — 5 lines](../Snippets/70/luaglobals--70be27dc17164df1c17e.luau) · [all provenance](../Snippets/70/luaglobals--70be27dc17164df1c17e.provenance.json) — rawequal
- [Fence 4 — 6 lines](../Snippets/5d/luaglobals--5d55b2b808fb610a6b85.luau) · [all provenance](../Snippets/5d/luaglobals--5d55b2b808fb610a6b85.provenance.json) — rawget
- [Fence 5 — 4 lines](../Snippets/cf/luaglobals--cfe6c5baa1bce9fad0ff.luau) · [all provenance](../Snippets/cf/luaglobals--cfe6c5baa1bce9fad0ff.provenance.json) — rawlen
- [Fence 6 — 11 lines](../Snippets/4b/luaglobals--4b39d485949f8915a099.luau) · [all provenance](../Snippets/4b/luaglobals--4b39d485949f8915a099.provenance.json) — rawset
- [Fence 7 — 7 lines](../Snippets/8f/luaglobals--8f096a0b966d1ec56174.luau) · [all provenance](../Snippets/8f/luaglobals--8f096a0b966d1ec56174.provenance.json) — unpack

### reference/engine/libraries/bit32.md

[Read the containing document](../../Documents/reference/engine/libraries/bit32.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/03/bit32--0347629ab8dd36e4f605.luau) · [all provenance](../Snippets/03/bit32--0347629ab8dd36e4f605.provenance.json) — bit32.bnot
- [Fence 2 — 4 lines](../Snippets/37/bit32--37d0a10e3fde65746ff6.luau) · [all provenance](../Snippets/37/bit32--37d0a10e3fde65746ff6.provenance.json) — bit32.btest
- [Fence 3 — 1 lines](../Snippets/c5/bit32--c5b2d6cc47048d026ecd.luau) · [all provenance](../Snippets/c5/bit32--c5b2d6cc47048d026ecd.provenance.json) — bit32.btest
- [Fence 4 — 2 lines](../Snippets/d5/bit32--d5b6c3a1a54241c1938c.luau) · [all provenance](../Snippets/d5/bit32--d5b6c3a1a54241c1938c.provenance.json) — bit32.byteswap
- [Fence 5 — 2 lines](../Snippets/e1/bit32--e1d55ebfcb45e64eb40b.luau) · [all provenance](../Snippets/e1/bit32--e1d55ebfcb45e64eb40b.provenance.json) — bit32.lrotate
- [Fence 6 — 2 lines](../Snippets/be/bit32--be13c4a21c7d827fe77e.luau) · [all provenance](../Snippets/be/bit32--be13c4a21c7d827fe77e.provenance.json) — bit32.lshift
- [Fence 7 — 2 lines](../Snippets/46/bit32--46c4b4fe44953b113660.luau) · [all provenance](../Snippets/46/bit32--46c4b4fe44953b113660.provenance.json) — bit32.rrotate
- [Fence 8 — 2 lines](../Snippets/a4/bit32--a43f9e659ea4e01d4005.luau) · [all provenance](../Snippets/a4/bit32--a43f9e659ea4e01d4005.provenance.json) — bit32.rshift

### reference/engine/libraries/os.md

[Read the containing document](../../Documents/reference/engine/libraries/os.md) before combining or changing these fragments.

- [Fence 1 — 11 lines](../Snippets/3f/os--3faa38dcba8b80f98097.luau) · [all provenance](../Snippets/3f/os--3faa38dcba8b80f98097.provenance.json) — os.clock

### reference/engine/libraries/string.md

[Read the containing document](../../Documents/reference/engine/libraries/string.md) before combining or changing these fragments.

- [Fence 1 — 12 lines](../Snippets/ec/string--ec4968bdee4b59842f3f.luau) · [all provenance](../Snippets/ec/string--ec4968bdee4b59842f3f.provenance.json) — string.byte
- [Fence 2 — 13 lines](../Snippets/fb/string--fb09bc996440ecdad63a.luau) · [all provenance](../Snippets/fb/string--fb09bc996440ecdad63a.provenance.json) — string.char
- [Fence 3 — 5 lines](../Snippets/9a/string--9a8197e5150cd0687efb.luau) · [all provenance](../Snippets/9a/string--9a8197e5150cd0687efb.provenance.json) — string.find
- [Fence 4 — 5 lines](../Snippets/ef/string--ef0266abbbb9cd4b9d4c.luau) · [all provenance](../Snippets/ef/string--ef0266abbbb9cd4b9d4c.provenance.json) — string.find
- [Fence 5 — 5 lines](../Snippets/55/string--55e3f276dd724a89a4ac.luau) · [all provenance](../Snippets/55/string--55e3f276dd724a89a4ac.provenance.json) — string.find
- [Fence 6 — 5 lines](../Snippets/f4/string--f486796f0febad9e19af.luau) · [all provenance](../Snippets/f4/string--f486796f0febad9e19af.provenance.json) — string.find
- [Fence 7 — 15 lines](../Snippets/05/string--05121c713852f13cef9f.luau) · [all provenance](../Snippets/05/string--05121c713852f13cef9f.provenance.json) — Specifiers
- [Fence 8 — 11 lines](../Snippets/c0/string--c0a02e91277657735964.luau) · [all provenance](../Snippets/c0/string--c0a02e91277657735964.provenance.json) — Flags
- [Fence 9 — 4 lines](../Snippets/cd/string--cd6c05b262086ac2c302.luau) · [all provenance](../Snippets/cd/string--cd6c05b262086ac2c302.provenance.json) — Width
- [Fence 10 — 11 lines](../Snippets/96/string--96262a92744bf0e91205.luau) · [all provenance](../Snippets/96/string--96262a92744bf0e91205.provenance.json) — Precision
- [Fence 11 — 21 lines](../Snippets/2a/string--2a1487d189ccbf6fb995.luau) · [all provenance](../Snippets/2a/string--2a1487d189ccbf6fb995.provenance.json) — string.gmatch
- [Fence 12 — 12 lines](../Snippets/f1/string--f1dae009814638073ac7.luau) · [all provenance](../Snippets/f1/string--f1dae009814638073ac7.provenance.json) — Various Examples
- [Fence 13 — 10 lines](../Snippets/55/string--55130a876c63ebbfb741.luau) · [all provenance](../Snippets/55/string--55130a876c63ebbfb741.provenance.json) — string.len
- [Fence 14 — 8 lines](../Snippets/3a/string--3a6c83f7f05032c7a184.luau) · [all provenance](../Snippets/3a/string--3a6c83f7f05032c7a184.provenance.json) — string.lower
- [Fence 15 — 15 lines](../Snippets/1d/string--1d38021f3b713792fd27.luau) · [all provenance](../Snippets/1d/string--1d38021f3b713792fd27.provenance.json) — string.match
- [Fence 16 — 10 lines](../Snippets/62/string--62daebc001411dd3f7ff.luau) · [all provenance](../Snippets/62/string--62daebc001411dd3f7ff.provenance.json) — string.rep
- [Fence 17 — 14 lines](../Snippets/2c/string--2cbb5642c2219567a2ff.luau) · [all provenance](../Snippets/2c/string--2cbb5642c2219567a2ff.provenance.json) — string.reverse
- [Fence 18 — 3 lines](../Snippets/1c/string--1c347d70751c69d9cc4f.luau) · [all provenance](../Snippets/1c/string--1c347d70751c69d9cc4f.provenance.json) — string.split
- [Fence 19 — 3 lines](../Snippets/7b/string--7bef1b2b50b56d58ac5c.luau) · [all provenance](../Snippets/7b/string--7bef1b2b50b56d58ac5c.provenance.json) — Empty String
- [Fence 20 — 14 lines](../Snippets/cc/string--cc0b51dd69637320cf3b.luau) · [all provenance](../Snippets/cc/string--cc0b51dd69637320cf3b.provenance.json) — Empty Slices
- [Fence 21 — 5 lines](../Snippets/48/string--489fb7bee30a305a0698.luau) · [all provenance](../Snippets/48/string--489fb7bee30a305a0698.provenance.json) — Whitespace Preserved
- [Fence 22 — 5 lines](../Snippets/15/string--15eac774d1e5e40f0343.luau) · [all provenance](../Snippets/15/string--15eac774d1e5e40f0343.provenance.json) — Invalid UTF-8
- [Fence 23 — 5 lines](../Snippets/e9/string--e903ced8c28d8e146480.luau) · [all provenance](../Snippets/e9/string--e903ced8c28d8e146480.provenance.json) — Unicode
- [Fence 24 — 13 lines](../Snippets/11/string--11a0ab3ff7add841b272.luau) · [all provenance](../Snippets/11/string--11a0ab3ff7add841b272.provenance.json) — string.sub
- [Fence 25 — 8 lines](../Snippets/0f/string--0f918dc0713eecf0d9bf.luau) · [all provenance](../Snippets/0f/string--0f918dc0713eecf0d9bf.provenance.json) — string.upper

### reference/engine/libraries/table.md

[Read the containing document](../../Documents/reference/engine/libraries/table.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/17/table--17ba8c49793c36ad6d49.luau) · [all provenance](../Snippets/17/table--17ba8c49793c36ad6d49.provenance.json) — table.clear
- [Fence 2 — 7 lines](../Snippets/b7/tables--b75c7388cf4185a01257.luau) · [all provenance](../Snippets/b7/tables--b75c7388cf4185a01257.provenance.json) — table.clone
- [Fence 3 — 2 lines](../Snippets/5f/table--5fe148655d88c4412f57.luau) · [all provenance](../Snippets/5f/table--5fe148655d88c4412f57.provenance.json) — table.create
- [Fence 4 — 4 lines](../Snippets/43/table--43e3dc60bcac8f6aad5e.luau) · [all provenance](../Snippets/43/table--43e3dc60bcac8f6aad5e.provenance.json) — table.find
- [Fence 5 — 3 lines](../Snippets/96/table--96d816cfcd38772d289a.luau) · [all provenance](../Snippets/96/table--96d816cfcd38772d289a.provenance.json) — table.insert
- [Fence 6 — 3 lines](../Snippets/d5/table--d537aa094945156f0a03.luau) · [all provenance](../Snippets/d5/table--d537aa094945156f0a03.provenance.json) — table.insert
- [Fence 7 — 11 lines](../Snippets/57/table--572026557218b760a5f4.luau) · [all provenance](../Snippets/57/table--572026557218b760a5f4.provenance.json) — table.move
- [Fence 8 — 2 lines](../Snippets/d0/table--d0243a1c21e014995b47.luau) · [all provenance](../Snippets/d0/table--d0243a1c21e014995b47.provenance.json) — table.pack

### reference/engine/libraries/utf8.md

[Read the containing document](../../Documents/reference/engine/libraries/utf8.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/64/utf8--646826e8c8263ecd2d0d.luau) · [all provenance](../Snippets/64/utf8--646826e8c8263ecd2d0d.provenance.json) — utf8.codes
- [Fence 2 — 4 lines](../Snippets/fa/utf8--fa573a5ab486926b98b4.luau) · [all provenance](../Snippets/fa/utf8--fa573a5ab486926b98b4.provenance.json) — utf8.graphemes

### scripting/index.md

[Read the containing document](../../Documents/scripting/index.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/4d/index--4deece89b0dcff71bd88.luau) · [all provenance](../Snippets/4d/index--4deece89b0dcff71bd88.provenance.json) — Luau basics
- [Fence 2 — 5 lines](../Snippets/1d/index--1d535b67eaec2d94b55a.luau) · [all provenance](../Snippets/1d/index--1d535b67eaec2d94b55a.provenance.json) — Luau basics
- [Fence 3 — 6 lines](../Snippets/89/index--89edcd8aa429722d6ff2.luau) · [all provenance](../Snippets/89/index--89edcd8aa429722d6ff2.provenance.json) — Luau basics
- [Fence 4 — 9 lines](../Snippets/a6/index--a632df2dc5b65cf9a873.luau) · [all provenance](../Snippets/a6/index--a632df2dc5b65cf9a873.provenance.json) — Luau basics
- [Fence 5 — 8 lines](../Snippets/a2/index--a2fa0fa1ecf0fc587678.luau) · [all provenance](../Snippets/a2/index--a2fa0fa1ecf0fc587678.provenance.json) — Luau basics
- [Fence 6 — 9 lines](../Snippets/5f/index--5f396ea19110c2562ea1.luau) · [all provenance](../Snippets/5f/index--5f396ea19110c2562ea1.provenance.json) — Luau basics
- [Fence 7 — 9 lines](../Snippets/01/index--012219d543a0f65ce354.luau) · [all provenance](../Snippets/01/index--012219d543a0f65ce354.provenance.json) — Your first script
- [Fence 9 — 2 lines](../Snippets/7c/index--7cc1ceaf90549c30e342.luau) · [all provenance](../Snippets/7c/index--7cc1ceaf90549c30e342.provenance.json) — Your second script

### scripting/module.md

[Read the containing document](../../Documents/scripting/module.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/1e/module--1e7c916241ea1e7d014e.luau) · [all provenance](../Snippets/1e/module--1e7c916241ea1e7d014e.provenance.json) — Anatomy of a module script
- [Fence 2 — 18 lines](../Snippets/28/module--2817b55d881af8455c22.luau) · [all provenance](../Snippets/28/module--2817b55d881af8455c22.provenance.json) — Anatomy of a module script
- [Fence 9 — 28 lines](../Snippets/3f/module--3f6f7669f611a23dad93.luau) · [all provenance](../Snippets/3f/module--3f6f7669f611a23dad93.provenance.json) — Encapsulation
- [Fence 10 — 5 lines](../Snippets/6d/module--6dc514c4ded82f826056.luau) · [all provenance](../Snippets/6d/module--6dc514c4ded82f826056.provenance.json) — Encapsulation
- [Fence 11 — 7 lines](../Snippets/eb/module--ebe660ac58028307ce04.luau) · [all provenance](../Snippets/eb/module--ebe660ac58028307ce04.provenance.json) — Encapsulation

### scripting/services.md

[Read the containing document](../../Documents/scripting/services.md) before combining or changing these fragments.

- [Fence 1 — 22 lines](../Snippets/63/services--63b21a3e52340a1df9b4.luau) · [all provenance](../Snippets/63/services--63b21a3e52340a1df9b4.provenance.json) — Services

## Related responsibilities

[All subjects](../README.md) · [Instances events and lifecycle](03%20Instances%20events%20and%20lifecycle.md) · [Education and staged learning exercises](18%20Education%20and%20staged%20learning%20exercises.md)

