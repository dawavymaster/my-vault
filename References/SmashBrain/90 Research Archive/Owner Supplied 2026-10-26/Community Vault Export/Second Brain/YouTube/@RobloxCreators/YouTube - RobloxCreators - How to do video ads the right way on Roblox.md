> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to do video ads the right way on Roblox"
tags: [source/youtube, type/monetization, lesson/video, guide, business-growth, topic-monetization, topic-analytics]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=R6HbXwyuHzY
video_id: "R6HbXwyuHzY"
original_title: "How to do video ads the right way on Roblox"
date: 2026-05-20
duration: "9:30"
duration_seconds: 570
views: 6516
likes: 150
comments: 46
chapters: 6
quality: keep
quality_score: 12.9
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to do video ads the right way on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=R6HbXwyuHzY) · 2026-05-20 · 9:30 · 6,516 views · 150 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-R6HbXwyuHzY-02_00084s_what-are-they.jpg|480]]

## Summary

Duck talks with Nick from Roblox's ads team about **rewarded video ads**: players choose to watch a full-screen video in return for an in-game benefit. Roblox's research says most games are under-monetized (low payer conversion in Creator Analytics), yet two in three developers think they're over-monetized. Rewarded video is pitched as a way to earn from non-payers while adding to play time.

The example is *Barry's Prison Run* (Platinum Falls):
- the ad is **discoverable** (front and centre, not buried in a shop);
- it's **additive and optional** (a valuable hat), never blocking.

The most common reason ads "don't pay" is too few impressions. Reporting focuses on:
- **opt-in rate** (low = make it more visible);
- **frequency** (a couple of views per user per day);
- the **EPM** breakdown (earnings per 1,000 ads), especially **reward rate**: the share who finish, ideally 90%+. A low reward rate means the reward is weak or shown too often.

A forecasting tool estimates earnings from your stats and an ad load before you commit.

## Key steps

1. Check eligibility, then use the **earnings forecast** to see whether ads are worth it for your game.
2. Pick a reward players actually value, and make watching optional and repeatable.
3. Put the offer where most eligible players will see it (lobby, between rounds), not in a hidden corner.
4. Run it as an **experiment** first and watch retention and play time.
5. In reporting, raise **opt-in rate** (visibility) and **frequency** (more placements or return points). Keep **reward rate** high (90%+) by improving the reward or showing it less.

## Code and settings

Original flow based on the docs pattern. The reward is a Developer Product granted in `ProcessReceipt`:

```lua
-- Server
local AdService = game:GetService("AdService")
const REWARD_PRODUCT_ID = 0 -- your dev product id
local function offerAd(player: Player)
	local ok, result = pcall(function()
		local reward = AdService:CreateAdRewardFromDevProductId(REWARD_PRODUCT_ID)
		return AdService:ShowRewardedVideoAdAsync(player, reward)
	end)
	return ok, result -- grant the item in MarketplaceService.ProcessReceipt, not here
end
```

On the client, call `AdService:GetAdAvailabilityNowAsync(Enum.AdFormat.RewardedVideo)` right before showing the button.

## API check (Creator Docs, 2026-10-24)

- `AdService:GetAdAvailabilityNowAsync()`, `CreateAdRewardFromDevProductId()`, `ShowRewardedVideoAdAsync(player, reward, placementId?)` and `RegisterAdOpportunityAsync()` (opportunity tracking) are current.
- Rewards are granted through `MarketplaceService.ProcessReceipt`.
- `AdService:ShowVideoAd()` and `VideoAdClosed` are **deprecated**.
- Placements are created in Creator Dashboard → Monetization → Ads → Placements.

## Chapters

- [0:00](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=0s) Introduction
- [1:17](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=77s) What are they?
- [1:41](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=101s) Why should you care?
- [2:35](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=155s) How do you do it?
- [5:43](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=343s) Reporting
- [7:38](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=458s) Forecasting

## Keyframes

![[robloxcreators-R6HbXwyuHzY-02_00084s_what-are-they.jpg|360]]
[1:24](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=84s)

![[robloxcreators-R6HbXwyuHzY-03_00109s_why-should-you-care.jpg|360]]
[1:49](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=109s)

![[robloxcreators-R6HbXwyuHzY-04_00163s_how-do-you-do-it.jpg|360]]
[2:43](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=163s)

![[robloxcreators-R6HbXwyuHzY-05_00351s_reporting.jpg|360]]
[5:51](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=351s)

![[robloxcreators-R6HbXwyuHzY-06_00466s_forecasting.jpg|360]]
[7:46](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=466s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Monetization
- Advertising and Sponsorships
- Developer Products
- Analytics and Retention Metrics
- [[YouTube - RobloxCreators - How to use Configs and Experimentation to grow your game faster]]
- TizzyRBLX12 - Monetization Playbook

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=0s) Introduction**
>
> Everybody, I'm Duck C'ariello. This is Nick, and today we're talking about ads. Yeah, we are. [laughter] All right. Can we start off by sharing you what you shared a stat about Roblox games, Roblox experiences being under-monetized, like objectively compared to maybe other games in the industry, or comparatively, but yet devs feel like they're over-monetized. Yeah, a lot of the research we've done, when you look at your payer conversion rate, and you can do this yourself in creator analytics, you find that your payer conversion rate is actually pretty low, which means you're not earning much from a large majority of your players. But when we ask developers, "Hey, do you think that you could monetize your game more?" About two in three say, "Hey, I actually think I'm over-monetized." So, this is some of the things that we're trying to help with is how can I actually earn more money in a way that improves play time as well, without kind of feeling like I'm being too much of a pay-to-play type game.
>
> So, video ads. It's why we're here. You can do it ethically, in a way that's not horrible. Yeah, there's things There's things that you want to give to your users that you need to earn a certain amount of money, and and they can watch ads in return for doing that, and that's why it's one of the most popular formats in the industry.
>
> **[1:17](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=77s) What are they?**
>
> So, broadly, high-level, what kind of ads are we talking about? The video says rewarded video ads, but like what even is a rewarded video ad? Rewarded video ads are one of the most popular formats in the industry. They basically help users, the creator, offer your users an in-game benefit in return for watching a full-screen video ad. And at Roblox, we help the devs give them the tools to implement it the way that they want, rather than just forcing it into the game. So, this might seem a little
>
> **[1:41](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=101s) Why should you care?**
>
> weird, but why should devs care about rewarded video ads? Like, what's kind of the pitch like why you should even bother doing this? Yeah, I I think it starts with, you know, wanting to earn enough money to build the game that you want, and sustain that game, and and build something that can become, you know, turn your hobby into a career. And and ads is a great way to do that and you can do that in a way that also increases play time and engagement, too. Yeah, I feel like that that's kind of like the biggest reservation, which is ironic in a video telling you to put ads in your game, but it's like there's a reservation to put ads in because you feel like it's going to ruin your game. Yeah, there's a way to do it that makes it really great for creators, for users, and for brands. There's a way to do it that helps you earn more money. There's a way to do it that gives your users things that they want, and there's a way to do it in a way that gives brands a really high-quality video ad for for users that they're looking to reach.
>
> Um and and that's kind of what we're trying to talk about and help you guys do it in a really good way. Okay, so you paint
>
> **[2:35](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=155s) How do you do it?**
>
> this picture that it's a win-win-win for brands, for creators, for players. Um how do you actually do that though? Like what is that? Do you have an example about that actually looks like for people to determine for themselves like if that's actually true? Yeah. Uh so we've got an example here of Barry's Prison Run, which the Platinum Falls guys have made. Number one, I think what they did really well is they made it discoverable. And making it discoverable is the key to making sure you earn enough to make it worth your while. Okay, and when you say discoverable, that means like not burying it in your shop or like in some back corner of your game that like people don't find, but the more discoverable it is, the more like front and center, the more money you as a creator make Yes. For putting the ad there. Yeah, that's right. You want as many of the ads eligible users to engage with it as possible if they want to.
>
> And that's where it gets to the next point of making it additive to gameplay. If users actually have to want to engage with this on their own. You shouldn't force them to engage with it. Making it additive and giving them a benefit like you can see here with the hat in the game gives them something that will make them want to do it again and again in the next time that they play, but also will ensure that they're actually getting more out of the game from engaging with the ad. So they can choose to say, "Hey, I'm willing to watch an ad to get something that's really valuable." Or hey, "No, I want to go on with my day. It's not blocking me." And this is a way where users are really choosing to do this, and that's in a way that they're going to be happy with the outcome, cuz they know what they're getting uh for their time. All right. So, say someone does that and they have a video ad in their game, but they don't feel like it's working for them.
>
> Uh how does reporting work for this? Like how can you actually tell if it's working, how you can fine-tune or iterate? Yeah, I mean, the the number one reason why people think rewarded video doesn't earn enough for them is they're not driving enough impressions, right? They might think that it's a demand problem and things like that, but it's really you didn't have enough users in your game seeing that. And so, we've changed reporting to focus on the number one thing, which is how can you get more ad impressions to grow your earnings. Got it. So, the number one pain point is video ads suck, I don't get any money from them. And the answer is like well, you didn't really show a lot of people them. So, Yeah, it's what we spoke about. It's like, hey, I was a little worried that there might be some backlash. I hid it somewhere in a corner of my game and turns out not actually many people are finding that corner of my game and so, I'm not actually earning enough money.
>
> And so, this should actually help you understand if you're driving enough impressions. This This actually happens. I I I believe it. I believe it. Yeah. I I think that it's really valid for creators to be fearful of backlash. Uh you know, cuz you want to make a game that's fun. You want to make a game that's fun. So, to to hear how to have the answer be like, just put it in the face. Just like make it more visible. Like I do think it's valuable that, you know, the insights you're sharing that there's ways that you can do that in a way that still keeps the fun alive and doesn't feel like you're harpooning all the fun out of Yeah, yeah, yeah. Yeah, I I think So, there's a a few things you can do. You can always look at, hey, I put rewarded video into my game. I'm running an experiment. How many people are still engaging? Did that do anything to my retention and play time and all of that? You should absolutely look at that.
>
> But once you're comfortable, if you do it in a way like the Barry's Prison Run guys did, you should be going, hey, how can I get more people to engage with this? Could I show it more frequently? All of those types of things. And that's what the new reporting is really built to help you focus on.
>
> **[5:43](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=343s) Reporting**
>
> So, if the oversimplification is, you know, get more impressions, and the oversimplification of that is put it at the very front of your game. There has to be nuance. Yeah, there's two key things that you'll see in reporting. Number one is your opt-in rate. This is the number of users who could see an ad that are actually engaging. And if this is really low or below the benchmark, it's a sign that you might want to make it more discoverable like we talked about with the with the example. The other one is the frequency, right? So if you only show it once, maybe not everyone is engaging to that impression level. You could have this come back later in the gameplay or you could add additional placements. And so getting your frequency up to having a user seeing an ad a couple of times a day is another way to get you more earnings. So they're the two real key elements when you look in reporting to focus on.
>
> The other thing that we've got, it's it's not as important to earnings as impression, but it is a sign of quality is your EPM breakdown. And these are some of the factors that can influence how much you make per ad. What is EPM? Earnings per mill. It's an advertising term. It basically means how much money am I making per thousand to ads. Per thousand ads? Yes. How much money you make for how many thousand ads play in your game? Yes, that's right. That's a lot of ads. Well, depends on how many users you have. You know that's actually okay, that's fair. And ads likes to make things fun where we make everything into a confusing acronym that you have to do the math. [laughter] Okay. All right. Okay, EPM. So there's a few things, right? So there's one thing that's really important is reward rate and this is how many times people are engaging with an ad and going through to the point where they get their reward.
>
> Okay, as opposed to like bailing halfway through. Yeah, exactly. Okay. And and brand this is where brands really value 90% plus. If people are bailing, it means your reward's not valuable enough or maybe you're spamming them a little bit with the reward and they're and they're wanting to jump out and it's maybe a sign you should look at either improving your reward or making it a little less frequent. So higher reward higher reward reward rate is just how many people are actually finishing the ad all the way through. That's
>
> **[7:38](https://www.youtube.com/watch?v=R6HbXwyuHzY&t=458s) Forecasting**
>
> right. All right, so say say somebody hasn't actually done ads, how can they know if ads is actually right for them? How can they know if this is something that they should actually try to do or if they should try to monetize their game through other things instead? Yeah, it's it's totally right. I think figuring out am I going to make enough money to make this worth my while is really key. And so we have a full cost out, so you can actually jump in. We built your game stats in there and you can see how much am I actually going to earn based on some kind of specific ad load, right? And that can help you understand is this money going to be worth it for me? Do I want to bring it ads into my game? And how can I start to think about hitting that ad load for for my game? So it's basically forecast trial run of you hypothesizing I think my players would respond positively to this number of ads and that means I can make this much and I am now going to try to thread that needle and find it to work for my community.
>
> Or hard pass. Absolutely not. I'm going to find something else to fund my development. 100%. So we don't want to force ads at all. We want you to, you know, feel good about putting it in your game and if if earning more money is something that would help you invest in game development or spending more to find more users, then this can be something you can test out, but that's one of the great things is is we let you choose what to do. Nice. All right, any final words? That was it. That's ads. Anything to leave off? No, ads are ads are a lot of fun. Get excited. It's it's great. Some of you may not be convinced by the end of this video, but it's a it's a good time to be alive. No. Uh [laughter] Ads are great. Ads are great. All right, that's the video. Thanks. I hope this was helpful. Bye. Do it. Do it. Uh How should we finish?
