---
title: Review decisions with explicit authority
date: 2026-10-24
tags: [smash, professional-library, production, review, claude]
type: applied-study
implementation: false
---

# Review decisions with explicit authority

Evidence context: [Capcom Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) (previously read primary report text); [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Different reviewers can be correct about different parts of the same artifact. The owner may reject its tone, an animator may identify weak contact, an engineer may find a lifecycle defect, and a player may misunderstand the cue. A decision record should preserve those distinct concerns rather than average them into one score. This prevents Claude from treating confident technical language as permission to override creative direction or current rules.

Classify feedback by authority and evidence. Current user instructions define scope and accepted preferences. Inspected implementation defines what the game presently does. Primary documentation informs technical capability. Reference analysis informs artistic choices. Community reports suggest questions. None of these categories should silently replace another. A historical vault note cannot override a newer owner correction merely because it is longer.

For a hypothetical camera revision, the owner may prefer a lower angle while the readability review shows that contact becomes hidden. Present a concrete alternative that retains the desired feeling while exposing the action. Do not respond by ignoring the preference or by shipping a visually confusing shot. The review should state the tradeoff and identify which part needs a decision versus which part can be resolved through a small experiment.

Separate required fixes from optional improvements. A broken target reference is not a matter of taste. A different color palette may be a preference. A suspected performance issue needs measurement. This classification helps prioritize work and prevents every comment from becoming an equal blocker. It also reduces usage: Claude can retrieve and address the relevant evidence instead of repeatedly redesigning the entire feature.

Keep decisions reversible where possible. Record the accepted version, reason, and condition that would justify reopening the question. A provisional decision is legitimate when the evidence is incomplete. Do not conceal uncertainty behind an expert persona. The value of a professional process is that it can revise itself when new evidence appears while preserving the reasoning that led to the earlier choice.

Pass when the final action respects current authority, addresses demonstrated defects, and explains unresolved tradeoffs. Fail when specialist confidence becomes scope expansion, when popular community opinion overrides project intent, or when a low score contains no actionable evidence. The artifact should leave the next reviewer with a clear question rather than a pile of conflicting adjectives.

**Prompt:** Classify feedback by authority, evidence, and required decision. Resolve testable questions with the smallest experiment, preserve current instructions, and present concrete alternatives for genuine tradeoffs. Record accepted scope and conditions for reconsideration.

Related:
- [[31 Diagnostic records that survive handoff]]
- [[35 Scope cuts that preserve the intended experience]]
- [[36 Content acceptance by evidence type]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
