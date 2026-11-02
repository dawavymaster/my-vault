> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Policies, Safety and Age Ratings

What Roblox rules a game must follow in 2026 (ratings, age checks, odds, chat, links, ads, IP) and what gets games pulled. Checked 2026-10-02.

Plain rule: if a kid could be tricked, overcharged, contacted by a stranger or shown something off-platform, Roblox has a rule about it. Money side: [[Monetization Systems]]. Launch steps: [[Publishing and Live Ops]].

## Big picture (2026)
- **Every user must age-check to chat** (facial age estimation or ID), global since 2026-01-07. Chat only works between similar age groups, unless they are Trusted Connections.
- **Age-based accounts**: Roblox Kids (5-8), Roblox Select (9-15), Roblox (16+). Not age-checked users only get Minimal/Mild games and no chat.
- **New games start at 16+ only.** To reach under-16 players the game must pass the Kids & Select evaluation.
- **Paid random items** rules were tightened 2026-05-26: odds in % before purchase, PolicyService gating, more banned regions.

## Maturity labels and the questionnaire
Labels (Creator Hub > experience > Audience > Maturity & Compliance):
| Label | Can contain (short) | Who can play |
|---|---|---|
| Minimal | Occasional mild violence, light unrealistic blood, mild fear | Kids, Select, 16+ |
| Mild | Repeated mild violence, heavy unrealistic blood, mild crude humor | Kids, Select, 16+ |
| Moderate | Moderate violence, light realistic blood, unplayable gambling images | Select, 16+ |
| Restricted | Strong violence, realistic blood, romance, alcohol, strong language | Age-verified 18+ only |
- Answer for the **most extreme** thing a player can see.
- The questionnaire also asks about features: social hangouts, free-form building, **paid random items**, **paid item trading**, media sharing/feeds, AI chat, sensitive topics.
- Wrong or missing answers = Roblox limits who can play the game, and can moderate the account.
- Re-take it after any feature change (new egg type, trading, a feed, AI NPCs).
- "Not Compliant" in a region = the game can't be played there until you use PolicyService to hide the feature.

## Kids & Select audience reach
To reach under-16 players (create.roblox.com docs, updated 2026-10-01):
- Creator: age-checked, **2-step verification on**, and either a refundable one-time per-game fee **or** a 2+ month old Roblox Plus/Premium subscription.
- Game: Minimal or Mild for Kids; up to Moderate for Select.
- Evaluation: **250 unique plays by highly engaged, age-checked players in 60 days** (was 500; dropped 2026-08-19).
- "Highly engaged" = an account that has made a minimum purchase anywhere on Roblox in the last 60 days and played your game in that window. Bots/alts don't count.
- Maintenance bar after you're in: 25 highly engaged players (announced 2026-07-16). Some sites say "below 100 = under-16s lose access" - unverified against official text.
- Expedited review: 50,000 Robux (docs). Same safety rules.
- **"250 -> 100 in Nov 2026": unverified.** The Fall 2026 roadmap only says "Relaxed Kids & Select Requirements (Late 2026): lower engagement and review requirements, and allow under-18 creators to publish without ID". Re-check the Audience Reach page.
- Track it on Creator Hub > Audience reach.

### Reward-driven media feeds (2026-08-25)
Games are removed from Kids & Select if they have **all three**: a media feed (short videos/images/story posts) + autoplay/loop/infinite scroll + reward for watching. Rewarded video ads don't count. PolicyService flags: `IsEndlessContentLoadAllowed`, `IsEndlessContentAutoplayAllowed`.

## Paid random items (eggs, spins, crates)
**Counts as paid random** if bought with Robux **or** with an in-game currency that can be bought with Robux (directly or indirectly). Bundles that contain a random item count too.
**Free** random rewards (daily free spin, eggs bought only with currency that can never be bought with Robux) don't need odds.

What every paid random item must do:
1. Show **every possible outcome** and its **real % odds before purchase**. Percentages add to 100% (4-decimal rounding OK with a note).
2. Odds on screen, or behind a button with a **word** ("Odds", "Details", "Info"). An "(i)" icon alone is not enough.
3. **Update odds live** when luck potions, VIP luck, pity or "already owned, can't drop again" change them.
4. Nested items (a crate that gives an egg): show the odds of every final outcome.
5. Every outcome must give something. No "you got nothing".
6. Check `ArePaidRandomItemsRestricted`. If true: hide the paid item, or offer a non-random version (pick the exact pet at a fair price, a fixed sequence, or earn-only path).
7. Restricted regions (2026-05-26): **Australia, Belgium, Netherlands, United Kingdom, Brazil** (Brazil: under-18, from 2026-03-17). Let the API decide; don't hard-code countries.
8. Test with Studio's **Player Emulator** set to a restricted region.

```lua
-- Server: cache policy once per player
local PolicyService = game:GetService("PolicyService")
local Players = game:GetService("Players")

local policy: {[Player]: {[string]: any}} = {}

local SAFE_DEFAULT = { -- if the call fails, assume the strictest rules
	ArePaidRandomItemsRestricted = true,
	IsPaidItemTradingAllowed = false,
	AreAdsAllowed = false,
	IsEligibleToPurchaseSubscription = false,
}

Players.PlayerAdded:Connect(function(player)
	local ok, info = pcall(PolicyService.GetPolicyInfoForPlayerAsync, PolicyService, player)
	policy[player] = ok and info or SAFE_DEFAULT
	player:SetAttribute("PaidRandomRestricted", policy[player].ArePaidRandomItemsRestricted)
end)
Players.PlayerRemoving:Connect(function(player) policy[player] = nil end)

-- Call this before every Robux egg / spin pack / crate prompt AND in ProcessReceipt
local function canBuyPaidRandom(player: Player): boolean
	local p = policy[player]
	return p ~= nil and p.ArePaidRandomItemsRestricted == false
end
```
- The client reads the attribute to hide buttons; the server still refuses to prompt.

Concrete example - a game with Robux eggs and a Robux spin wheel:
- Egg stand and egg purchase screen list every pet with % (and Robux egg list too). Luck potion on? The numbers change on screen.
- Spin wheel: show the % for every slice **in a list next to the buy buttons** ("Odds" label), not only drawn on the wheel. Slices drawn as equal size but with unequal odds is misleading - show the real %.
- Spin packs (x1/x5/x15) and Robux eggs hidden for restricted players; they keep the free daily spin and Wins-only eggs **only if** Wins can't be bought with Robux. If Wins **can** be bought with Robux (Wins packs), then Wins eggs are paid random items too and need odds + gating.
- If paid pets can be traded, also gate trading with `IsPaidItemTradingAllowed`.

## Trading
- If players can trade anything that was bought with Robux or a Robux-buyable currency, check `IsPaidItemTradingAllowed`; if false, block trading those items.
- Never let items be traded for Robux off-platform. No "trade for limiteds" outside Roblox systems.
- Robux between players: only the official Transfers API (since 2026-05), sender needs Roblox Plus, under-18s need parent approval.

## Gambling
- No real or simulated gambling: no Robux or valuable items wagered, no casino games (slots, roulette, blackjack, virtual chips).
- Allowed: luck games that aren't casino-style (bingo, arcade), gambling **images** that can't be played (raises the rating to Moderate).
- A spin wheel that gives a guaranteed prize every time is a paid random item, not gambling - keep it that way (no "bet x to win 2x").

## Chat and text filtering
- Use **TextChatService**. Legacy chat is gone.
- **Any text a player writes that another player sees must be filtered**: pet names, signs, plot names, guild names, trade notes, custom titles.
- Filter on the server with `TextService:FilterStringAsync`, then use the right getter.
```lua
local TextService = game:GetService("TextService")

local function filterForAll(text: string, fromUserId: number): string?
	local ok, result = pcall(TextService.FilterStringAsync, TextService, text, fromUserId,
		Enum.TextFilterContext.PublicChat)
	if not ok then return nil end -- on failure show nothing, never raw text
	local ok2, clean = pcall(result.GetNonChatStringForBroadcastAsync, result)
	return ok2 and clean or nil
end
```
- Per-viewer text: `GetNonChatStringForUserAsync(viewerId)`. Re-filter old saved text when shown again.
- Can a player chat? `TextChatService:CanUserChatAsync(userId)`; age groups: `TextChatService:GetChatGroupsAsync()` (Feb 2026) for matchmaking.
- Team Create with others needs an age check (early 2026).

## Links and social links
- **No external links inside the game.** `AllowedExternalLinkReferences` now always returns an empty list (since the age-check change). Point players to the game page / community.
- Social links (Discord, YouTube, X, Guilded, Twitch) go on the **experience page**; Roblox decides who can see them.
- Group join rewards are fine (they stay on Roblox). Don't make them mandatory to progress.
- Since 2026-09-30 YouTube links are removed from game pages - upload videos directly (Thumbnails and Icons).

## Notifications
- Experience notifications reach **opted-in 13+ users only**.
- Ask with `ExperienceNotificationService:PromptOptIn()` - Roblox only shows it to 13+ users who haven't opted in, once per 30 days.
- **1 notification per user per game per day.** Game needs 100+ visits.
- Must be personal to the player's game state ("Your free spin is ready"). No generic ads, false urgency, disguised offers.
- Never gate play on opting in.

## Ads and kids
- Since 2026-05-04: ads for under-13s must be contextual, sold by Roblox or creators, no programmatic networks; **no rewarded ads for under-13**; no food, cosmetics, pharma, finance ads to under-13.
- Brand deals inside games must be registered in Ads Manager and labeled. No third-party ad SDKs.
- Check `AreAdsAllowed` before showing immersive ad units.

## Privacy (COPPA-style)
- Never ask for real name, age, school, address, phone, email, photos or social handles.
- Don't store chat logs or personal data beyond what you need. Save UserId, not usernames, as keys.
- Handle Roblox "Right to Erasure" requests: delete that UserId's data stores when Roblox messages you (Creator Hub inbox).
- No outside analytics/tracking SDKs that collect user data.

## IP and copyright (big risk for anime games)
- Using real character **names, art, logos, music or exact designs** without permission is infringement. Crediting or not charging money doesn't protect you.
- Rights owners file DMCA notices -> Roblox removes the game or asset fast. Repeat strikes = account suspension/termination. Counter-notice possible if you're truly in the right; content restored in ~14 business days unless they sue.
- Real cases: Anime Adventures and Anime Fighting Simulator X were taken down by DMCA after an official anime licensing deal (Crunchyroll/Gamefam); My Hero Academia asset notices followed.
- **Selling** a named character for Robux ("Gear 5 Luffy - 270 Robux") is the highest risk: it monetizes their IP directly.
- How bigger anime sims stay up: **parody names and original designs** ("Rubber Pirate", "Ninja Fox Boy", "Strongest Sorcerer"), no official art, no logos, no anime music, original UI. Close-but-not-copied silhouettes.
- Roadmap (late 2026): Roblox will also act on games that copy **another game's** title or thumbnail.
- Music: use only Roblox's licensed library or audio you own. Uploaded commercial songs get muted/removed and give strikes.

## Asset moderation and bans
- Every uploaded image, audio, mesh is moderated. Rejected assets can strike the account.
- Roadmap (late 2026): pre-publish safety signals and lighter punishments for minor slip-ups.
- Appeals: Roblox Support > appeals page. Be calm, factual, one appeal per issue.
- Account in bad standing blocks DevEx, ads, rewarded video, Kids & Select.

## What gets games taken down
- DMCA (stolen IP, music, models).
- Misleading thumbnails/titles/icons, copying another game's name or thumbnail.
- Wrong maturity questionnaire answers.
- Scams: fake free Robux, fake giveaways, off-platform trading.
- Unfiltered player text shown to others.
- Hidden odds on paid random items, casino gambling.
- Dating/romance, sexual content, extremism, real-world violence, self-harm.
- Sending players off-platform.
- Rewarded-feed / doomscroll loops (Kids & Select).

## Checklist
- [ ] Maturity & Compliance questionnaire answered for the current build (incl. paid random items and trading).
- [ ] Every paid random item: all outcomes + real % before buying, word label, live update with luck.
- [ ] PolicyService fetched per player with a strict fallback; paid random items hidden when restricted.
- [ ] Trading gated with `IsPaidItemTradingAllowed` (if trading exists).
- [ ] All player-made text filtered with TextService before others see it.
- [ ] No external links in game; group reward is optional.
- [ ] Notifications personal, max 1/day, opt-in prompt after a happy moment.
- [ ] Ads gated with `AreAdsAllowed`; no rewarded ads for under-13.
- [ ] No real character names, art, logos or anime music.
- [ ] Thumbnails/icons only show real gameplay.
- [ ] Audience Reach page checked: label, engaged-player count, compliance lines.

## Mistakes we've made / common mistakes
- Showing odds drawn on the wheel only, no % list next to the Robux buttons.
- Forgetting that eggs bought with a Robux-buyable currency are "paid random items".
- Luck potion active but egg odds on screen unchanged.
- Using real anime names (Gojo, Luffy, Naruto) and selling them as passes.
- Assuming "Not Compliant" lines on Audience Reach are a Roblox bug - check the questionnaire and PolicyService use first.
- Hard-coding a country list instead of trusting PolicyService.
- Treating the docs' engaged-player numbers as fixed - they changed 3 times in summer 2026.

## Sources
- [Content maturity and compliance](https://create.roblox.com/docs/production/promotion/content-maturity)
- [Roblox Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)
- [Highly Engaged Player Threshold Drops to 250](https://devforum.roblox.com/t/highly-engaged-player-threshold-drops-to-250/4820164)
- [Kids and Select: reward-driven media feeds](https://devforum.roblox.com/t/roblox-kids-and-select-new-restrictions-on-reward-driven-media-feeds/4829188)
- [Clarifying Requirements for Paid Random Items](https://devforum.roblox.com/t/clarifying-requirements-for-paid-random-items/4654622)
- [Paid random items policy](https://create.roblox.com/docs/production/monetization/virtual-items)
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
- [Age Checks to Access Chat, Team Create and Links](https://devforum.roblox.com/t/age-checks-to-access-chat-studio-team-create-and-links-on-roblox/4079702)
- [Facial age checks now required to chat](https://about.roblox.com/newsroom/2026/01/roblox-age-checks-required-to-chat)
- [Age Check to Chat fast-follow roadmap (Feb 2026)](https://devforum.roblox.com/t/february-6-2026-an-update-on-our-age-check-to-chat-fast-follow-roadmap/4340230)
- [Introducing Kids and Select accounts](https://about.roblox.com/newsroom/2026/04/introducing-roblox-kids-and-select-accounts)
- [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications)
- [New Advertising Policies & Standards](https://devforum.roblox.com/t/new-advertising-policies-standards/4527365)
- [Advertising Standards](https://en.help.roblox.com/hc/en-us/articles/13722260778260-Advertising-Standards)
- [DMCA guidelines](https://create.roblox.com/docs/production/publishing/dmca-guidelines)
- [Roblox Community Standards](https://about.roblox.com/community-standards)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
- [Sportskeeda: anime games and DMCA](https://www.sportskeeda.com/roblox-news/news-roblox-enforces-dmca-anime-games-face-danger)
- [Transfers API](https://devforum.roblox.com/t/disabling-cross-game-sales-of-passes-and-dev-products-and-introducing-the-transfers-api/4618396)
