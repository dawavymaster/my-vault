---
title: "Red-team and independent review"
tags: [research, claude-campaign, track-f, verification, review, red-team]
date: 2026-10-25
---
# Red-team and independent review

Related: [Track F index](INDEX.md) · [Candid review and the Braintrust](24%20Candid%20review%20and%20the%20Braintrust.md) · [Subagent brief design](06%20Subagent%20brief%20design.md) · [Master prompt pack](34%20Master%20prompt%20pack.md)

## Purpose

To have candidates checked by a reviewer that does not share the builder's assumptions, so errors baked into the spec (like the lunge beat sheet) can be caught.

## Mechanism

- **Fresh context.** Claude Code recommends a reviewer in a fresh subagent context that sees only the diff and the criteria, not the reasoning that produced it, so it judges the work on its own terms. A writer/reviewer split avoids bias toward one's own work.
- **Refutation framing.** A verification agent should *try to refute* the result.
- **Over-reporting risk.** A reviewer asked to find gaps will find some even in sound work. Restrict findings to correctness and stated requirements, and treat the rest as optional, or over-engineering follows.
- **Best-of-N.** Independent runs that disagree flag uncertainty ([hallucination guide](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)).

## Application to SMASH

- **What the reviewer gets:** the owner's words, the raw references (wide sheets and the clip), the approved example, the candidate evidence and the pre-ship checklist.
- **What the reviewer must not get:** the builder's beat sheet, design rationale or self-assessment. Otherwise it inherits the misread. The Spider325X coordinator review compared the clips with the wrong beat sheet and passed the lunge.
- **Red-team questions:** "If the owner hates this, why?" "Which owner word is not visible?" "Which stage was not checked?"
- **Filter:** report only gaps against owner words or SMASH rules. The coordinator decides what to act on and records declined notes.

## Failure checklist

- [ ] The reviewer received the builder's interpretation.
- [ ] The reviewer reviewed text claims, not images.
- [ ] I acted on every nit and over-built.
- [ ] Disagreement between independent reads was ignored.

## Sources

- [official] Claude Code best practices, "Add an adversarial review step", "Run multiple Claude sessions" (writer/reviewer), https://code.claude.com/docs/en/best-practices. Read in full.
- [official] Reduce hallucinations (best-of-N), https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations. Read.
- [vault] Timeline 2026-10-24 Spider325X coordinator compare. Read.

## Evidence limits

The claim that an independent reviewer would have caught the misread is plausible but untested. The helper review itself also had access to the reference.

## Next exercise

On the next animation, run two reviewers, one with the beat sheet and one without. Compare their findings.
