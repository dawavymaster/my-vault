---
title: "Clear, direct prompts with motivation"
tags: [research, claude-campaign, track-f, prompting, anthropic]
date: 2026-10-25
---
# Clear, direct prompts with motivation

Related: [Track F index](INDEX.md) · [Master prompt pack](34%20Master%20prompt%20pack.md) · [XML structure and grounding](02%20XML%20structure%20and%20long-context%20grounding.md) · [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md)

## Purpose

To write instructions to Claude (or from Claude to a helper) that a capable newcomer could follow without guessing. Most of this session's misses started as a gap between what the owner meant and what the brief said.

## Mechanism

Anthropic's guide asks you to treat Claude like a brilliant new employee who does not know your norms. Its test: show the prompt to a colleague with no context, and if they would be confused, Claude will be too. Three rules follow.
- **Say the output you want**, including its format and constraints. If you want more than the minimum, ask for it explicitly. Current models follow instructions precisely rather than inferring an ambitious intent.
- **Give the reason.** "Never use ellipses because a text-to-speech engine reads this" works better than "NEVER use ellipses". The model generalises from the reason to cases the rule did not list.
- **Number the steps** when order or completeness matters.

The Claude Code guide adds: reference specific files, name constraints, point to existing patterns to copy, and describe the symptom, the likely location and what "fixed" looks like. Emphasis such as "IMPORTANT" works only if it is rare. If many lines shout, none stands out.

## Application to SMASH

- Every rule passed to a helper gets its reason attached. "No bulky shells because the owner rejected the 327 shells and approved the lantern method" lets a helper also avoid thick chest plates, which the bare rule never listed.
- "Look EXACTLY like the clip" must be expanded into the observable beats (jump height, spin, overhead punch, slam). An adjective alone is not a spec.
- Point to existing patterns: "build like YellowBatman099" and "use the Arcade310 plate() kit". This is the SMASH version of "follow HotDogWidget.php".
- CLAUDE.md is already long. Anthropic warns that bloated instruction files get ignored. Put task detail in vault notes and skills, and keep the always-loaded rules short.

## Failure checklist

- [ ] A newcomer could not tell from my prompt what "done" looks like.
- [ ] A rule has no reason.
- [ ] I used an adjective ("better", "fluid", "detailed") without observable criteria.
- [ ] I did not point to an existing example to copy.
- [ ] More than two lines in the prompt are in capitals or marked IMPORTANT.

## Sources

- [official] Anthropic, Prompting best practices, sections "Be clear and direct", "Add context to improve performance", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read in full.
- [official] Claude Code best practices, "Provide specific context in your prompts", "Write an effective CLAUDE.md", https://code.claude.com/docs/en/best-practices. Read in full.

## Evidence limits

Anthropic's guidance is general. Its examples are not about game art. The benefit for SMASH is argued, not measured.

## Next exercise

Take the original Haymaker brief and rewrite it with this note: observable beats, reasons and a pattern to copy. Have a fresh helper summarise the move from the brief alone, and check whether "high jump" and "air spin" appear.
