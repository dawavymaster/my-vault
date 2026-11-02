---
title: "Candid review and the Braintrust"
tags: [research, claude-campaign, track-f, production, review, feedback]
date: 2026-10-25
---
# Candid review and the Braintrust

Related: [Track F index](INDEX.md) · [Red-team and independent review](29%20Red-team%20and%20independent%20review.md) · [Side-by-side comparison method](25%20Side-by-side%20comparison%20method.md)

## Purpose

To run internal reviews that tell the truth about work in progress, before the owner has to, and to receive the owner's harsh feedback as useful data.

## Mechanism

Pixar's Braintrust, as described in summaries of Ed Catmull's *Creativity, Inc.*:
- Peers who are not on the project watch early material every few months and give candid notes.
- Notes target the work, not the person.
- The group has no authority to force changes. The director owns the decision.
- It works because of trust and because problems are surfaced early, when films are still "ugly babies".

The model's lesson for AI-assisted production: an honest reviewer must be **independent** (not the author), **focused on the work** and **early**.

## Application to SMASH

- **Internal Braintrust = a fresh reviewer helper** with the owner's words, the references and the candidate evidence, not the builder's reasoning ([Master prompt pack](34%20Master%20prompt%20pack.md), reviewer prompt). It reviews at G1 blockout, not only at the end.
- **Notes format:** observation (what I see, with an image), effect (why the owner will dislike it, citing a rule or example), suggestion (optional). No vague praise, no scores.
- **The coordinator owns the decision**, as the director does, but must say why a note was declined.
- **Receiving owner feedback.** The owner's anger ("did you even try?") carries specific information. Extract the concrete properties (bulky, cyan collar, blank shield), record them verbatim, and act. Do not argue or over-apologise. Show the corrected side-by-side.

## Failure checklist

- [ ] The reviewer was the builder.
- [ ] Review happened only after the full build.
- [ ] Notes were vague ("could be better").
- [ ] Owner feedback was summarised and its specifics were lost.

## Sources

- [secondary] Atlassian, "Braintrusts build a candid think-tank culture", https://www.atlassian.com/blog/productivity/braintrusts-build-a-candid-think-tank-culture-at-work. Read via a search summary.
- [secondary] SuperSummary and Shortform summaries of *Creativity, Inc.* Read via search summaries. The book was not read.

## Evidence limits

All Braintrust details are second-hand. Applying a human peer-review culture to AI helpers is an analogy.

## Next exercise

Run a G1 Braintrust review on the next blockout and count notes that would have predicted owner objections.
