---
title: Creative disagreement and cheap alternatives
date: 2026-10-24
tags: [smash, studio-methods, creative-review, iteration, production]
type: applied-study
source_mode: primary-article-and-report-text
implementation: false
---

# Creative disagreement and cheap alternatives

Professional context comes from [Capcom's Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) and [Riot's 2XKO development account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/). The bounded source facts are centralized in [Sources](SOURCES.md). This note proposes an original review method for SMASH and Claude. It does not claim that a single AI can replace the judgment, testing, and production capacity of those studios.

Creative disagreement becomes expensive when the team argues about vague labels. More cinematic, more powerful, less robotic, and higher quality can each hide several different concerns. Convert feedback into a claim about the viewer or player experience. A pose may fail to communicate weight. A camera may obscure contact. A model may miss a reference silhouette. A sequence may repeat its strongest beat too early. These claims can be tested through small alternatives instead of a complete rebuild.

Separate constraints, hypotheses, and preferences. Constraints include current gameplay rules, approved locomotion and UI, technical limits, and required reference features. Hypotheses predict an effect: holding the anticipation longer may improve recognition. Preferences express taste: a lower camera may feel more intimidating. All three matter, but they have different decision rules. A preference cannot waive a broken contact requirement. A hypothesis should not become a permanent rule until it survives relevant evidence. A constraint should identify its authority and scope.

For a hypothetical Hulk cutscene, suppose one reviewer asks for faster pacing while another asks for greater weight. Do not average their requests into a moderately fast version. Build two cheap tests from the same rough take. One changes the spacing into contact while preserving the preparation. Another changes the pause after impact while preserving approach speed. Review the full phrase, not only the strongest frame. The conflict may disappear once both reviewers see which part of the rhythm they actually meant.

Choose the cheapest artifact that can answer the question. A silhouette sketch can answer some shape questions. A stepped animation can answer pose and staging questions. A rough camera pass can answer geography. A final textured render is needed only for questions that depend on material or lighting. Overproducing an early variant makes the team emotionally and practically reluctant to discard it. Claude should state why the selected prototype fidelity is sufficient and what it cannot establish yet.

Give reviewers a shared comparison setup. Keep camera, timing, and presentation constant except for the variable under review where possible. Ask each reviewer to describe what they see before offering a score. Then ask which intended outcome each version supports and what tradeoff it introduces. A score without an explanation often rewards polish, familiarity, or the author's preferred framing. Reference similarity should be assessed against named features rather than a general impression that the result looks close enough.

Decision rights should be explicit. The owner decides product direction and accepted taste. The implementation review checks correctness and feasibility. The animation review checks performance and contact. A specialist can provide strong evidence without silently expanding scope. Claude should surface a conflict when a proposed improvement violates a current instruction, not resolve it by rewriting the instruction. It can still continue independent work that does not depend on that decision. This prevents one ambiguous review comment from stalling the entire production effort.

Keep a short decision record: question, alternatives, evidence, chosen direction, rejected tradeoff, and trigger for reconsideration. The record should be useful to the next session without reproducing every message. A decision may be provisional when evidence is incomplete. That is healthier than false certainty. If the owner says the result is not good, the next response should identify a concrete diagnosis and a reviewable alternative, not merely add more adjectives to the prompt or generate another undirected pass.

Failure signatures include contradictory feedback merged blindly, final-quality work before staging approval, unexplained numeric grading, and repeated iterations with no preserved lesson. Pass when a review produces a specific choice and a reason tied to the intended experience. Fail when the team cannot explain what changed between versions. The objective is not unanimous praise; it is a deliberate result whose tradeoffs are understood and whose important constraints remain intact.

**Claude production prompt:** Translate this feedback into constraints, hypotheses, and preferences. Propose two inexpensive alternatives that isolate the disputed quality. Explain what each test can establish, preserve approved systems, and request only the decision that remains genuinely ambiguous. Record the selected tradeoff and the evidence needed before final polish.

## Related

- [Hero recipes](15%20Hero%20content%20recipes%20and%20dependency%20records.md) preserves accepted decisions.
- [Release decisions](16%20Release%20stabilization%20and%20reversible%20decisions.md) distinguishes blockers from further polish.
- [First-pass fidelity review](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/11%20Reference%20fidelity%20and%20production%20reviews.md) defines reference-based acceptance.
- [Index](INDEX.md)
