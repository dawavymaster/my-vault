---
title: SocialService:PromptFeedbackSubmissionAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:PromptFeedbackSubmissionAsync
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: ce131e38dcb6999038ec4d9b8cd40bc267215907b4b205b49d547eefaac46045
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:PromptFeedbackSubmissionAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:PromptFeedbackSubmissionAsync(options: Dictionary?) -> ()
```

Prompts the player to submit feedback or a player support ticket about the
current experience.

Displays a dialog to the player, allowing them to provide feedback about
their experience or submit a player support ticket.

- The submitted feedback becomes available to developers in the Creator
  Dashboard under the **Audience** > **Feedback** section.
- The submitted player support requests become available to developers in
  the Creator Dashboard under the **Audience** > **Player Support**
  section. The Player Support flow is currently in **alpha** and is only
  available to select experiences.

This method yields until the player either submits feedback, dismisses the
dialog, or a timeout is reached. As an asynchronous operation, it should
be called using `task.spawn()` or within a coroutine.

#### Feedback Types

The `FeedbackType` key in the options dictionary determines which flow is
displayed:

- `FeedbackType.Feedback` (default) — Displays a general feedback
  prompt where the player can rate and comment on the experience.
- `FeedbackType.PlayerSupport` — (**Alpha; select experiences only**)
  Displays a player support flow where the player can submit a categorized
  support ticket directly to the experience developer. This enables
  in-experience customer support without requiring players to leave the
  game.

#### Feedback Flow

When `FeedbackType` is `FeedbackType.Feedback` (or omitted), the
player is shown a general feedback prompt where they can rate and
optionally comment on the experience. Submitted feedback appears in the
Creator Dashboard under **Audience** > **Feedback**. Players can submit
feedback once per day per experience.

#### Player Support Flow (Alpha)

When `FeedbackType` is set to `FeedbackType.PlayerSupport`, the
player is guided through a support ticket submission flow. This flow is
currently in **alpha** and is only available to select experiences. The
prompt presents a form where the player selects a category, writes a
description of their issue, and chooses whether to share their user ID
with the developer. The available categories are:

<table>
<thead>
  <tr>
    <th>Category</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Bug Report</td>
    <td>The player is reporting a bug or technical issue.</td>
  </tr>
  <tr>
    <td>Data Restore Request</td>
    <td>The player is requesting that lost or corrupted data be restored.</td>
  </tr>
  <tr>
    <td>Purchasing Issue</td>
    <td>The player has an issue with an in-experience purchase.</td>
  </tr>
  <tr>
    <td>Other</td>
    <td>A general issue that does not fit the other categories.</td>
  </tr>
</tbody>
</table>

The player also chooses whether to share their [Player.UserId](../Player/UserId%20-%20property.md) with
the developer as part of the ticket.

#### Eligibility

Before showing the prompt, this method performs an eligibility check. The
eligibility rules differ depending on the feedback type.

A player is ineligible for the **Feedback** flow if:

- The player is the experience owner (developers cannot submit feedback
  for their own experiences).
- The player has been rate limited (submitted too many reviews recently).
- The player does not meet age requirements.

A player is ineligible for the **Player Support** flow if:

- The player does not meet age requirements.
- The player already has 5 in-progress tickets.
- The player is banned from the experience.

If the player is ineligible, the prompt displays a message indicating that
feedback or support is unavailable and the method returns without error.

#### Notes

- This service does not work during playtesting in Roblox Studio. To test
  the feedback prompt, you must publish the experience and play it in the
  Roblox application.
- The method will time out and resume if the player does not interact with
  the prompt within a reasonable period.
- If the submission fails due to a text filter violation or network error,
  the player is notified within the dialog.

### Parameters

**options** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional `Dictionary` configuring the prompt. Supported keys: -
`FeedbackType` (`FeedbackType`). Selects which feedback flow to
display. Defaults to `FeedbackType.Feedback`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "PromptFeedbackSubmissionAsync",
  "PromptFeedbackSubmissionAsync-PlayerSupport"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#PromptFeedbackSubmissionAsync) · [Exact member record](../../../Records/Members/f558852c55abf5831dfc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
