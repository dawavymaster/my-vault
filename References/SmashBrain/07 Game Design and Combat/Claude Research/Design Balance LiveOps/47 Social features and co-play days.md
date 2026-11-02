---
title: "Social features and co-play days"
tags: [research, roblox, social, growth, referral]
date: 2026-10-25
status: research-complete-implementation-false
---
# Social features and co-play days

**Purpose.** Use Roblox's invite, referral and party tools so SMASH players bring friends and come back together, which Roblox rewards in recommendations and which keeps a fighter alive.

## Mechanism
- **Design for Roblox**: many users treat Roblox as a place to hang out with friends; social games retain better; single-player games struggle. Don't let monetisation block friends playing together (for example, overpriced private servers).
- **Discovery**: *intentional co-play days per user* (returning with friends via joins, invites or private servers) is an important RFY signal.
- **Invite prompts**: `SocialService:CanSendGameInviteAsync` then `PromptGameInvite`, optionally with `ExperienceInviteOptions` (custom prompt text, a specific friend, a custom notification string from Creator Hub that must include {experienceName}, and up to 200 characters of launch data). The invitee's server reads `Player:GetJoinData().LaunchData` (it may take a few seconds to arrive) and can, for example, teleport them next to the inviter.
- **Friend referral system**: `GetJoinData().ReferredByPlayerId` identifies who referred a joining player, for every invite type. Creator Hub "Referral Rewards" banners advertise rewards at the top of the invite modal (one published banner at a time). Abuse guards: one-time rewards per invitee stored in a data store, cooldowns, monitoring. Any game live for a day and in good standing can use it; links never expire.
- **Matchmaking**: a friends signal in server scoring keeps friends together ([24](24%20Matchmaking%20signals%20and%20server%20scoring.md)).

## Application to Smash Universe
- **Invite button** in the lobby and on the results screen ("Bring a friend into the next round"). Launch data = inviter UserId so the friend spawns in the same server and, if possible, the same queue.
- **Referral rewards**: a cosmetic or Credits for both sides on the invitee's first completed round (not on join), once per invitee, capped per inviter (for example 5). Never Robux, never random pack items for referrals, and never anything that encourages alts ([45](45%20Creator%20Rewards%20and%20what%20actually%20earns.md)).
- **Party play**: when 2v2 releases, a "queue with friend" path is the natural co-play feature. Until then, FFA "friends don't target each other" is a bad idea (alliances break FFA); keep friends as rivals in FFA and partners in 2v2.
- **Private servers** for friend groups ([55](55%20Private%20servers%20priced%20for%20friends.md)).

## Failure checklist
- [ ] Referral reward granted on join (farmable with alts).
- [ ] Inviter and invitee land in different servers.
- [ ] Referral banner promises a reward the code doesn't grant.
- [ ] Invite prompt shown repeatedly mid-fight.
- [ ] Launch data trusted without validation.

## Sources
- Roblox, Design for Roblox (social interaction): https://create.roblox.com/docs/production/game-design/design-for-roblox. Read in full.
- Roblox, Discovery (intentional co-play days): https://create.roblox.com/docs/discovery. Read in full.
- Roblox, Player invite prompts: https://create.roblox.com/docs/production/promotion/invite-prompts. Read in full.
- Roblox, Friend referral system: https://create.roblox.com/docs/production/promotion/referral-system. Read in full.
- Local: [Party skill gaps and shared fun](../../Development%20Studies/Game%20design/Party%20skill%20gaps%20and%20shared%20fun.md), [Define what social presence is allowed to change](../../Studio%20Mastery/Player%20Experience%20and%20Production/24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md).

## Evidence limits
Whether SMASH already has an invite button was not checked. Reward sizes are proposals.

## Next exercise
Spec the referral flow end to end: banner text, reward, data store key, cap, the exact moment of grant, and a two-account test plan.

Related: [Track L index](INDEX.md) · [36 Recommendations](36%20How%20Roblox%20recommendations%20rank%20a%20game.md) · [48 Notifications](48%20Experience%20notifications%20and%20update%20announcements.md) · [55 Private servers](55%20Private%20servers%20priced%20for%20friends.md)
