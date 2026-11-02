---
title: Blender Manual import scope and limitations
tags: [blender, source-reference, provenance]
---

# Blender Manual import scope and limitations

This is an adapted reference archive of English Blender Manual prose, attributed to the **Blender Documentation Team**. It is not a collection of newly authored research studies and not proof that its instructions were tested. Every imported page is labeled **imported-unreviewed**.

The source is the official Blender Manual repository at commit `e5c0c74ac812dbc0b3975a00b461c0ef6d953d74`, a **main-development snapshot**, not a promise of compatibility with the installed Blender release. Each page links to its pinned RST source and separately to the current rendered manual, which may have changed. Read the relevant current project instructions before using any page for implementation.

## License and modifications

The manual's [copyright declaration](Manual/copyright.md) licenses its ordinary content under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) or later, except where stated otherwise. It explicitly excludes logos, trademarks, icons, source code, and Python scripts. The original license text is retained in [LICENSE.txt](LICENSE.txt). This Markdown format adaptation is likewise made available under CC BY-SA 4.0, attributed to the Blender Documentation Team with conversion by Codex for SmashBrain; no endorsement is implied.

No images, logos, icon graphics, script files, or Python modules were imported. Figure placeholders and video references link upstream and have not been visually reviewed as part of this import. Code directives, parsed literals, indented literal examples, doctests, and executable-shaped inline examples are omitted conservatively and replaced by pinned-source notices. Some non-code examples inside those structures are therefore omitted too. API/property identifiers, file names, UI labels, scalar values, and prose descriptions remain as names rather than executable examples. Non-rendered editorial comments are also omitted with recorded notices, avoiding embedded code or source-only directives leaking into prose.

## Conversion behavior

- Source-shaped pages retain their headings, prose, definition relationships, warnings, tips, glossary entries, index terms, and navigation.
- RST document and reference roles become encoded local Markdown links where resolvable. Exact source labels and glossary terms use Obsidian block identifiers; these anchors are Obsidian-specific and are not portable to every Markdown renderer. Unresolved or ambiguous references point to pinned source context and are reported, not guessed.
- Includes are **linked, not expanded**. The linked source page retains its prose once; start/end boundary options remain visible. This avoids silently duplicating whole source sections and makes inclusion limitations explicit.
- List tables become labeled rows and columns, retaining header-row options. Layout is less compact than Sphinx and requires comparison for complex pages. The three simple grid tables become Markdown tables; expression-like conversion cells are omitted with source links. Unusual inline markup may remain visibly source-like.
- Containers and conditional directives retain visible notices and their content; Sphinx conditions are not evaluated. Unsupported directives/options/substitutions remain visible or point to their source, rather than being silently treated as implemented features.
- Mathematical notation is retained, but no expression or source code is executed. Every source nonblank line receives a conversion/omission classification; this is a coverage check, not proof of perfect semantic conversion.

## How to use this archive

Use the subject routes to find a manual topic, then read the authored SMASH technique study that applies it. Verify the actual Blender version, rig contract, export behavior, and current project instructions before implementation. Blender deforming bones or Grease Pencil capabilities do not create R6 joints or authorize mesh VFX. Preserve current non-mesh VFX precedence, owner crouch/kick standards, Loco190, Theme089/Inked Steel, and G-only opponent control denial.

The import adds no live-game changes, installations, scene edits, or native tests. Counts of imported pages and imported words are separate from authored research and visual-reference review. See [manifest](Records/manifest.json), [per-file records](Records/files.json), [validation](Records/validation.json), and [representative comparisons](Records/representative-review.json).

[Subject routes and index](INDEX.md) · [Every source page](ALL%20PAGES.md) · [Official manual](https://docs.blender.org/manual/en/dev/)
