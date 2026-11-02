---
title: "Scope control and overeagerness"
tags: [research, claude-campaign, track-f, prompting, scope, safety]
date: 2026-10-25
---
# Scope control and overeagerness

Related: [Track F index](INDEX.md) · [Code prompt patterns](10%20Code%20prompt%20patterns.md) · [Feature kickoff document](19%20Feature%20kickoff%20document.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To deliver exactly what was asked at high quality, without unrequested features, rewrites or risky live actions, while still finishing the job fully.

## Mechanism

Anthropic documents two opposite tendencies, both of which need managing:
- **Overeagerness.** Recent models may over-engineer: extra files, abstractions, flexibility nobody asked for. Their sample prompt says to change only what is requested or clearly necessary, to skip docs and defensive code for impossible cases, and not to build for hypothetical futures.
- **Under-ambition.** Models follow instructions precisely. If you want "fully featured", say so.

**Reversibility.** Take local, reversible actions freely. Ask before destructive, hard-to-reverse or externally visible actions ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)).

## Application to SMASH

- **Quality inside scope, no creep outside it.** A skin request does not authorise reworking Skin089. A UI border request does not authorise new screens. Do it fully inside the boundary: the remaining rounded hero cards in the UI327 task were in scope and were left open, which counts as under-delivery.
- **Live-game boundaries:** no publishing, no account or permission changes, backups before edits, kill switches for new systems. These are already owner rules.
- **Owner decisions vs routine choices:** do not ask the owner to choose implementation details. Do ask when a choice changes what he will see (for example "is this a spin or a twist?").

## Failure checklist

- [ ] I changed a shared module "while I was there".
- [ ] I left part of the requested scope unconverted and did not say so.
- [ ] I asked the owner a routine technical question.
- [ ] I took an irreversible action without a backup.

## Sources

- [official] Prompting best practices, "Overeagerness", "Balancing autonomy and safety", "Be clear and direct", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [vault] Studio operating contract, Backups and naming workflow (title only). Read.

## Evidence limits

General guidance applied to SMASH. Not measured.

## Next exercise

For the next task, write a two-line scope statement (in and out) before starting, and compare it with the delivered diff at the end.
