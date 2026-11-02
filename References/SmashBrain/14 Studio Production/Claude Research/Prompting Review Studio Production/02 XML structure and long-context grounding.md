---
title: "XML structure and long-context grounding"
tags: [research, claude-campaign, track-f, prompting, anthropic, xml]
date: 2026-10-25
---
# XML structure and long-context grounding

Related: [Track F index](INDEX.md) · [Clear direct prompts](01%20Clear%20direct%20prompts%20and%20motivation.md) · [Hallucination control and evidence states](05%20Hallucination%20control%20and%20evidence%20states.md) · [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md)

## Purpose

To structure prompts that mix rules, references, owner quotes and inputs so Claude does not confuse one with another, and to ground long-document work in quoted evidence.

## Mechanism

- **XML tags separate kinds of content.** Wrap instructions, context, examples and inputs in their own consistent, descriptive tags (`<instructions>`, `<context>`, `<owner_words>`, `<references>`). Nest them when there is a hierarchy, for example `<documents><document index="1"><source>…</source><document_content>…</document_content></document></documents>`.
- **Long material goes first.** For inputs of about 20k tokens or more, put the documents near the top and the question at the end. Anthropic reports quality gains of up to about 30% on complex multi-document inputs from query-last ordering.
- **Quote first, then act.** Ask Claude to extract the relevant quotes into `<quotes>` tags, then work only from them. Irrelevant text is set aside and every claim can be traced back.

## Application to SMASH

- Owner preferences are about 45 KB and grow daily. When briefing a helper, do not paste the whole file. Extract the dated lines that apply into `<owner_rules>`, each with its date, so "newer overrides older" stays visible.
- For a reference study, wrap the beat sheet in `<beat_sheet>` and the owner's words in `<owner_words>`, and ask for a mapping between them ([Reference study protocol](31%20Reference%20study%20protocol.md)).
- For a long timeline or transcript search, ask for quoted lines with line numbers first, then the conclusion. This stops a summary from inventing what the owner said.

## Failure checklist

- [ ] Owner quotes and my own paraphrase sit in the same paragraph with nothing to tell them apart.
- [ ] I pasted a whole long note when five lines were relevant.
- [ ] The question sits above 20 pages of material.
- [ ] A conclusion about a document cites no quote.

## Sources

- [official] Prompting best practices, "Structure prompts with XML tags" and "Long context prompting", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read in full, including the multi-document and quote-extraction examples.
- [official] Reduce hallucinations, "Use direct quotes for factual grounding", https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations. Read in full.

## Evidence limits

The 30% figure is Anthropic's, measured on their own tests rather than on game-dev tasks. The tag names here are conventions. Claude has no special built-in tags.

## Next exercise

Build an `<owner_rules>` extract for skins (all dated hair, body and skin lines) and attach it to the next skin brief. Check whether the helper cites the lines correctly in its report.
