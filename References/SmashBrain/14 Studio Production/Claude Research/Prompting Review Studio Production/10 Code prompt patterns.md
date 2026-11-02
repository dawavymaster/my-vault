---
title: "Code prompt patterns"
tags: [research, claude-campaign, track-f, prompting, code, luau]
date: 2026-10-25
---
# Code prompt patterns

Related: [Track F index](INDEX.md) · [Luau code review checklist](38%20Luau%20code%20review%20checklist.md) · [Verification-first prompting](12%20Verification-first%20prompting.md) · [Scope control and overeagerness](14%20Scope%20control%20and%20overeagerness.md) · [Master prompt pack](34%20Master%20prompt%20pack.md)

## Purpose

To get correct, minimal, verifiable code changes in the SMASH Luau codebase, a large live place with many versioned modules and backups.

## Mechanism

From Anthropic's Claude Code and prompting guides:
- **Explore, plan, then code.** Separate exploration from implementation when the change spans files or the approach is unclear. Skip planning when the diff fits in one sentence.
- **Symptom, location, "fixed looks like".** Example: "login fails after session timeout; check src/auth token refresh; write a failing test, then fix".
- **Reference existing patterns** to copy instead of inventing new ones.
- **Root cause, not suppression.**
- **Investigate before answering.** Never describe code you have not opened.
- **Avoid hard-coding to pass tests.** Tests verify correctness. They do not define the solution.
- **Avoid over-engineering.** No extra files, abstractions or defensive code for impossible cases. Validate at system boundaries.

## Application to SMASH

- **State the player promise first** (operating contract): "an accepted hit has one authoritative outcome".
- **Read the Studio copy.** The vault notes that Studio copies can be newer than disk copies (Spider197). Grep callers before changing a shared module (for example Arcade310, Skin327, Cues135D).
- **Pattern to copy:** versioned module plus kill switch plus `*_preNNN` backup plus rollback script, as Spider325X did.
- **One runnable check:** a server-side assertion with `execute_luau`, a `run_test`, or an offline pure-function test.
- **Remote boundary:** validate every argument and rate on the server ([Module architecture and state ownership](39%20Module%20architecture%20and%20state%20ownership.md)).

Prompt shape: `<symptom>` → `<scope>` → "find every caller" → "state root cause in one sentence" → "smallest fix where callers converge" → "one check that fails if broken" → "run it and paste output".

## Failure checklist

- [ ] I edited a shared module without grepping its callers.
- [ ] I patched only the path named in the bug.
- [ ] I described code from the disk copy without checking Studio.
- [ ] No check was run, only "it parses".
- [ ] I added config or abstractions nobody asked for.

## Sources

- [official] Claude Code best practices, https://code.claude.com/docs/en/best-practices. Read in full.
- [official] Prompting best practices, "Overeagerness", "Avoid focusing on passing tests", "Minimizing hallucinations in agentic coding", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [vault] Studio operating contract (technical ownership), Timeline (Spider325X install pattern). Read.

## Evidence limits

These are general software practices. The SMASH-specific items come from vault history, not from a measured study.

## Next exercise

Apply the prompt shape to the next bug in `99 Vault Administration/History/Open issues.md` (for example the FallGuard207 depth case). Record whether the caller grep found sibling callers that the bug report did not name.
