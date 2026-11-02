---
title: Roster opportunity and identity contracts
date: 2026-10-24
tags: [studio-practice, character-design, movesets, production]
status: researched-proposed-method
implementation: false
---

# Roster opportunity and identity contracts

Related: [Study index](INDEX.md) · [Counterplay](02%20Counterplay%20as%20a%20defender%20contract.md) · [Reference reviews](11%20Reference%20fidelity%20and%20production%20reviews.md)

## Primary evidence and its limits

Riot describes Naafiri beginning with a roster analysis by role, class and difficulty. A beginner-accessible assassin was an identified opportunity; delivering approachable control still required substantial pack-behavior engineering within minimum-spec constraints. This is a documented example of selecting a player need before committing production, not proof that every roster needs Riot's categories. [Karnifexlol, Champion Insights: Naafiri, 2023-06-22](https://www.leagueoflegends.com/en-us/news/dev/champion-insights-naafiri/). Article text was read; embedded audio and animation were not reviewed.

## Original SMASH application

For a sixty-character release, the useful question is not how many different colored attacks exist. It is which different decisions become available when a player changes character. Create an opportunity matrix with rows for verified release characters and columns for entry method, preferred distance, commitment, defensive limitation, execution demand and recognizable fantasy. Separate researched candidates from the live release list. Unknown cells remain unknown until current moves and behavior are inspected; historical hero descriptions are not runtime evidence.

Use short behavioral descriptions rather than labels such as bruiser. “Approaches after making the opponent turn; commits at close distance; has limited long-range pressure” provides more design information. Attach the exact move that establishes each claim. A hero may have several strengths, but the matrix should reveal the choice the player repeatedly makes. If five heroes have the same entry, pressure and escape decisions, a new cosmetic identity does not resolve the overlap.

Each candidate gets an identity contract: one experience promise, two observable signature behaviors, one meaningful limitation, one mistaken interpretation to prevent, and one dependency that can make the concept expensive. The limitation belongs to the kit's approved mechanics; it is not permission to remove established locomotion or invent new control denial. Read the current owner preferences before balancing any interaction.

## Worked design example

Suppose an approved Wolverine rework brief asks for relentless close-range pursuit. Treat this as a proposed design interpretation, not a claim about every comic version. A useful signature could be a low, forward commitment followed by a distinct claw-contact silhouette. A second could be fast visual readiness after a miss while the existing mechanical recovery remains honest. The limitation might be having to earn proximity. A poor interpretation would give him a generic distant explosion simply because it looks powerful.

Now compare an approved Hulk brief: deliberate mass, large planted support changes and emphatic contact. Both may fight close, but their animation punctuation and decision demands need not be identical. Ask whether Wolverine's apparent quickness comes from a shorter visual accent or an actual mechanics change. Ask whether Hulk's apparent weight comes from body compression and recovery, or from secretly increasing stun. These distinctions let animation improve without unauthorized balance changes.

For each brief, provide the modeler and animator with a version-specific reference packet. A profile image identifies shape; a moving reference supports timing; neither alone proves the other. Record distinctive proportions, silhouette landmarks and prohibited substitutions. For R6, preserve rigid limbs and translate expressive intent into torso, hip, shoulder and whole-limb decisions instead of pretending the rig has elbows or knees.

## Review procedure

Run three reviews separately. First, read the matrix without names: can the gameplay differences be explained? Second, review approved neutral views and silhouette captures without effects: does the intended identity survive? Third, compare an ordinary miss and recovery with a hero-specific successful action. A character must remain identifiable outside its spectacular ultimate.

Use pairwise comparison against the nearest existing hero, not only against an unrelated hero. Record the shared decisions and the genuinely different decisions. This gives a proposed rework a reason to exist while limiting needless systems. A new subsystem is justified only when a simpler approved mechanism cannot deliver the tested player promise.

## Failure signatures and acceptance

Failure signatures include a sheet filled with adjectives but no observable behaviors; every kit solving every range; a recognizability test dependent on the nameplate; and art direction that changes after detailed modeling has begun. Another failure is judging the hero only through a cinematic camera that the player never sees.

Pass the design gate only when a reviewer can identify the intended decision, a defender can name a limitation, and the production packet states which parts are observed, proposed and unverified. Fail when a claimed distinction reduces to recoloring the same move. Mark uncertain when source-version identity is disputed rather than inventing consensus. No playable outcome is established by this note.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Existing character tradeoff guide](../../../07%20Game%20Design%20and%20Combat/Studio%20Playbook/Player%20Experience/02%20Preserve%20character%20identity%20with%20explicit%20ability%20tradeoffs.md)
- [Public release snapshot](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)
- [Compact Claude review packets](12%20Claude%20packets%20that%20preserve%20quality.md)
