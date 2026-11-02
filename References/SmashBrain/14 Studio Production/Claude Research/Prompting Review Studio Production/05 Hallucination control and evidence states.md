---
title: "Hallucination control and evidence states"
tags: [research, claude-campaign, track-f, prompting, hallucination, evidence]
date: 2026-10-25
---
# Hallucination control and evidence states

Related: [Track F index](INDEX.md) · [XML structure and grounding](02%20XML%20structure%20and%20long-context%20grounding.md) · [Eyes on the artifact](26%20Eyes%20on%20the%20artifact.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

To stop Claude from stating things it has not checked: about code, about a clip or image, or about whether a change works in Studio.

## Mechanism

Anthropic's hallucination guide lists three basic techniques and several advanced ones.
- **Permission to say "I don't know".** Explicitly allowing uncertainty "can drastically reduce false information".
- **Direct quotes first** for long documents.
- **Citations with retraction.** After drafting, find a supporting quote for each claim. Remove any claim with no support.
- **Advanced:** best-of-N comparison (inconsistent answers flag a hallucination), iterative self-verification, and restricting answers to the supplied material.

For agentic coding, the prompting guide gives an `<investigate_before_answering>` block: never speculate about code you have not opened. The guide notes these methods reduce errors but do not eliminate them.

The vault already uses **evidence states**: metadata found, downloaded, sampled frames, continuous playback, audio reviewed, implemented and tested. Each state is a claim with its own proof. Calling a downloaded clip "watched" is a hallucination about one's own work.

## Application to SMASH

- **Evidence ladder for visual claims** (say which rung was reached):
  1. Read about it in a note.
  2. File exists or was downloaded.
  3. Stills sampled (which frames).
  4. Watched at normal speed.
  5. Built in source (Blender or Figma).
  6. Seen in Studio Edit.
  7. Seen in Play.
  8. Seen in multi-client.
- **Retraction pass on handoffs.** Before sending a report, check each sentence like "the mask hugs the face" for a capture path that shows it. No path, no sentence. Write "not verified" instead.
- **Code claims.** Read the script in Studio (`script_read` or grep) before saying what it does. The Studio copy can differ from the disk copy, as the vault notes for Spider197.

## Failure checklist

- [ ] I described a clip I had only seen as a thumbnail or contact sheet.
- [ ] I said "installed and working" when only Edit mode was checked.
- [ ] I described code from memory or from an old disk copy.
- [ ] My report has a claim with no file or output behind it.

## Sources

- [official] Reduce hallucinations, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations. Read in full.
- [official] Prompting best practices, "Minimizing hallucinations in agentic coding", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [vault] Studio operating contract (evidence states), Reference-first workflow. Read.

## Evidence limits

The ladder is the vault's own convention, extended here. Anthropic's techniques were documented for text tasks. The retraction pass for images is an adaptation.

## Next exercise

Run the retraction pass on the last three Timeline entries and mark any claim that lacks a capture path. File those under `99 Vault Administration/History/Open issues.md` as unverified.
