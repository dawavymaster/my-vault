---
title: Hero content recipes and dependency records
date: 2026-10-24
tags: [smash, studio-methods, production, dependencies, content]
type: applied-study
source_mode: primary-article-and-report-text
implementation: false
---

# Hero content recipes and dependency records

The primary professional context is [Riot's 2XKO development and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) and [Capcom's Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf). See their bounded summaries in [Sources](SOURCES.md). This is an original SMASH content-recipe method, not a claim that either studio uses the exact manifest proposed here.

A hero is a set of connected deliverables, not a folder of impressive files. The playable behavior depends on move rules, animation, model proportions, attachments, VFX timing, sounds, UI text, camera behavior, and cleanup. A change to one can invalidate another. Create a small dependency record that explains those relationships. The goal is not to load every asset into every Claude prompt; it is to retrieve the exact dependencies affected by the task and preserve the decisions that must remain stable.

Start each move recipe with identity and version: confirmed hero, move name, source of current rules, intended fantasy, gameplay purpose, entry conditions, target contract, contact event, recovery, and failure exits. Link the approved reference and the specific observations extracted from it. A link to a long video without a timestamp or purpose is weak production context. State whether the reference was only discovered, downloaded, sampled, watched continuously, or reviewed with audio. These modes should never collapse into a generic studied label.

List dependencies by role. An animation source might depend on an R6 rig version and a named contact event. A VFX sequence might depend on an attachment orientation and the same event. A camera track might depend on actor spacing and a cancellation callback. A subtitle might depend on a voice-line version. Record each dependency's owner, editable source, exported artifact, and validation state. Do not assume filenames alone identify the correct version, and do not call an export tested simply because the file exists.

For a hypothetical Iron Man repulsor revision, suppose the wrist angle changes. The blast origin, recoil pose, camera composition, and sound accent may all need review. The manifest should reveal those affected relationships before Claude edits files. Unrelated walking and running remain outside scope; BZ1 locomotion and unchanged fliers stay preserved. If the change is limited to material treatment, the review may be narrower, but it still needs a contrast and readability check rather than a blanket pass.

Use a change-impact note rather than regenerating the whole hero. Record what changed, why, which dependencies were inspected, what was re-exported, and what evidence supports the result. Keep a previous accepted version recoverable through the project's existing process. Do not invent a new toolchain merely because a manifest can describe one. Eclipse, Blender, and VFX Forge have distinct authoring roles, and the actual supported exchange path must be verified. A written workflow is not proof that a plugin can perform a specific operation.

The recipe should include lifecycle obligations. A cinematic requires start, interruption, completion, and cleanup states, not just an attractive timeline. Effects need ownership and removal rules. Sounds need repetition and audience decisions. UI needs accepted and rejected states. A release packet should distinguish complete, conditionally accepted, untested, and blocked items. This reduces the temptation to declare a hero finished because the most visible asset looks good while its cancellation or targeting behavior remains undefined.

Failure signatures include multiple files named final with no accepted version, effects tied to guessed timing, rig changes that silently shift contacts, obsolete text after a move redesign, and references copied without explaining their relevance. Pass when a reviewer can trace a gameplay event through its animation, presentation, and cleanup dependencies. Fail when that trace requires rereading an entire chat history. The manifest should be compact enough to use and detailed enough to prevent the next edit from repeating a known mistake.

**Claude production prompt:** Build or update the move's dependency recipe before editing. Retrieve only the current rules, affected assets, and relevant reference observations. Identify downstream consequences of the proposed change and preserve unrelated approved systems. Report source, export, and runtime validation separately. Leave a concise change-impact record with unresolved dependencies and evidence links.

## Related

- [Localization semantics](10%20Localization%20as%20combat%20semantics.md) keeps text linked to current rules.
- [Release stabilization](16%20Release%20stabilization%20and%20reversible%20decisions.md) uses the dependency record during rollback decisions.
- [Blender and Eclipse handoff](../../../../../02%20R6%20Animation/Studio%20Practice/Animation%20Studio%20Methods/08%20Blender%20and%20Eclipse%20handoff%20acceptance.md) defines exchange evidence boundaries.
- [Index](INDEX.md)
