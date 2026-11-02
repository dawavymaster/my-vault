---
title: 'MDN — RTCIceCandidatePairStats: state property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55a15696b7c5955263e6f5b5eb55991ab2cf0efed04f4180d1cfc5c4ef7adec5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — RTCIceCandidatePairStats: state property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_candidate-pair.state`

## Reference text

The **`state`** property of the [RTCIceCandidatePairStats](Web-API-RTCIceCandidatePairStats--1f81a873fe.md) dictionary indicates the state of the [checklist](#ice_check_lists) of which the candidate pair is a member.

## Value

A string whose value is one of the following:

- `failed`
  - : A check for this pair has been performed but failed.
    A failure can occur either because no response was received or because the response indicated that an unrecoverable error occurred.
- `frozen`
  - : No check has been performed yet for this candidate pair, and performing the check is blocked until another check is successful.
    Once that check has succeeded, this pair will unfreeze and move into the `waiting` state.
- `in-progress`
  - : A check has been initiated for this pair, but the check's transaction is still in progress.
- `succeeded`
  - : A check for this pair has been completed successfully.
- `waiting`
  - : This pair has not yet been checked, but the check can be performed as soon as this pair is the highest priority pair remaining in the `waiting` state.

## Description

### ICE check lists

During ICE negotiation, the ICE layer builds up a _checklist_, which is a list of potential pairings of ICE candidates.
Each pair has a state, represented by a string literal.

[Source image: A diagram showing how ICE candidate pairs change state as the checklist is analyzed](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/state/ice-check-list-states.svg)

When a candidate pair is added to the checklist, it begins in the `frozen` state.
As soon as there are no checks ongoing that block the pair from being analyzed, it is unfrozen and moves into the `waiting` state.
This may happen immediately upon being added to the checklist.

Each time a candidate pair is checked, the next-highest priority candidate pair remaining on the checklist moves from the `waiting` state to the `in-progress` state, and its check begins.
If the check fails for any reason, the pair moves into its final state, `failed`.
If the check succeeds, the pair ends up in the `succeeded` state.
The ICE checklist state for any given pair of ICE candidates can be found in the corresponding `state` property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/state)
