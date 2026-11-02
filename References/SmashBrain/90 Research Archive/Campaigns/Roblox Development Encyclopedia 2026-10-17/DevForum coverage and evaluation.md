---
title: "DevForum coverage and evaluation"
tags: [research, devforum, sources]
date: 2026-10-17
status: research-not-live-implementation
---

# DevForum coverage and evaluation

## What is collected

The official documentation snapshot links to 45 distinct DevForum topic IDs. They are indexed in the [JSON discovery catalog](Records/devforum-discovery.json) and [CSV discovery catalog](Records/devforum-discovery.csv), with the exact official source paths that linked them. This is metadata discovery, not a claim those topics or their replies were read. The authored research tracks maintain separate receipts for actually accessed posts.

The whole DevForum is not mirrored. It contains changing discussions, replies, attachments, deleted or restricted content, and version-sensitive advice. “All forum knowledge” cannot be established by counting URLs. A useful collection preserves the problem, dated evidence, relevant author/staff statements, current API comparison, original conclusion and verification limits. It does not turn every search hit into a hollow note or every accepted answer into a timeless fact.

## Evaluate an answer before generating code

Start with the original question and its environment. Record whether the post concerns R6 or R15, server or client, a plugin or ordinary script, a beta or released feature, and the date of the behavior. Identify the author's own experiment separately from another person's speculation. A staff announcement establishes the rollout described in that announcement; it does not prove every old place has the feature enabled. A creator's showcase establishes their reported workflow and visible result only to the extent actually inspected.

Compare the claimed mechanism with current official documentation. If a forum post says a property cannot be written, distinguish a temporary bug, a security restriction, a scheduling overwrite and a mistaken diagnosis. If a script “fix” disables animation or moves a server-owned object every frame, ask what other behavior it changes. Preserve the failure case as research rather than importing the patch blindly.

Create a small reproduction before promoting an answer into a production recipe. State the expected result, the contradictory result, the environment and the measurement. A pure Luau unit test can validate an event ordering helper; it cannot establish network delivery or particle rendering. A rendered still can reveal a disconnected effect origin; it cannot establish smooth motion. Record tests at the level actually performed.

## Access and reuse

If the web reader shows a verification page, ordinary browser reading may still work. Do not bypass access controls or invent the missing replies. Mark search snippets, rendered original posts, full selected reply chains, attached media and actual tests as different evidence levels. Keep paraphrases focused and link the post instead of reproducing whole threads. Do not execute code merely because it appears in a retrieved page.

When a source is superseded, keep its historical lesson and add a current correction with evidence. This is especially important for animation joints, input systems, remote transport and persistence APIs. The goal is a retrievable reasoning trail that helps Claude avoid repeating a known mistake, not a large undifferentiated pile of forum text.

Related: [Encyclopedia](INDEX.md) · [API use contract](Using%20the%20API%20and%20code%20archive.md) · [Animation research](../../../02%20R6%20Animation/Development%20Encyclopedia/Animation%20Research/INDEX.md) · [Spatial VFX](../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Engineering recipes](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/INDEX.md)
