---
title: "Agent workflow patterns for SMASH production"
tags: [research, claude-campaign, track-f, agents, workflow, orchestration]
date: 2026-10-25
---
# Agent workflow patterns for SMASH production

Related: [Track F index](INDEX.md) · [Subagent brief design](06%20Subagent%20brief%20design.md) · [Red-team and independent review](29%20Red-team%20and%20independent%20review.md) · [Task router](../../Studio%20Playbook/Task%20router.md)

## Purpose

To choose the right multi-step structure for a task: chain, route, parallelise, orchestrate or evaluate-and-refine, instead of always spawning helpers or always doing everything in one pass.

## Mechanism

Anthropic's "Building effective agents" describes five workflow patterns and one principle: start simple and add complexity only when it measurably helps.

| Pattern | What it is | When |
| --- | --- | --- |
| Prompt chaining | Sequential steps with checks (gates) between them | Task splits into fixed stages |
| Routing | Classify, then send to a specialist prompt | Distinct task types |
| Parallelization | Sectioning (split independent parts) or voting (same task several times) | Independent parts, or when a second opinion helps |
| Orchestrator-workers | A lead decides subtasks at runtime and synthesises | Subtasks cannot be known up front |
| Evaluator-optimizer | One generates, another evaluates against criteria, loop | Clear criteria, and iteration measurably helps |

The article also stresses tool design: treat tool docs like a docstring for a junior developer, and "poka-yoke" the tools so mistakes are hard to make. Its example: requiring absolute paths removed a whole error class.

## Application to SMASH

- **Chaining with gates for visual assets:** reference study → beat sheet read-back (gate: every owner word mapped) → blockout → capture (gate: side-by-side) → polish → pre-ship checklist (gate). A failed gate goes back one step, not forward.
- **Routing:** the [Task router](../../Studio%20Playbook/Task%20router.md) already does this with `smash-*` leads.
- **Voting for reference reading:** for an ambiguous clip, have two fresh helpers independently write the one-sentence summary from the wide sheets. If they disagree, ask the owner. This would likely have flagged "lunge vs jump".
- **Evaluator-optimizer:** the builder iterates against a reviewer that holds the checklist and the references. Criteria must be concrete or the loop wanders.
- **Poka-yoke the pipeline:** make YAW a required installer argument with no default. Make capture scripts always include a front view and a 1-stud cube. Mistakes become hard to make instead of easy to forget.

## Failure checklist

- [ ] I used an orchestrator with five helpers for a one-asset task.
- [ ] A chain had no gates, so a wrong beat sheet flowed straight into animation.
- [ ] The evaluator had vague criteria ("does it look good?").
- [ ] A known recurring mistake is still prevented only by memory, not by tool design.

## Sources

- [official] Anthropic, "Building effective agents", https://www.anthropic.com/engineering/building-effective-agents. Read via a fetched summary.
- [official] Prompting best practices, "Chain complex prompts" (self-correction chain), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.

## Evidence limits

The patterns are documented by Anthropic. Their fit to SMASH is argued here. Voting on reference readings is a proposal and has not been tried.

## Next exercise

Run the voting experiment: two fresh helpers summarise the Inferno Charge clip from the original tight sheets, and two from wide sheets. Compare how often each group says "jump".
