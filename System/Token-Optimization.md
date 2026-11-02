---
title: Token Optimization
tags:
  - system
  - agent
  - efficiency
type: system
status: active
---

# Token Optimization

## TL;DR
- Do vault work with the fewest tokens without losing correctness (correctness always wins).
- Tool selection, search patterns, read sizing, edit and output economy, anti-patterns.

Tactics for doing vault work with the **fewest tokens, without losing correctness**.
- These tactics serve [[Agent-Core-Directives]] and never override it ([[Agent-Core-Directives#1. Priority Order]]).
- They put the loading decisions in [[Context-Management-Rules]] into practice.

---

## 1. Core Principles
1. **Correctness first.** A cheap wrong answer costs more than an expensive right one.
2. **Search beats reading.** Narrow the target before opening files ([[Context-Management-Rules#2. Discovery Before Reading]]).
3. **Read once.** Don't re-read unchanged files or files you just wrote ([[Context-Management-Rules#4. What to Keep in Context]]).
4. **Change only what changes.** Make small edits rather than rewriting whole files ([[#5. Edit Economy]]).
5. **Batch independent work.** Send independent searches and reads together in a single step.

## 2. Tool Selection
| Need | Use | Avoid |
|---|---|---|
| Find files by name | Glob | Recursive `ls`, `find` over the whole vault |
| Find text, links, tags | Grep (`files_with_matches` first, then `content`) | Reading files to look for text |
| Read part of a note | Read with start line and length | Reading the full file |
| Change part of a note | Edit (unique snippet) | Write (full overwrite) |
| Create a note | Write | — |
| Simple text changes across many files | One scripted shell command | Many separate edits |
| Calculate numbers/formulas | One shell computation | Mental arithmetic ([[Agent-Core-Directives#7. Verification]]) |

## 3. Search Patterns
Ready-to-use Grep patterns for this vault (`glob: "**/*.md"`):

| Goal | Pattern |
|---|---|
| All links to a note | `\[\[(.*/)?Note-Name(#\|\\\|\|\]\])` |
| Links to a specific heading | `\[\[Note-Name#Heading` |
| Heading outline of a file | `^#{1,3} ` (in that one file) |
| Notes with a tag | `^\s*- tagname$` or `#tagname` |
| Notes by status | `^status: draft` |
| Notes by type | `^type: (design\|system\|state\|reference\|template\|config)` ([[Workflow-Rules#8. Frontmatter & Tag-First Discovery]]) |
| Unresolved template placeholders | `\{\{(title\|date)\}\}` (expected only in `/Templates`) |
| Luau files missing strict mode | Files under `src/` whose first line isn't `--!strict` ([[CLAUDE]]) |

- Use `files_with_matches` to see **which notes** match, then `content` with a few lines of context to see **where**.
- Always exclude hidden tool folders ([[Context-Management-Rules#3. Traversal Strategy]]).

## 4. Read Sizing
| Situation | Read |
|---|---|
| Need one fact | Grep with context only; no Read at all |
| Need one section | Get the heading line numbers first, then Read from that heading to the next |
| Will edit a few spots | The relevant sections only ([[Context-Management-Rules#5. Large Notes]]) |
| Will restructure or rename headings | The whole note ([[Agent-Core-Directives#5. Link Integrity]]) |
| Unknown note, need its gist | Frontmatter + headings (first ~20 lines + heading Grep) |

## 5. Edit Economy
- Choose the **smallest unique** snippet that anchors the edit, usually a heading plus one line.
- Group several changes to the same file into separate small edits; don't rewrite the file.
- Never Read a file again after an Edit just to check it; a failed edit reports an error ([[#7. Anti-Patterns]]).
- For identical replacements across many notes (for example, updating links after a rename), use `replace_all` or one script, then check with a single Grep.
- Use full rewrites only for new notes or when the user asks for one ([[Agent-Core-Directives#4. Writing Rules]]).

## 6. Output Economy
- Final replies say **what changed, where, and any assumptions or open questions**. Don't paste note contents back into the reply.
- Refer to notes by path or wikilink instead of quoting them.
- Skip narrating options you won't pursue; give a recommendation.
- Mention follow-up offers in a single line.

## 7. Anti-Patterns
| Anti-pattern | Why it wastes tokens | Do instead |
|---|---|---|
| Reading every note "for context" | Fills context with irrelevant text ([[Context-Management-Rules#1. Context Budget]]) | Vault map + search |
| Re-reading a note after writing it | Already known | Trust the tool result |
| Overwriting a whole note for a one-line change | Sends the whole file again | Edit |
| Searching one term at a time across several turns | Extra round trips | Batch searches in one step |
| Crawling hidden config folders | Large, irrelevant JSON | Skip ([[Agent-Core-Directives#8. Prohibited Actions]]) |
| Long summaries that repeat the note | Duplicates content the user already has | Short change summary ([[#6. Output Economy]]) |
| Skipping link checks to save tokens | Breaks the vault and costs more to fix later | Always check links ([[Agent-Core-Directives#5. Link Integrity]]) |

---

## Related
- Bridges: [[Game-Overview]] · [[GDD/Core-Loop]]
- [[Agent-Core-Directives]]: [[Agent-Core-Directives#2. Vault Map|vault map]], [[Agent-Core-Directives#7. Verification|verification]]
- [[Context-Management-Rules]]: [[Context-Management-Rules#3. Traversal Strategy|traversal]], [[Context-Management-Rules#6. Session Continuity|session continuity]]
- [[CLAUDE]]
