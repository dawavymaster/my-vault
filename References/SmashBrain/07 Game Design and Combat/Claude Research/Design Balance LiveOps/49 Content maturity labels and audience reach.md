---
title: "Content maturity labels and audience reach"
tags: [research, roblox, policy, age, compliance]
date: 2026-10-25
status: research-complete-implementation-false
---
# Content maturity labels and audience reach

**Purpose.** Understand how SMASH's violence, blood, packs and social features map to Roblox's maturity labels and account tiers, because the label decides which players can find the game at all.

## Mechanism
**Content maturity** (Maturity & Compliance questionnaire, answered for the most extreme content):
- Labels: **Minimal**, **Mild**, **Moderate**, **Restricted** (18+ verified), plus **Content May Vary** (16+ age-checked) for games that answer only the first question.
- Violence: *mild* = implied or unrealistic (bodies vanish at zero health); *moderate* = non-graphic realistic violence or injuries; *restricted* = graphic (dismemberment and the like). Frequency: occasional or repeated (any repeated part counts).
- Blood: unrealistic (odd colour/shape) vs realistic; heavy realistic blood is 18+.
- Other descriptors include fear, crude humour, unplayable gambling depictions, strong language, romance, alcohol, social hangout, free-form drawing, sensitive issues, **paid random items** (must say whether the game respects `ArePaidRandomItemsRestricted`) and **paid item trading**.
- No questionnaire = playability restricted for everyone. Inaccurate answers risk moderation; update answers whenever an update changes them. Uploaded assets can still be moderated for realistic violence or blood regardless of the label.

**Account tiers** (Kids and Select page):
- **Roblox Kids** (5-8): Minimal or Mild games only.
- **Roblox Select** (9-15): Minimal, Mild, Moderate.
- **Roblox** (16+ age-checked): all except Restricted.
- To reach under-16 audiences the creator needs an age-checked, verified account with 2-step verification, the full questionnaire, and either a refundable publishing fee or a 2+ month Plus/Premium subscription, then the game must pass an evaluation: 250 unique plays from "highly engaged" age-checked 16+ players within 60 days plus a safety review (an optional 50,000 Robux refundable expedited review exists).

## Application to Smash Universe
SMASH is repeated, stylised superhero violence on blocky avatars with no gore: likely **Mild** violence, repeated. Points to check:
- Any realistic blood in cutscenes or skins (for example, a Dexter Morgan kit, Carnage, Chainsaw Man) could push the label to Moderate or higher. Keep blood stylised and infrequent, or absent.
- Real-world weapons and characters (John Wick, Punisher) are fine if violence stays unrealistic.
- **Paid random items**: answer "yes" if packs are bought with Robux-purchasable Credits, and implement the policy check ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)).
- If SMASH wants the 9-15 audience (a big part of Roblox), it needs Mild/Moderate content, the evaluation and the creator verification steps.

## Failure checklist
- [ ] Questionnaire not updated after adding a gory skin or cutscene.
- [ ] Paid random items answered "no" while packs use purchasable Credits.
- [ ] Realistic blood VFX added for "impact".
- [ ] Creator verification and 2FA missing, blocking under-16 reach.
- [ ] Assuming a label protects an asset from moderation.

## Sources
- Roblox, Content maturity and compliance: https://create.roblox.com/docs/production/promotion/content-maturity. Read in full.
- Roblox, Roblox Kids and Select: https://create.roblox.com/docs/production/publishing/kids-and-select. Read in full.
- Local: [Heroes and ultimates](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
SMASH's current label and questionnaire answers were not viewed. Which heroes show blood was not checked.

## Next exercise
With the owner, open Creator Hub > Publish settings > Content rating, screenshot the current answers, and compare against this note.

Related: [Track L index](INDEX.md) · [51 Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) · [50 IP risk](50%20IP%20and%20real-person%20likeness%20risk%20in%20a%20crossover%20roster.md) · [67 Discord](67%20Discord%20community%20management%20for%20a%20Roblox%20game.md)
