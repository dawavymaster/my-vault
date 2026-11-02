---
title: "Strict typing and contracts in Luau"
tags: [research, claude-campaign, track-f, engineering, luau, types]
date: 2026-10-25
---
# Strict typing and contracts in Luau

Related: [Track F index](INDEX.md) · [Module architecture and state ownership](39%20Module%20architecture%20and%20state%20ownership.md) · [Luau code review checklist](38%20Luau%20code%20review%20checklist.md)

## Purpose

To use Luau's type checker so cross-module contracts (cue payloads, remote arguments, skin rule tables) are checked by tooling instead of by memory.

## Mechanism

Luau has three modes, set by a comment at the top of the file ([luau.org/types](https://luau.org/types)):
- `--!nocheck` turns checking off;
- `--!nonstrict` is the default, and infers `any` for unknowns, so mistakes pass silently;
- `--!strict` tracks types across statements and catches mistakes such as adding a string to a number.

Annotations use `:`. The `::` cast is allowed only between related types or through `any`. Tables are typed structurally, by shape. The site also documents unions, generics and refinements (the pages were not read in detail).

The value at scale: a typed `export type CuePayload = {...}` in a shared module lets every consumer be checked when the shape changes.

## Application to SMASH

- **Where to start:** new shared contracts (cue payloads such as SJ.* and GJ.* cues, Skin327's LANTERN rule table, remote argument tables). Define an exported type in the shared module and annotate producers and consumers.
- **Remote boundary:** types do not validate runtime input from clients. Still check types and ranges at runtime on the server (`typeof`, bounds).
- **Incremental adoption:** turn on `--!strict` file by file in new versioned modules. Do not mass-convert old ones (scope control).
- **Tooling:** the luau-lint skill (selene and stylua) and Studio Script Analysis show type errors. Treat new warnings in touched files as review items.

## Failure checklist

- [ ] A shared payload shape changed and consumers were not checked.
- [ ] `:: any` casts hide real errors.
- [ ] I trusted static types at the client-server boundary.
- [ ] I mass-converted legacy files outside scope.

## Sources

- [official] Luau, "Type checking", https://luau.org/types. Read via a fetched summary (modes, annotations, casts, structural typing).
- [vault] Studio operating contract (typed contracts). Read.

## Evidence limits

The pages on generics, unions and refinements were not read in detail. Script Analysis behaviour in this place was not tested.

## Next exercise

Write an exported type for the Haymaker cue payload and run Script Analysis on the producer and consumer to see whether the checker catches a deliberately misspelled field (in a scratch copy, not the live module).
