---
title: "Context management and long-horizon state"
tags: [research, claude-campaign, track-f, prompting, context, state]
date: 2026-10-25
---
# Context management and long-horizon state

Related: [Track F index](INDEX.md) · [Subagent brief design](06%20Subagent%20brief%20design.md) · [Postmortems and the rejection log](23%20Postmortems%20and%20the%20rejection%20log.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To keep long SMASH sessions (many hours, many helpers, compactions) accurate: rules not forgotten, failed approaches not repeated, state recoverable.

## Mechanism

- **Context is the main constraint.** Performance degrades as the context window fills. Earlier instructions get "forgotten" ([Claude Code best practices](https://code.claude.com/docs/en/best-practices)).
- **Two failed corrections means start fresh.** After correcting the same issue twice, the context is polluted with failed approaches. A clean start with a better prompt usually wins.
- **Persist state outside the context.** Use structured files for status (JSON test lists), free text for progress notes, and git or backups for checkpoints. A fresh window can rediscover state from files ([prompting guide, long-horizon](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)).
- **Compaction instructions.** Tell the harness what must survive a summary (modified files, test commands).
- **Keep exploration in subagents** so the main thread holds decisions, not file dumps.

## Application to SMASH

- The vault is the persistent state: `99 Vault Administration/History/Timeline.md`, `99 Vault Administration/History/Open issues.md` and hero notes. After compaction, re-read the task's hero note and the last Timeline lines rather than trusting the summary. The operating contract already asks for this.
- **Rejection memory:** the owner's rejected approaches must survive compaction. Keep them in Owner preferences with dates and in the [rejection log](23%20Postmortems%20and%20the%20rejection%20log.md), not only in chat.
- **Two-strike rule for visual fixes:** if the same visual defect survives two fixes, stop and re-observe from the reference ([Thinking and reflection](04%20Thinking%20and%20reflection%20after%20tool%20results.md)). Consider handing the next attempt to a fresh helper with a better brief.
- **Long-task checkpoint:** before risky Studio edits, record the backup name and the rollback path in the Timeline. This is the SMASH equivalent of a git commit.

## Failure checklist

- [ ] After compaction I acted on the summary without re-reading the vault note.
- [ ] I tried a third fix in the same polluted thread.
- [ ] A rejection lived only in chat and was lost.
- [ ] The main context filled with raw file dumps that a subagent could have read.

## Sources

- [official] Claude Code best practices (context, course-correct, manage context, failure patterns), https://code.claude.com/docs/en/best-practices. Read in full.
- [official] Prompting best practices, "Long-horizon reasoning and state tracking", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.

## Evidence limits

General guidance. No SMASH measurement of compaction losses exists.

## Next exercise

After the next compaction, list three facts the summary kept and three it dropped, by comparing it with the vault. Add the dropped kinds to a compaction instruction.
