# Kimi Yue 月

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `structured`, `curious`, `practical`  
**Styles she dislikes:** `concise`

---

## 1. First meeting (day 1)

<sub>`meet_kimi` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

> *Note: Kimi's introduction*

**Kimi:** Hi! Hi. You're new! New people need clubs! Here!

Three clipboards land in your arms. A fourth lands on top of those.

**Kimi:** I'm Kimi! Chess, Pottery, Stargazing, Competitive Napping, Bake Sale Committee, and seven more. I run all of them. At the same time.

**Kimi:** Sign up for as many as you want. Everything's free! Well, free for you. Not for anyone with a trust fund.

**Choice:**

- ▸ "Which one should I start with?"  `structured`
  - **Kimi:** Oh, you're a planner! Start with Stargazing. It's the quiet one. Then everything else. Simultaneously.
- ▸ Sign every single clipboard.  `practical`
  - **Kimi:** All of them? Nobody's ever signed all of them. I'm going to cry. I'm not going to cry. I'm a little bit going to cry.

**Kimi:** See you everywhere! I mean it. I'm everywhere.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

### Topic: Callback

<sub>`kimi_topic_callback` in [hangout.rpy](../../game/routes/kimi/hangout.rpy)</sub>

**Kimi:** Okay, quiz! Last time we talked, I told you something really important. Do you remember what it was?

She's grinning, but she's holding her clipboard very tightly.

**Choice:**

- ▸ "Stargazing. It's the only club where nobody needs anything from you."  `curious`
  - **Kimi:** You remembered! You actually remembered!
  - **Kimi:** Two hundred people in my group chats and nobody remembers anything I say. They just remember I'll say yes.
- ▸ "You framed Claudia's thank-you note."  `warm`
  - **Kimi:** You remembered that? Oh no. That's so embarrassing. That's so nice. Both!
- ▸ "Uh... was it about the bake sale?"
  - *(Deal-breaker: Kimi −10 head start)*
  - **Kimi:** Ha. No. That's okay! It wasn't important.
  - **Kimi:** It's never important. That's what I'm for, right? Background noise with free snacks.
  - She turns back to her clipboards. All of them at once.

### Topic: Clubs

<sub>`kimi_topic_clubs` in [hangout.rpy](../../game/routes/kimi/hangout.rpy)</sub>

Kimi is holding four clipboards. Two more are tucked under her arm. A seventh is, somehow, behind her ear.

**Kimi:** [your name]! Perfect timing! Chess Club, Pottery Club and the Competitive Napping Society all need a fourth person. You can be the fourth person for all three!

**Kimi:** They meet at the same time. That's fine. I'm in all of them too. You just sort of... spread out.

**Choice:**

- ▸ "Which club do you actually like best?"  `curious`
  - **Kimi:** Best? Nobody asks that. They ask which one is free.
  - **Kimi:** ...Stargazing. It's the only one where nobody needs me to do anything. We just look up.
- ▸ "Make me a schedule and I'll try two of them."  `structured`
  - **Kimi:** A schedule! Yes! I have a template. I have twelve templates. Pick a color! Any color! It's lavender. They're all lavender.
- ▸ "No."  `concise`
  - **Kimi:** Oh! Okay! That's okay. That's totally okay.
  - She writes your name on all three sign-up sheets anyway, very small, in pencil. Just in case.

### Topic: Notes

<sub>`kimi_topic_notes` in [hangout.rpy](../../game/routes/kimi/hangout.rpy)</sub>

**Kimi:** Want my notes? Everyone gets my notes! Linear algebra, organic chem, the history of interpretive dance. All free. Take as many as you want.

**Kimi:** Well. Almost everyone. Claudia had to sign a contract. Four pages. She had questions about clause seven.

**Kimi:** Clause seven says if your family owns more than one boat, you have to ask nicely. In writing.

**Choice:**

- ▸ "Why the contract for Claudia?"  `curious`
  - **Kimi:** Because the rich kids take everything and say it was theirs all along. Claudia's actually lovely about it. She sent a thank-you note. On letterhead.
  - **Kimi:** I framed it. Don't tell her.
- ▸ "Can I help you organize them so they're easier to share?"  `practical`
  - **Kimi:** You'd do that? People usually just take them and leave. You want to help *give* them?
  - **Kimi:** Okay. Okay! Folders. We need folders. I have forty folders.
- ▸ "Free notes? What's the catch?"  `pry`
  - **Kimi:** No catch! Well, the catch is people call me the free version of whoever they actually wanted to ask.
  - **Kimi:** That's not a catch for *you*. That's just a catch.

### Topic: Ranking

<sub>`kimi_topic_ranking` in [hangout.rpy](../../game/routes/kimi/hangout.rpy)</sub>

A printout is taped to the bulletin board: the midterm leaderboard. Grace first. Claudia second. Kimi's name is third, in slightly smaller font.

**Kimi:** Ha. Third again. I scored higher than last year, so they made the font smaller. That's how you know you're improving.

**Kimi:** It's fine! Third is great. Third is a podium spot. They give you a bronze-colored ribbon. It's mostly brown.

**Choice:**

- ▸ "The leaderboard doesn't know what you do here every day."  `practical`
  - **Kimi:** Twelve clubs, two hundred members, three bake sales a week. You're right. The leaderboard doesn't have a column for bake sales.
  - **Kimi:** It should. I'd win.
- ▸ "Rank yourself. Not against them. What are you proud of?"  `structured`
  - **Kimi:** Against... me? Okay. Number one: I got the Napping Society its own room. Number two...
  - She goes all the way to forty-one. She looks happier at every number.
- ▸ "Third's not bad. You're like the budget pick everyone can afford."
  - **Kimi:** ...Yeah. Budget pick. Heard that one.
  - She laughs. It doesn't quite reach her eyes.

## 3. She opens up (you're friends)

<sub>`kimi_opens_up` in [opens_up.rpy](../../game/routes/kimi/opens_up.rpy)</sub>

The activities hall is quiet for once. Kimi is alone, sorting club badges into twelve little piles. She doesn't look up right away.

**Kimi:** Hi. Sorry. I'm doing the thing where I'm in every club and none of them would notice if I left.

**Kimi:** Do you know what people call me? 'The free one.' Like, 'Grace is busy, ask the free one.' 'Claudia charges, ask the free one.'

**Kimi:** I'm not free. I'm *generous*. Those are different. One of them is a person.

**Choice:**

- ▸ "What would you do if nobody needed anything from you for a day?"  `curious`
  - **Kimi:** Nobody's ever... huh.
  - **Kimi:** I'd lie on the observatory roof and count stars. Not for a club. Just for me. I'd lose count on purpose.
- ▸ "Let's figure out which of the twelve you'd keep if you had to drop some."  `structured`
  - **Kimi:** Drop some? I couldn't. They'd fall apart.
  - **Kimi:** ...Or they wouldn't, and that would be worse. Okay. Let's make a list. A small one.
- ▸ "You're not the free version of anyone. You're you."  `warm`
  - **Kimi:** That's a really nice sentence. I'm going to write it on a clipboard.
  - **Kimi:** I have a lot of clipboards. It'll be on all of them.

**Kimi:** Thanks for listening. Really listening. You're the first person this semester who stayed after I stopped handing things out.

(You learned what Kimi likes. Check your phone.)

## 4. Favor and short lines

**She asks:** Get Lola to stop livestreaming the Competitive Napping Club.

**Menu option when you see Lola:** Ask Lola to stop filming the nappers (Kimi's favor)

**When you do it:** Lola pouts at the camera. "The nappers have spoken, babe." Kimi sends $20 and twelve thank-yous, one from each club.

**When you ask her out:** "Yes! Yes yes yes. I'll cancel eleven clubs. Maybe twelve. Tonight!"

**If her questions go badly:** "Aw. I like you! I just... let's keep hanging out first, okay?"

## 5. First date (night of visit 3)

<sub>`kimi_bonus_date` in [bonus_date.rpy](../../game/routes/kimi/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

The activities hall at night. The chairs are stacked, the banners are drooping, and for the first time all semester it's empty except for Kimi.

**Kimi:** Hi! Welcome to the only meeting I've ever scheduled with just one member.

**Kimi:** No clipboards tonight. I left them all in the closet. It felt like leaving twelve children with a babysitter.

She's strung a line of little fairy lights along the bulletin board, right over the leaderboard, so you can't read it anymore.

**Kimi:** This is my favorite place in the world when it's loud. I wanted to see if it was still my favorite when it was quiet. With you.

**Choice:**

- ▸ "Tell me about the first club you ever started."  `curious`
  - **Kimi:** Stargazing Club. I was the only member for a month. I made posters. Nobody came.
  - **Kimi:** Then one person came. Then two hundred. But I still think about that first month. It was the only time it was just mine.
- ▸ Help her take down the leaderboard, one pin at a time.  `practical`
  - **Kimi:** We can't! We're not allowed! We're—
  - She takes out the last pin herself and folds the leaderboard into a paper firefly.
  - **Kimi:** ...Okay. That felt amazing.
- ▸ "Plan our next date. Every detail."  `structured`
  - **Kimi:** Our *next* date? Oh. Okay. I need a clipboard. I promised no clipboards. I'll use a napkin.
  - The napkin plan has sixteen bullet points. Every one of them is something *you* told her you liked.

**Kimi:** Can I test something? I want to see if you really know me. Not the free version. Me.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Big projects; Crowded rooms; Group chats with two hundred members; Sharing everything |
| Dislikes | Being called the free version; Gatekeeping; Leaderboards; Rich kids who hoard notes |
| Favorite place | The student activities hall, where all her clubs meet |
| Favorite thing | A clipboard for every club |
| Symbol | A swarm of fireflies |

## 6. Confession (you pass the quiz)

<sub>`kimi_confession` in [confession.rpy](../../game/routes/kimi/confession.rpy)</sub>

Kimi stares at you for a long moment. Then she bursts out laughing, and then she's somehow crying a little too, all at once. Parallel processing.

**Kimi:** You got every single one. You *listened*. Nobody listens to me. They listen to what I can give them.

**Kimi:** Okay. I'm going to say it fast, the way I say everything, so I don't lose my nerve.

**Kimi:** I like you. A lot. More than all twelve clubs combined. Will you be mine? Just mine. Not a club. No sign-up sheet.

**Choice:**

- ▸ "Yes. And I'm not sharing you with the Napping Society."  `warm`
  - **Kimi:** Ha! They'll survive. They'll nap through it.
- ▸ "Yes. Step one: you. There is no step two."  `structured`
  - **Kimi:** That's the best list I've ever heard. I'm writing it down. On everything.

She throws her arms around you. For a second it feels like a whole swarm of people is hugging you at once.

## 7. Gala greeting

<sub>`gala_greeting_kimi` in [gala_greeting.rpy](../../game/routes/kimi/gala_greeting.rpy)</sub>

*[If Kimi is your lover]*

- **Kimi:** [your name]! Look! I'm wearing it!
- The blue *1st* ribbon is pinned to her lavender gown, right over her heart. Every club badge is gone. Just the ribbon.
- **Kimi:** I didn't organize a single thing tonight. I just came to be with you.

*[Or if you and Kimi are friends]*

- **Kimi:** Hi! You came! I only volunteered for three gala committees, which is very restrained for me.
- **Kimi:** I saved you a seat. Just one. Next to mine.

*[Or if Kimi's romance is locked]*

- **Kimi:** Oh, hi! Welcome! Free snacks are over there. Everything's free. You know how it is.
- She's already turned away, handing out programs to someone else.

*[Otherwise]*

- **Kimi:** Hi, hi! I'm running the coat check, the playlist, and the dessert table. Simultaneously! Want a cookie?

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_kimi` in [endings.rpy](../../game/routes/kimi/endings.rpy)</sub>

*[gala]*

> *Note: Kimi Monogamous ending*

The ballroom goes quiet. Chairs scrape. One by one, the girls you spent the semester with find somewhere else to look.

Then someone pushes through the crowd, lavender gown, blue ribbon, twelve club badges jingling in her fist.

**Kimi:** Excuse me. Excuse me! Coming through! Very important person coming through!

**Kimi:** So you're not the only human on campus. You're one of us. Okay. And?

**Kimi:** Everyone here spent all semester treating me like the free version of somebody better. You never did. Not once.

**Kimi:** You were my first choice before I knew what you were. You're still my first choice now.

She takes your hand in front of everyone and doesn't let go.

**Kimi:** Besides. I've always wanted a plus-one who could keep up with me.

## Pair scenes she's in

- [Gemma + Kimi](pairs.md#gemma-kimi) (with Gemma)
- [Xenia + Kimi](pairs.md#xenia-kimi) (with Xenia)
