---
title: "Thinking and reflection after tool results"
tags: [research, claude-campaign, track-f, prompting, thinking, self-review]
date: 2026-10-25
---
# Thinking and reflection after tool results

Related: [Track F index](INDEX.md) · [Eyes on the artifact](26%20Eyes%20on%20the%20artifact.md) · [Verification-first prompting](12%20Verification-first%20prompting.md) · [Pre-mortem for visual tasks](27%20Pre-mortem%20for%20visual%20tasks.md)

## Purpose

To use Claude's reasoning where it pays off: after a screenshot, a render or a test result comes back, before deciding the next step. Not in endless upfront deliberation.

## Mechanism

Current Claude models use adaptive thinking. The model decides how much to reason based on the effort setting and on task difficulty. Anthropic's guide recommends prompting for *interleaved* reflection: after receiving tool results, think about their quality and the best next step before acting. The guide also warns about overthinking: pick an approach and commit, and revisit it only when new information contradicts it. Prompting can make reflection more or less frequent.

For visual work, reflection should start from the image itself. "What do I actually see in this capture, compared with the reference?" is a different question from "did my script run?"

## Application to SMASH

After every capture, ask three things before the next tool call:
1. **What is in the image?** Describe it plainly: facing, silhouette, scale, colours, anything unexpected. Do this before comparing with intent.
2. **What differs from the reference or approved example?** List the differences.
3. **Does this capture prove anything?** A dark viewport, a camera behind the rig or a cropped frame proves nothing. Re-capture.

Commit rule: when a fix is chosen, run it and check. Do not re-plan three times. But two failed fixes in a row mean the diagnosis is wrong. Go back to observation ([Context management](13%20Context%20management%20and%20long-horizon%20state.md) on clearing after repeated corrections).

## Failure checklist

- [ ] I moved on after a capture without describing what is in it.
- [ ] I judged the image by what I intended, not by what is there.
- [ ] I kept re-planning without acting.
- [ ] I tried a third variant of a failed fix instead of re-diagnosing.

## Sources

- [official] Prompting best practices, "Thinking and reasoning" (overthinking, leveraging interleaved thinking, sample prompts), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.

## Evidence limits

Anthropic does not publish numbers on how reflection prompts affect visual QA specifically. The three questions are an original adaptation.

## Next exercise

On the next Studio capture loop, write the three answers into the work log for each capture. Afterwards, count how many captures were found to prove nothing.
