---
title: "Evidence ledgers for assistant work"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Evidence ledgers for assistant work

Related: [Discipline index](INDEX.md) · [Acceptance gates and owner handoff](Acceptance%20gates%20and%20owner%20handoff.md) · [Source of truth and artifact lineage](Source%20of%20truth%20and%20artifact%20lineage.md) · [Evidence levels for reference studies](../../Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)

An assistant handoff should expose the basis of each important claim. Maintain a compact ledger of sources consulted, files created, observations made, tests executed and unresolved limits. Separate downloaded reference media from watched footage and separate written implementation proposals from code that actually ran.

Roblox's project and testing documentation distinguish artifacts from runtime checks. [Projects](https://create.roblox.com/docs/projects) [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) The proposed SmashBrain workflow extends that distinction across research tools. A successful file write proves the note exists; it does not prove the advice is current, the source was visually reviewed or the game satisfies the note's acceptance criteria.

At integration, compare helper manifests with actual files, check local links and inspect samples for unsupported claims or repeated filler. Record the count method so raw Markdown paths and repeated metadata are not presented as substantive prose. Preserve useful limitations, such as a source retrieved through official search excerpts or a missing hardware test. Link the ledger to the relevant production notes, allowing later assistants to retrieve a focused evidence chain instead of reloading enormous transcripts. Do not describe the vault as permanently training a model. Its value is accessible, trustworthy context that improves decisions when it is read and applied carefully.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Evidence labels and test completion](../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Evidence%20labels%20and%20test%20completion.md) — Handoffs must preserve the difference between preparation, observation and executed checks.
<!-- /development:bridge -->
