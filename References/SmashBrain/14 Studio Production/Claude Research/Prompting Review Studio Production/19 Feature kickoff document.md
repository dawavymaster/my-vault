---
title: "Feature kickoff document"
tags: [research, claude-campaign, track-f, production, kickoff, spec]
date: 2026-10-25
---
# Feature kickoff document

Related: [Track F index](INDEX.md) · [Greenlight gates and the Cerny Method](15%20Greenlight%20gates%20and%20the%20Cerny%20Method.md) · [Definition of done](20%20Definition%20of%20done.md) · [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To start each owner request with a one-page kickoff that fixes the intent, the scope, the acceptance evidence and the risks before work begins. It turns the owner's message into a spec that can be checked.

## Mechanism

Studios open features with a kickoff or one-pager: goal, player experience, scope in and out, dependencies, risks, acceptance criteria, owner. Claude Code's guide gives the AI equivalent. For larger features, interview the requester and write a self-contained spec that names files and interfaces, states what is out of scope and ends with an end-to-end verification step. Then start a fresh session to implement it. Postmortem literature repeatedly blames late discovery of mismatched expectations between design and implementation ([Game Developer feature](https://www.gamedeveloper.com/pc/feature-what-went-wrong-learning-from-past-postmortems-)).

## Application to SMASH: template

```markdown
# Kickoff: {feature} ({date})
Owner's words (verbatim): "..."
Player promise: one sentence.
Read-back: my reading in observable terms (beats, silhouette, states). Owner confirmed? yes / no / not available
References: packet path (target, approved method, anti-reference)
Scope in: ...   Scope out: ...
Rules in force: dated owner lines that apply
Gameplay contract (abilities): startup, active, recovery, cooldown, counterplay, control-denial check
Acceptance evidence: which images or clips, which checklist
Risks (pre-mortem top 3): ...
Gates: G0 understanding -> G1 blockout -> G2 candidate -> G3 install
Rollback: backups, kill switch
```

Store it in the hero or system note. It is short by design.

## Failure checklist

- [ ] No read-back line, so my interpretation was never written down.
- [ ] Scope-out is empty.
- [ ] Acceptance is "owner likes it" with no evidence named.
- [ ] Risks were not considered.

## Sources

- [official] Claude Code best practices, "Let Claude interview you" (self-contained specs with an end-to-end verification step), https://code.claude.com/docs/en/best-practices. Read.
- [secondary] Game Developer, "What went wrong? Learning from past postmortems", https://www.gamedeveloper.com/pc/feature-what-went-wrong-learning-from-past-postmortems-. Read via a fetched summary.
- [vault] Studio operating contract (player promise, ability contract). Read.

## Evidence limits

The template is an adaptation and has not been used on a real request yet.

## Next exercise

Fill the kickoff for the next request in under ten minutes, then compare its acceptance section with what the owner actually judged.
