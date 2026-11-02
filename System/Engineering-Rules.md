---
title: Engineering Rules
created: 2026-11-02
type: system
status: active
tags:
  - system
  - rules
  - engineering
---

# Engineering Rules

## TL;DR
- Full text of CLAUDE.md §17–25: ADRs before major shifts, external integrations, testing, error handling.
- Also performance budgets, security sanity-check, network security, milestone retro, deployment.

Detailed rules moved out of [[CLAUDE]] to shrink per-turn context. Section numbers match the one-line pointers in CLAUDE.md. Load only the section a task needs.

## 17. Architecture Decision Records
- **Log every major architectural shift** in `/Decisions` as an ADR, copied from [[Decisions/ADR-Template]] to `Decisions/ADR-NNN-Short-Title.md` (next free number).
- Major = a new or removed framework, library or integration; a change to the Service/Controller structure, networking or remote model; a DataStore/MemoryStore schema change; a new target platform; or replacing an approved standard.
- Write the ADR (`adr_status: proposed`) **before** the change and get the user's approval; set `accepted` once agreed. Never edit an accepted ADR's decision; write a new one that `supersedes` it.
- Update [[System/Tech-Stack]] and [[System/Master-Index]] in the same task.

## 18. External Integrations
- Any code calling an external API (`HttpService`, REST, GraphQL) follows [[Integrations/API-Standards]]: server only, validated payloads, credentials only via the Secrets Store.

## 19. Testing Requirement
- **Every new feature must include corresponding test files.** Each new or changed module in `src/` gets a `tests/<same path>/<Module>.spec.luau`, following [[Testing/TDD-Standards]] (framework, coverage minimums, mocking).
- A feature is not done, and is not committed, until its tests exist and pass in [[Workflows/Validation-Loop]].
- Every critical bug fix ([[Workflow-Rules#12. QA Logging]]) adds a regression test.

## 20. Error Handling
- All Luau follows [[System/Error-Handling-Protocols]]: `pcall`/`xpcall` around yielding and external calls, `Result` returns with codes from `ErrorCodes.luau`, and JSON logs through the shared `Logger`. No swallowed errors and no bare `print`/`warn`.

## 21. Performance Budgets
- **When writing or refactoring code**, check the relevant section of [[System/Performance-Budgets]] (frame time, network, memory, content size, DataStore). Code must stay within budget.
- Exceeding a budget needs the user's approval and an ADR (§17).

## 22. Security Sanity-Check
- **Before finalizing any feature code**, run the checklist in [[System/Security-Policy#6. Security Sanity-Check (before finalizing feature code)]]: input validation, server authority, rate limits, no hardcoded secrets, filtered text, safe failures.
- A failed item blocks the commit; report it in one line.

## 23. Network Security Cross-Reference
- **When designing network endpoints, database calls, or client-server communication**, cross-reference [[System/Firewall-Security]] (rate limiting, CORS, IP allow/blocklists, ingress/egress filtering), [[System/Security-Policy]] and [[System/Security-Standards]].

## 24. Milestone Retro
- When a major feature set is completed, follow [[Workflows/Milestone-Retro]]: summarize lessons, archive Done backlog items into `/Archive`, reset the working state. Ask the user before starting; this is the only workflow that writes to `/Archive` without a separate request.

## 25. Deployment
- Build, test and release follow [[Deployment/CI-CD-Pipelines]]; new pipeline configs start from `Deployment/Pipeline-Template.yml`.

## LihFolk References
- [[Code Review for Luau Teams]]
- [[Release Process and Rollbacks]]
