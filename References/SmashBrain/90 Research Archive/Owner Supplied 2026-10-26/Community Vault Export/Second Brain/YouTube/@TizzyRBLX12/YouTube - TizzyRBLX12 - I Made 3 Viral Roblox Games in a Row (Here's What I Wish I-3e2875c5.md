> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner)"
tags: [source/youtube, lesson/video, business-growth]
creator: "@TizzyRBLX12"
channel: "Tizzy RBLX"
platform: youtube
url: https://www.youtube.com/watch?v=_JyiKfNNqls
date: 2026-10-14
upload_date: 2026-10-14
created: 2026-10-24
duration: "24:54"
views: 56234
likes: 1368
comments: 131
video_id: "_JyiKfNNqls"
transcript_source: "youtube auto-captions"
---

# I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner)

From [[@TizzyRBLX12 Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=_JyiKfNNqls) · 2026-10-14 · 24:54

**Stats (as reported by YouTube, captured 2026-10-23):** 56,234 views · 1,368 likes · 131 comments

## Summary

Launch post-mortem for the creator's third hit (a steal-the-egg pet game). Five lessons: fix onboarding step by step from the funnel, pay testers to grind the progression before launch, launch with monetization ready instead of bolting it on, collect in-game feedback, and own your team's results.

Deep dive (frameworks, not repeated here): TizzyRBLX12 - Onboarding and First Session · TizzyRBLX12 - Live Ops Workflow · TizzyRBLX12 - Monetization Playbook · TizzyRBLX12 - Progression and Economy Tuning · TizzyRBLX12 - Production Hiring and Team · TizzyRBLX12 Channel Overview

## Key numbers and steps

*All figures are the creator's own statements in this video and were not independently verified.*

- Onboarding funnel steps he tracked: join → steal egg → safe zone → return to plot → equip → place → hatch. The biggest drop was at "steal egg" because the title was misleading.
- Fixes that worked for him: auto-equip the egg, 3 food items preloaded, contextual tutorials (1K cash → trails tip; first full plot → upgrade-plot tip), first feed makes the pet 5× bigger as a "wow" moment.
- D1 was 6–8% at launch and peaked around 16% after a progression overhaul. Players hit a wall around minute 10; ~60% bought the first treadmill and 26% upgraded their plot.
- Testers were paid 1,000–2,000 Robux each to grind about 3 hours and log their progress. He fed the logs plus a reference game to an AI chat to rebalance.
- Monetization: limiteds came about 2 weeks late (regret). A 1,000-stock limited at 1,000 Robux became the #2 product. About 50% of players were female, which changed which limiteds he made.
- Speed multiplier ladder: tier 1 at 5 Robux sold 61,000 times; tier 2 at 9 Robux; up to tier 12. Cash packs were a regret.
- ARPDAU went from ~0.9–1.0 to ~2.0 after adding whale sinks, then held ~2.0 after a mobile shop UX fix.
- Feedback: an in-game mailbox prompt plus the Creator Hub Feedback tab's AI summary; patch on a separate published test place.
- Team lessons: went through ~8 modelers, wasted about $800 on AI models and $300 on a scrapped map. He says the $44K/mo title figure was extrapolated and came in ~$10–12K short. Now ~235 CCU; peak ~20K during an admin-abuse event.

## Docs check (create.roblox.com, 2026-10-24)

- Feedback tab AI summary: confirmed. Docs now call it **Deep dive with Assistant** under Audience → Feedback; it needs at least 20 player-feedback comments. An official `PlayerFeedback` API also exists for in-game prompts (see create.roblox.com/docs/production/analytics/feedback).

## Chapters

- [0:00](https://www.youtube.com/watch?v=_JyiKfNNqls&t=0s) Introduction and context
- [2:09](https://www.youtube.com/watch?v=_JyiKfNNqls&t=129s) Onboarding strategies
- [7:54](https://www.youtube.com/watch?v=_JyiKfNNqls&t=474s) Balancing game progression
- [13:57](https://www.youtube.com/watch?v=_JyiKfNNqls&t=837s) Monetization techniques
- [18:09](https://www.youtube.com/watch?v=_JyiKfNNqls&t=1089s) Feedback and testing
- [19:52](https://www.youtube.com/watch?v=_JyiKfNNqls&t=1192s) Team management lessons

## Keyframes

![[TizzyRBLX12-_JyiKfNNqls-01.jpg|320]]
*[2:17](https://www.youtube.com/watch?v=_JyiKfNNqls&t=137s)*

![[TizzyRBLX12-_JyiKfNNqls-02.jpg|320]]
*[8:02](https://www.youtube.com/watch?v=_JyiKfNNqls&t=482s)*

![[TizzyRBLX12-_JyiKfNNqls-03.jpg|320]]
*[14:05](https://www.youtube.com/watch?v=_JyiKfNNqls&t=845s)*

![[TizzyRBLX12-_JyiKfNNqls-04.jpg|320]]
*[20:00](https://www.youtube.com/watch?v=_JyiKfNNqls&t=1200s)*

## Related notes

- Onboarding Funnel
- LogOnboardingFunnelStepEvent
- First 60 Seconds Onboarding
- Guide - Game Passes and Developer Products Shop
- Skill - Monetization
- Analytics and Retention Metrics

## Transcript

> [!note]- Transcript (YouTube auto-captions; personal details redacted)
> This video is called I made three viral Roblox games in a row and here's what I wish I knew sooner. Guys, most of my videos, you know, we're celebrating wins, but in this video I want to go over all of the lessons I've learned, the mistakes I've made, the failures for one of my games which I'm going to get into. That way you guys don't have to make these mistakes yourself. If you're new here, I mean, just look at my channel, here's proof. Each of these videos I go over three different games. We have Hack a Business, Build a Base and Steal, and Raisin Domly. Those are my three previous releases that went viral, okay? Now, without further ado, let's just [ __ ] dive in, man.
>
> We got a lot to go over today. I got screenshots, I got a lot of validated data. I just want to chop this up with you guys, all right? Let's start here, okay? Lesson number one, details matter a lot, especially for onboarding. You can see our game, Raisin Domly, it went viral around last month, you know, Caylus played it, Foltyn played it, etc., etc. I want to be crystal clear about something, all right? Time to be radically transparent.
>
> You guys see this title here? I made another $44,000 month Roblox game. This revenue screenshot was taken on a Monday after we had weekend revenue and I extrapolated it out. I did expect the game to make around 40 grand. Full transparency though, the game is now pretty much dead. You can see 235 CCU and here's how much total USD it's made accounting for DevEx rates. So, around 10 to 12 grand short from what my video title said, but that's just radical transparency. And also, I'm moving away from simulators for this reason cuz I just can't [ __ ] sustain a family by making games that only survive for a month.
>
> So, that's a whole different story for a different day, but if you are trying to, you know, make a nice little bag here, this video is going to be perfect for you, dude. I'm going to break down, now that this game's dead, I can like finally like go back and show you guys everything. It's hard for me to make videos cuz you guys just copy my [ __ ] when the game's actively popping off. But now that it's dead, good news for you, I can share everything I've learned along the way. So, lessons learned from onboarding. Let's take a look at our onboarding funnel here. All right? Here's the biggest thing.
>
> Okay? First things first, I've said this in previous videos, but if you're new, I'm going to reiterate here. You want to track every single little step in your onboarding. You can see first step is always join, okay? Then we have steal the egg, enter a safe zone, return to plot, equip egg, place egg, hatch egg. All right? Biggest drop-off is steal the egg. Reason being, our title was misleading.
>
> I actually wish that we took this game's core loop a different direction. I think it was kind of a cop-out for us to go with the steal the egg route. I think there's a lot of potential with this fantasy of raising an anomaly. But again, lessons learned, right? Lessons learned. Another huge thing when it comes to onboarding, guys, especially for these simulators, okay? We noticed previously there was a drop-off with like even just equipping the egg in the hot bar. You guys would need to understand for the first 90 seconds, you want to create a frictionless experience, okay?
>
> So, forcing the player to actually equip the egg in their hot bar creates friction. If you look at Stealing Egg, you look at the biggest egg games, when the player actually brings that egg over the finish line, okay, into the safe zone. A lot of those games that are crushing it will have the player auto equip the egg. Meaning, they don't have to go into their hot bar to actually select and equip the egg. All right? That's very minor, but these little things add up for a frictionless experience for the first 90 seconds. We did the same thing with the food. Okay?
>
> Big lesson we learned with onboarding is, you know, previously our onboarding was player goes to steal egg, they bring it back to the safe zone, okay? They hatch the egg, they go to the food shop, get food, feed food to anomaly, and then go to treadmill. It was too much friction. Why? Because we don't need to teach the player where food comes from until they contextually need to understand where food comes from. Let me give you an example. What we did to change onboarding is player brings the anomaly, you know, back to their plot via the egg, hatches the We put food already in their inventory. A lot of big games do this, okay?
>
> Food is already in their inventory. And when they get to that actual feed the anomaly step, they don't have to go to the shop to buy food. And we teach where food comes from the moment they run out of food. This is called contextual tutorial, okay? So, what would happen is And man, I mean, this video might be [ __ ] long cuz I'm explaining in in detail all this [ __ ] But what what would happen is the player has three hamburgers in their hot bar, right? Once they run out of those three hamburgers, that's when we then teach them, "Hey, go to the food shop. This is where food comes from, okay?" A player could theoretically just feed the anomaly once, one hamburger, and not learn where food comes from until 5 minutes into the session when they finally run out of food. You get what I'm saying?
>
> All right? Another thing we did during onboarding is, you know, in our game when you feed the anomaly, it gets bigger, but for that first feed, we intentionally made that first feed be a big wow moment. So, you feed the anomaly and it gets like five times the size, right? It gets five times bigger than it normally would in the regular game just to kind of teach that wow moment. This is the core loop, okay? And feeding this thing makes it big. Another thing I learned is introduce them to the core loop and set them free immediately, right? In the beginning, when we're doing onboarding for this game, we were just trying to do too much, bro.
>
> We were trying to teach them where food comes from. We're trying to teach them, you know, how to operate their treadmill, how to upgrade their plot, how to get trails. It was just too much. And another big thing I learned is you don't want to context switch too fast. Okay? What I mean by that is if you just taught the player, you know, where anomalies come from, let them go steal another egg before you're like, "Hey, here's how to buy this and here's how to buy this and here's how to buy this." This is a big thing I see when reviewing games is you guys will just spam these players with just too much at once. Like, teach them the core loop. Here's how to get the thing.
>
> Here's how to get money from the thing. And here's how you can progress to go get more things. Okay? That's a literally it. And then you can fire contextual tutorials. What's a contextual tutorial? Contextual tutorial is basically like a mini tutorial that you can fire, you know, 5 or 10 minutes into the session. You don't have to bombard them with everything all at once in the beginning of the session, bro.
>
> Okay? The way we would do this is basically we would have a trigger in the back end where it'd be like player reaches, let's say, 1K cash equals fire contextual tutorial teaching, you know, where to buy trails. Okay? Another example is first time player reaches max plot capacity. Okay? Equals teach how to upgrade plot. All right? So, what we would do is like the first time they go to place an anomaly when their plot's already full, that's when we would then teach them how to upgrade your plot.
>
> Okay? That's what a contextual tutorial is, guys. And you should use them more often than not. For actual onboarding, the first 90 seconds, keep it super short, quick, and easy, and just let them engage. Don't spam them with arrows and go here and do this and upgrade this and upgrade this and also upgrade this. It's like if you teach them, in this example, how to upgrade a treadmill, let them feel that upgrade first before teaching them another upgrade that they haven't felt how that actually affects the gameplay. You get what I'm saying? Anyways, let's let's keep going cuz we got a lot to go over here.
>
> Okay, number two, and this is like the biggest thing I've seen requested in my server. Do not wing it with progression. Big mistake we made with this game. Let me show you guys something. Okay? Look at our [ __ ] D1, bro, when we first launched this game. This is home wreck D1, okay? This is atrocious, dude.
>
> 6%, 8%, 7%. Look at our D1 after we overhauled progression. Okay? Now, this is going to get into balancing cuz everyone's like, "How do you actually balance a game?" Guys, am I the perfect guy to ask when it comes to balancing? No, but I use the same mental model I've taught in all my videos, which is looking at qualitative and quantitative data to come up with a hypothesis on how to improve a bottleneck in the game. And we had a huge progression wall for the first 5 to 10 minutes, okay? And this is my fault. I made the mistake by not playing my own game on a fresh alt account.
>
> Okay? I kept testing the game on my account that I already had stuff progressed. I already had treadmills unlocked. I already had [ __ ] unlocked. And I made the mistake when we launched by not playing the game on a fresh alt account. Guys, when I play a game, okay, and I'm testing progression, let me just zoom this [ __ ] out. This is what I'll do, right? I'll be like, "Okay, minute one, okay?
>
> First treadmill unlock, okay? Uh min five, right? [ __ ] zone three reached, okay? Min six, you know, first trail unlocked." And that's what I'll do. I'll take a note of that, okay? So, I'll play it myself. I'll also give it to testers, which I'm going to get into, okay? But, this is this was the problem with the game.
>
> We had a huge progression wall around minute 10 in the user's first session. So, how did I actually solve this? Cuz like look at this. This D1 was [ __ ] right? Absolutely [ __ ] And then after this, I think it peaked at around like 16%. So, it just started going up because that first 5 to 10 minutes, there was just two It was like a downward spiral progression wall. It's like it was too hard to progress in the next zone. The treadmills were too expensive, and they didn't know how to upgrade their plot.
>
> So, they were just stuck. Okay? So, I found that by first testing on an alt account and then using qualitative and quantitative data. What is quantitative data? Quantitative data is just numbers, bro. So, what I highly recommend, and shout out to Scripted Eli, he's the goat, you know, one of my programmers, just absolutely cracked, okay? Follow him on Twitter. Check out my Twitter.
>
> You can see I yap about him all the time. Anyways, what he did is he set up funnels for us for progression, okay? I actually had never done this in my previous games. I was always just focused on the first time user experience, right? onboarding. But, we started tracking actual, you know, progression milestones, okay? When did they buy the first treadmill? When they buy the second treadmill?
>
> You can see in this this screenshot was taken around the same time when progression was [ __ ] is dude, only around 60% of people purchased their first treadmill, okay? So, it's like either it's confusing on how to purchase a treadmill or we're not introducing at the right time or the first treadmill's too expensive. So, we made the first treadmill cheaper. After that, it just got progressively worse, like the second, third, fourth, fifth, sixth, seventh, eighth treadmills were just like too expensive, okay? More specifically, the early game. All right? And then look at this, bro. Only 26% of players were upgrading their plot.
>
> So, again, the first plot upgrade was too expensive, and they didn't know how to do it. So, you want to track [ __ ] everything, bro. Everything. This is really good data to look at. Okay? So, now I have two points of data. I have you know, my own personal anecdote like testing the game, I felt a progression wall. I'm actually looking at data here.
>
> I can see that players are reaching a progression wall, okay? And then what I do personally, this is a hack, is I will have my testers go and make an entire [ __ ] document. You can see this. Treadmill one, he it cost him 1K, he unlocked it at 45 seconds. Zone one, okay, he has 1K speed, he got to zone one in 50 seconds. And then he takes note, "SCP hits me even when I have the required speed plus a little more." Okay, that's a [ __ ] problem cuz he can't even progress, the thing's too fast. We had to nerf that several times. Zone two, 10K speed, 5 minutes 40.
>
> So, he'll go and note all of this. I'll usually get like two or three guys to do this and I'll pay them, you know, anywhere from, you know, 1,000 to 2,000 Robux to just grind the game for like three [ __ ] hours and make a big ass document like this. And then I'll feed all of this [ __ ] to GPT. I'll be like, "Hey GPT, here's our reference game, it's called Stealing Egg. Study how that progression works. Here's all of our data, okay?" I'll send it all the screenshots and then I'll give it this all of this information that my testers laid out for me and I'll just be like, "All right, let's brainstorm. How do we [ __ ] balance this game, okay?" And that's what we did. We fixed early game and then we had an issue with mid to late game and we had to smooth that over and it's just like a continuous thing.
>
> Looking back, I wish I did this like before we launched because we were on home wreck, which is like absolutely cooked D1 for about a week or two. Not two weeks, it was definitely like a week and it was just like [ __ ] us. I think the game would have scaled and hit a much higher peak. I think it's all-time peak was around 20K CCU during admin abuse, by the way, if you guys are curious. But, yeah, man. Progression, how do you actually do it? Um, track everything, every single progression milestone. If, you know, a user in your game purchases treadmills or it's like a pickaxe or whatever the [ __ ] it is, whatever's that core thing that allows them to progress, track every single milestone for that, and then have your play testers go in there, pay them, you know, some Robux, and be like, "Here is the format that I want you to follow, and just, you know, grind the game for 3 hours and tell me when you start feeling like you're getting stuck." Okay?
>
> And that's that's how I do progression. Is it the best way? I don't [ __ ] know, man. There's probably some dude out there, some dev that knows like calculus that uses spreadsheets and and raw math to calculate the [ __ ] That's That's not how I do it, okay? I try to use several different data sources. Anyways, moving on. Launch with good mono from the start, don't neglect it, okay? NewFissy actually taught me this recently in the server, and I'm I'm starting to realize this, and this is what we're doing for our next game.
>
> And like I said, guys, I'm I'm getting out of the sim market. It's just like it's it's [ __ ] with AI. I'll make a separate video about it. You can still definitely make a bag from it. Like it's definitely still a good time to make a bag from it, but are these games going to, you know, pay the bills for years on end? Probably not, unless you have the next Steel 'n Egg. So, that's just my personal opinion, but let's let's get into this. Launch with a good mono from the start, because our game, the issue with our game is, I mean, we had dev products similar to Steel 'n Egg.
>
> I'll just call it what it is, right? Player goes on the treadmill, they can purchase their speed upgrades, right? They have speed multiplier. You can see here, this is all of our best-selling products from the past 29 days. And where I [ __ ] up is I launched limiteds way too late. We didn't have those whale products soon enough. Okay? You can see, this is now our second best-selling product.
>
> It's a literally just, "Hey, here's this character. It's a locust. We have a thousand of them in stock. The scarcity is real. It's not like we just like restock them all the time. And it's for a thousand Robux. You can see, it's making us good money, right? But we launched with this probably like 2 weeks into the game being live, and added some more products for whales, like the admin treadmill.
>
> And listen, listen. Take this [ __ ] with a grain of salt, okay? Cuz let's look at the facts. This This game has died, okay? This game has died. Most games like this die. Could the game have been stretched a little bit more? Did some of these products potentially fry our economy?
>
> Maybe. So, just keep that in mind, bro. Like, you don't want to make [ __ ] too OP. Another regret I have with this game is selling cash packs. I think that was really stupid. I think that contributed to frying our economy. Also, just spammed the like good [ __ ] way too often during admin abuse, okay? This This video is just me yapping about like lessons learned, okay?
>
> Um also, you know, something I noticed looking at our demographics we had around the time the peak of this game, around 50% of our players were female. So, I wanted to launch a limited that was catered towards the female audience cuz this guy is kind of scary, right? So, I added like a snake corgi for the female audience, and it also sold decently well, okay? Not as well as the locus, but like decent, right? And then also, what we did is like we have food in our game. So, I just made the most OP food more scarce cuz it makes sense for balancing issues, and then I also jacked up the price. So, there was actual real scarcity in the game cuz we didn't want people to just have this OP food all the time. It would cook our economy.
>
> And this ended up being our best-selling food. So, I'm not surprised. So, what's the actual mono strat? Spam consumables, okay? What's a consumable? This is like the instant hatch. This is like the uh well, yeah, instant hatch is basically the only consumable. And then you kind of want to have these um what's it called?
>
> Cheap entry-level products that stack on top of each other just so the player can get over that player-to-payer threshold. It's a psychological threshold. A lot of e-commerce stores will do this with something called a loss leader, where they'll lose money on the first purchase and make money in the back end. All right? So, we had, you know, the speed multiplier tier one, look at the volume, right? 61,000 sales, only five Robux, and then nine Robux, and then it stacked from there on, going up to I think I think tier 12, okay? Then we had our consumables here, which is instant hatch, all right? If you want to have even more sauce and specifically just monetization, check out this video.
>
> I think a lot of people are new to the channel and like think that I just repeat the same [ __ ] but there's a lot of good early days sauce on my channel that you guys are missing out on. Watch this video, it's really good in my opinion. I break down hacking business, all the best selling products as well. Let me show you guys our ARPDAU, okay? This is right around where we implemented whale sinks. Okay? ARPDAU was around like I think it was like 0.9, maybe one. Implemented whale sinks, boom, shot up to like 2.0, okay?
>
> Started dying cuz you know, the game started dying, and then boom, fixed some mobile UX issues with the shop. Go check our game, you'll see what I'm talking about, and back up to around 2.0 ARPDAU, which is not bad for a sim like this, okay? What's next here? Player feedback is everything. Something we did with this game that I'd never previously done, which seems so stupidly obvious, is have an actual feedback proxy prompt in the game. So, we have a little mailbox in the game, if you can check it out. Player walks up to it, they can leave feedback, okay? This is a field day for me cuz I love [ __ ] data, right?
>
> Now, I can see even more feedback. Okay, so that's the first thing. You can also like summarize here, guys. If you go here, you'll see full report. Very valuable, like AI will summarize, you know, lag issues, inventory management, game balance, okay? And this is another thing that I'm doing with my new game that I wish I did sooner is have a dedicated group of testers before you launch, okay? The issue with this game is we kind of launched it, and then we started like patching daily after it was already live in algo, and I think it kind of bit us in the ass, honestly. I wish we had testers go in there and find all these bugs before we launched.
>
> So, keep that in mind. And also, you're always going to want to have a dedicated test place, okay? That's published to Roblox, so you can test on live Roblox, not Studio because there's going to be bugs on live Roblox that don't show up in Studio, bro. Another thing to note, guys, if you make good games and you treat people well, testers will follow you through all your games. Like we have the same testers follow us throughout our games and they just love us and we love them. Shout out to them. And testers are how we found major game-breaking things that were just frying our economy. Like one of our testers is a sweat and he just spammed like the best toy ever and got like one quadrillion freaking in-game cash and just like climbed to the leading leaderboard way too fast.
>
> So, shout out to that tester. So, fifth and final thing here, you are responsible for the final outcome of the product. What do I mean by product? I'm talking about your game, bro. Okay? If your team sucks, it's your [ __ ] fault. Take ownership. Suck it up, buddy.
>
> Huge issue with this game. Okay, huge issue with this game. We chewed through probably, I [ __ ] you not, this is not even an exaggeration, probably eight different modelers for this game. Okay? Here's where I [ __ ] up as the project manager {slash} producer {slash} game owner, whatever you want to [ __ ] call me, okay? Is I contracted these modelers and I just told them, "Hey, here's like a loose idea. We kind of want plushy style for anomalies and yeah, cook up whatever comes to your mind, full creative freedom." The result was we have three different art styles. We didn't even use these models.
>
> I paid $800 for these models from two modelers that I found out later were completely using AI and just were terribly rigged, animations were cooked. It was just [ __ ] dude. So, $800 down the drain, right? This modeler, great art style. We loved it. You know, then my third modeler here was just kind of doing his own thing. And this is my fault, okay? This is completely my fault because I let the modelers come up with their own art style.
>
> The result was three different art styles, bro. So, guys, use AI to give references from the start, okay? If you have a talented team member that's not delivering the outcome you want, usually it's because you're not communicating clearly enough exactly what you want. You need to use AI, take some time to give them clear references, okay? If they're good, they will get it done. Here's another lesson. Hire fast, but fire faster. Issue I had, early days with this game, we had an entire map we had to scrap.
>
> I wasted $300. I mean, this [ __ ] happens to me all the time because I hire someone, I think they can do the job, and then it ends up they can't do the job. I just got to get them out of the [ __ ] team, okay? So, here's an example, you know, one of my modelers said they'd have 25 models done by X time. Let's say they're like, "Hey, by Wednesday next week, I'm going to have 25 models done." Wednesday arrives, they have four models done. I'm like, "Bro, I'm on a time crunch. This is a trend game. I need this game launched by end of week." Like, this happened several times, several broken promises.
>
> Where I [ __ ] up as a leader is I just let him get away with it, okay? And if your team fails, it's your fault. So, I had to let this guy go. All right? Because he just could not keep up with the pace in the workload. And And that's my fault. I think I put too much on him, okay? I was asking him to create unique characters in a compressed time window when he was just not the guy for the job.
>
> It doesn't mean he's not talented, it just means like it was too much for him specifically at the time. He had a lot on his plate, right? So, I need to recognize that and just like peacefully let it be. Hey bro, I'll pay you for the models. Thanks for your work. Boom, let's cut it here. Lessons from management. Give your art style guide from the [ __ ] start.
>
> Or you're going to get three different art styles, and it's going to be major bottleneck for you. Do not settle for mediocrity, bro. >> [laughter] >> We had this kid that I hired for a map, and, you know, he's saying, "Yeah, you know, I'll get the map done." I And I like, "Bro, you really need to like get on this. Like, what are you doing? You're lacking. He's like, I have a test I have to study for Monday. He sends me a video of the map, bro. You know, showing off the work he's done.
>
> And I can hear him [ __ ] playing Roblox in the background of his video. Right then and there, I'm like, yeah, it's wraps, dude. It's wraps. Like, you no integrity, you're making [ __ ] up, you're making up excuses. You know, kid was a young kid. So, do not settle for mediocrity. Fired him. Boom, got a new builder in there, right?
>
> One bad seed, guys, can poison your entire team's culture. Okay? This same kid was like giving weird feedback to other team members, you know, kind of like teasing them, saying weird [ __ ] about their their work, and then just kind of like moaning and groaning and be like, oh, I don't want to do this. Can I have an extension on this and blah blah blah? And I'm just like, hey, bro, like, I don't want to deal with this. It's wraps. Let me pay you for what you've done. Get the [ __ ] out of here.
>
> Okay? All love, but like, we're This team is A players. We move fast. And if you're in here complaining, it brings down the vibe of the entire team. And this is your fault as a leader for your studio, whatever you're running here, you can't settle for that [ __ ] dude. Okay? If I showed you guys the map he built, I mean, it's it's it's a night and day from the new builder we hired. We got a new builder on.
>
> Fault to Deep, shout out to him. Bro cooked up an exceptional [ __ ] map. I mean, just look at the game within like 2 days. No excuses, right? So, that's it for this video, guys. This is all of the things I wish I knew sooner. Kind of sharing all the lessons for Reason Anomaly. We got a new game coming out, FPS game that we've been working on for almost 6 months now.
>
> Super stoked. Should be releasing this Saturday. If you're curious, maybe we'll play test it in the Tizzy Town server. But, yeah, man, I'm moving on from Sims. It's just too much for me. Like, I'm not trying to pump out slop monthly. Rather pump out some high-quality [ __ ] and innovate. That's That's no no shame.
>
> Use slop, stack cash, and then work on those passion projects, guys. You got this. Much love to y'all. Peace.
