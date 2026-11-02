---
title: "Subagent brief design and effort scaling"
tags: [research, claude-campaign, track-f, prompting, subagents, orchestration]
date: 2026-10-25
---
# Subagent brief design and effort scaling

Related: [Track F index](INDEX.md) · [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md) · [Agent workflow patterns](11%20Agent%20workflow%20patterns.md) · [Red-team and independent review](29%20Red-team%20and%20independent%20review.md) · [Helper agents](../../Workflows/Helper%20agents.md)

## Purpose

To decide when to use a helper and how to brief it, so delegation adds speed or an independent check instead of drift, duplication and lost context.

## Mechanism

From Anthropic's multi-agent research system:
- **Brief contents.** Each subagent needs an objective, an output format, guidance on tools and sources, and clear boundaries. A vague brief caused duplicated and off-target work.
- **Effort rules in the prompt.** Agents judge effort poorly. Anthropic's scale: one agent with 3 to 10 tool calls for simple lookups, 2 to 4 subagents for comparisons, more only for large research.
- **Failure modes.** Too many subagents for simple tasks, endless searching for things that do not exist, agents distracting each other, and duplicated coverage.
- **Judge outcomes, not paths.** Evaluate the end state.

From the prompting guide: recent Claude models delegate readily and can over-delegate. Use subagents for parallel, isolated or independent work, and work directly for simple or sequential tasks and single-file edits.

From Claude Code: a subagent sees only what you pass it. Its report is a summary, so detail is lost both ways. Use subagents to keep exploration out of the main context, and as fresh reviewers.

## Application to SMASH

- **When to delegate:** independent parallel work with disjoint files (a Figma UI helper and a catalog-hair helper ran in parallel on 2026-10-25), or an independent review.
- **When not to:** a single asset where the coordinator needs the visual context, or anything where the helper would need the coordinator's unseen reasoning.
- **Brief every helper with the [template](33%20Helper%20brief%20template%20for%20visual%20tasks.md).** Name owned files so writers never overlap, and set a mode (research, candidate or install) so nothing goes live by accident.
- **Effort line:** "one asset, two to three iterations, no further helpers".
- **The handoff must carry evidence paths, not adjectives.** The coordinator opens the images before relaying.

## Failure checklist

- [ ] The brief had no output format, and the report came back as prose with no paths.
- [ ] Two helpers wrote the same Studio container.
- [ ] I delegated a task I needed to see myself.
- [ ] I relayed a helper's "looks great" without opening its images.
- [ ] The reviewer helper was given the builder's conclusions.

## Sources

- [official] Anthropic, "How we built our multi-agent research system", https://www.anthropic.com/engineering/multi-agent-research-system. Read via a fetched summary.
- [official] Prompting best practices, "Subagent orchestration", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [official] Claude Code best practices, "Use subagents for investigation", "Add an adversarial review step", https://code.claude.com/docs/en/best-practices. Read.

## Evidence limits

Anthropic's numbers come from research tasks. Visual production may need different effort scales. Helper performance in SMASH has not been measured systematically.

## Next exercise

For the next three delegated tasks, log: the brief length, the number of returns or questions, whether the files stayed disjoint, and whether the evidence paths were present. Adjust the template from the results.
