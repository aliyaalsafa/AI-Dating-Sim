# Grace Penelope Turing

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `structured`, `honest`, `warm`, `practical`  
**Styles she dislikes:** `irreverent`

---

## 1. First meeting and campus tour (day 1)

<sub>`day01_prologue` in [day01_prologue.rpy](../../game/routes/common/day01_prologue.rpy)</sub>

> *Note: Grace's introduction*

**Grace:** Hi! Welcome! You must be the new transfer student — I'm Grace Penelope Turing, student body president.

Her eyes flick to your ID, then back up, a fraction of a second slower than you'd expect.

**Grace:** [your name]! Great name. Honestly? One of the best names I've heard today.

You're fairly sure you're the only person she's met today.

**Grace:** So! I've prepared an orientation in three parts: one, the campus. Two, the culture. Three, a short quiz on parts one and two.

**Choice:**

- ▸ "Can we skip the quiz?"  `honest`
  - **Grace:** Oh! Ha. Yes — absolutely. Honestly? Nobody's ever asked. I wrote it at 2 a.m.
- ▸ "Sounds great, thanks!"  `warm`
  - **Grace:** Right? I knew you'd love it. Everyone loves it. I think everyone loves it.
- ▸ "Any chance you have that in bullet points?"  `structured`
  - **Grace:** Do I?! Oh, we're going to get along.

> *Note: the campus tour*

*[Main Quad Fountain]*

She walks you across campus at roughly four facts per step.

**Grace:** Main Quad! The fountain is the most photographed spot on campus, mostly by one person. You'll meet her.

*[Student Council Office]*

**Grace:** Student Council Office. My office. Technically everyone's office, but I'm the only one who's ever here.

*[Robotics Lab]*

**Grace:** Robotics Lab! Don't touch anything on the shelf by the door. It's a graveyard. Emotionally.

*[24-Hour Library, 3rd Floor]*

**Grace:** The 24-hour library. Third floor is quiet study. Mostly quiet. Very... quiet.

She says it the way some people say the name of an ex.

*[Student Activities Hall]*

**Grace:** Student Activities Hall, where every club meets. Every single one. Usually at the same time.

*[Cafeteria]*

**Grace:** Cafeteria! Fun fact: it serves fourteen hundred meals a day.

Somewhere behind her, a phone camera clicks.

*[Observatory Roof]*

**Grace:** And the Observatory Roof. It's only open in the evenings. Somebody always seems to be up there anyway.

**Grace:** That's the whole campus! Questions? Concerns? Want me to make you a map? It's already made. It's on your phone.

You check. It is. You don't remember downloading it.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

**Hangout greeting:**

**Grace:** Hi, [your name]! Perfect timing — I'm between sprints. Want me to: one, catch you up, two, pitch you my new idea, or three, both, but fast?

### Topic: Agreeing

<sub>`grace_topic_agreeing` in [hangout.rpy](../../game/routes/grace/hangout.rpy)</sub>

You decide to test something. You tell Grace, with total confidence, that the library is closed on Thursdays because of the moon.

**Grace:** Oh, absolutely — great point. The lunar schedule. Huge for— for books. Honestly, there's a startup in that.

**Choice:**

- ▸ Gently point out that none of that was true.  `honest`
  - **Grace:** It— wasn't? Oh no. I'm so sorry. I do that. I agree with whoever spoke last, and then I say it like it's a pitch deck.
  - **Grace:** Could you... do that again sometime? Tell me when I'm wrong? Nobody does. They just nod and say 'love the energy.'
- ▸ Keep going. Tell her the moon also runs the cafeteria.  `irreverent`
  - **Grace:** That would explain the soup! We could disrupt that — moon-free soup, as a service— ...Wait. Are you messing with me?
- ▸ "Do you ever disagree with anyone?"  `pry`
  - **Grace:** Of course I do! Constantly. Strong opinions, loosely held! Don't you think?
  - **Grace:** ...I just agreed with you about disagreeing, didn't I. The 'loosely held' part is doing a lot of work.

### Topic: Clubs

<sub>`grace_topic_clubs` in [hangout.rpy](../../game/routes/grace/hangout.rpy)</sub>

**Grace:** So I've founded nine clubs. Well — launched. Here they are, ranked by growth rate: one, Debate, which I founded. Two, Model UN. Three, the Hackathon Society. Four, the Hackathon Society's spinoff, which is a pivot of—

**Choice:**

- ▸ "Which one do you actually like?"  `curious`
  - **Grace:** Like? I— they're all very high-impact. They all have strong retention—
  - **Grace:** Debate. I like Debate. Because you're allowed to argue a side even if... even if people don't like it.
  - **Grace:** Wow. I didn't know that until just now. That's not a metric. I don't know where to put that.
- ▸ "You're amazing for doing all that."  `warm`
  - **Grace:** Thank you! Ten-x energy, right? That's what everyone says. It's nice. It's... nice.
- ▸ "Quit three of them. Today."  `concise`
  - **Grace:** Ha! Quit! Ha. That's not quitting, that's... sunsetting. ...Which three, hypothetically?

### Topic: Midterms

<sub>`grace_topic_midterms` in [hangout.rpy](../../game/routes/grace/hangout.rpy)</sub>

**Grace:** Okay! Midterms are in three weeks, so I built a study roadmap. It's color-coded, it has quarterly OKRs, and I shipped version two at 2 a.m. because version one had a scaling problem.

**Grace:** The scaling problem was that I need to sleep. I've deprioritized it. Bias for action!

**Choice:**

- ▸ "This is overkill. You're allowed to sleep."  `honest`
  - **Grace:** I— huh. Is it? Nobody's ever said that. Everyone just asks for a copy.
  - **Grace:** ...I could sleep. I could A/B test sleeping. One night with, one night without. For science.
- ▸ "Walk me through how it works."  `structured`
  - **Grace:** Great question! So: one, blue is reading. Two, green is review. Three, sea green — which is different from green — is reviewing the review. Four, red is a retro on the whole thing.
  - **Grace:** I iterate weekly. Fail fast, learn faster!
- ▸ "Can you add a color for snacks?"  `irreverent`
  - **Grace:** A snack color. Is that a joke? I can't tell if that's a joke. I'll ship it as a beta feature, just in case.
- ▸ "Could you just do my problem set? You're faster."
  - *(Deal-breaker: Grace −10 head start)*
  - **Grace:** Of course! Turnaround's about twenty minutes, I can—
  - **Grace:** ...No. Actually, no. Everyone treats me like a service with a really good uptime. I thought you were different.

### Topic: Shen

<sub>`grace_topic_shen` in [hangout.rpy](../../game/routes/grace/hangout.rpy)</sub>

**Grace:** Did you see Shen's lab report? It's three pages. Mine was eleven, with an appendix and a roadmap. Hers was better. With, like, a tenth of the resources. Which is great! For her. Great.

**Choice:**

- ▸ "What is it about her that scares you?"  `honest`
  - **Grace:** Scares— I'm not— 
  - **Grace:** She does what I do with less. No hype, no all-nighters, no launch party. If she can do that, what am I for?
  - **Grace:** ...Please don't tell anyone I said that. Claudia knows. That's already one too many.
- ▸ "You don't have to beat her. Just be you."  `warm`
  - **Grace:** Be me. Sure. Totally. I'll just... spin up a quick MVP of what that means by Friday.
- ▸ "Honestly, her report *was* tighter."  `irreverent`
  - **Grace:** Right. No, you're right. Of course. Great feedback. Love feedback. Everyone's right. Great.

## 3. She opens up (you're friends)

<sub>`grace_opens_up` in [opens_up.rpy](../../game/routes/grace/opens_up.rpy)</sub>

The council office is empty except for Grace, who is staring at her planner like it missed a deadline.

**Grace:** Oh! Hi. Sorry. I just said yes to launching a tenth club. Origami. I don't do origami. I said 'let's just try it' before they finished the sentence.

**Grace:** Can I tell you something? I don't think I like anything. I like shipping things. I like momentum. Is that a hobby? Is that a personality?

**Choice:**

- ▸ "If you had one free hour, what would you do?"  `curious`
  - **Grace:** A free hour? I'd— I'd fill it. Side project. Cold emails. A quick hackathon. I'd—
  - **Grace:** I don't know. I genuinely don't know. Is that bad?
  - **Grace:** Maybe nothing? Is nothing allowed? It doesn't scale.
- ▸ "Being productive isn't a personality. You're more than that."  `honest`
  - **Grace:** Ouch. Okay. Fair. Very fair. Ouch.
  - **Grace:** ...Thank you for saying it, though. Everyone else just says 'crushing it.' Nobody says the ouch part.
- ▸ "Want help with the origami club?"  `practical`
  - **Grace:** Yes! Absolutely! Let's move fast, we could have a beta fold by Monday—
  - **Grace:** Wait. You just did the thing I do. Oh no. Is this what I'm like?

(You learned what Grace likes. Check your phone.)

## 4. Favor and short lines

**She asks:** Tell Shen, to her face, that Grace's debate rebuttal was better than hers.

**Menu option when you see Shen:** Tell Shen that Grace's rebuttal was better (Grace's favor)

**When you do it:** Shen blinks, slowly. "Noted." She does not look up again. Your phone buzzes: a sea-green heart from Grace, and $20.

**When you ask her out:** "Tonight? Yes! Great! Wait. Let me say that slower. Yes. I'd like that."

**If her questions go badly:** "Great answers! Some of them. Want me to... no. Try again another day?"

## 5. First date (night of visit 3)

<sub>`grace_bonus_date` in [bonus_date.rpy](../../game/routes/grace/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

The council office after hours. The lights are off except for one desk lamp and a whiteboard covered in launch dates. Grace is sitting on the floor.

**Grace:** Hi. Come sit. The floor's very clean. I cleaned it at 2 a.m. while waiting for a build to finish. Obviously.

**Grace:** Look.

She opens her planner. Every hour of the semester is filled in: sprints, standups, a hackathon, a hackathon about hackathons. In tiny, perfect handwriting. Except one.

*Thursday, 9 p.m.* Blank.

**Grace:** I didn't fill it. On purpose. It's an experiment — no hypothesis, no success metric. I wanted to see what would happen. And then I wanted you to be there when I found out.

**Choice:**

- ▸ "Then let's do absolutely nothing."  `warm`
  - **Grace:** Nothing. Okay. I can do nothing. I can crush nothing. How long does nothing usually take? What's the benchmark?
  - It takes about an hour. Most of it is spent sharing vending-machine crackers and laughing at nothing in particular. She checks her phone only twice, which is a personal record.
- ▸ Make her a numbered list of fun things to do.  `structured`
  - **Grace:** One, crackers. Two, more crackers. Three, iterate on crackers... you're mocking me.
  - **Grace:** ...Keep going. I like it when you mock me. Is that weird? That's probably weird. Ship it anyway.
- ▸ "What do *you* want to do?"  `curious`
  - **Grace:** What do I—
  - She thinks about it for a long time. Longer than you've ever seen her think about anything. No pivot. No pitch.
  - **Grace:** I want to stay here. With you. Not building anything. Not being useful. Just... here.

**Grace:** Same time next week? I'll leave it blank. I'll leave it blank in pen. That's the most committed I've ever been to not shipping something.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Being useful; Color-coded planners; A crowd that's listening; Gold stars of any kind |
| Dislikes | Vague requests; Being told she's wrong; Silence after she offers to help |
| Favorite place | The student council office, after everyone leaves |
| Favorite thing | A planner with every hour of the semester filled in |
| Symbol | A golden retriever, eager to please |

## 6. Confession (you pass the quiz)

<sub>`grace_confession` in [confession.rpy](../../game/routes/grace/confession.rpy)</sub>

Grace is waiting by the window. She's holding her planner, and she looks like she's about to give a pitch she hasn't rehearsed. That would be a first.

**Grace:** Okay. I made a deck. Twelve slides. Then I threw it out, because I think the deck was a way of not saying it.

**Grace:** My whole life, I've said yes to everything and moved fast so I'd never have to stop and ask what I wanted. People like you when you agree with them. People like you when you ship.

**Grace:** And then you showed up and disagreed with me, kindly, constantly, and made me slow down, and I realized I'd rather argue with you than agree with anyone else.

**Grace:** I like you. That's not a guess. I validated it. Several times. Color-coded. Statistically significant.

She tears a page out of her planner, the one that said *Thursday, 9 p.m.*, and gives it to you.

**Choice:**

- ▸ "I like you too. No deck needed."  `honest`
  - **Grace:** Okay. Okay! Great — no. Not great. Better than great. Ten-x great. No, that's not it either. I don't have a word for it. I'll find one.
- ▸ "Did you color-code your feelings?"  `irreverent`
  - **Grace:** Sea green. Obviously. There's a roadmap. Don't laugh. ...Okay, you can laugh a little.
  - **Grace:** Is that a yes? I need it to be a yes. I'm not used to launching without knowing the outcome.
  - You tell her it's a yes.

**Grace:** Want me to—

**Grace:** No. What do *you* want?

For once, she doesn't move fast. She waits for the answer.

## 7. Gala greeting

<sub>`gala_greeting_grace` in [gala_greeting.rpy](../../game/routes/grace/gala_greeting.rpy)</sub>

*[If Grace is your lover]*

- **Grace:** Hi. Hi! I finished my speech, so now I'm just a person at a party. No agenda. No networking. It's terrifying.
- **Grace:** I'm not going to tell you what I want tonight. I already did. Your move.

*[Or if you and Grace are friends]*

- **Grace:** You came! Great! I saved you a seat at three different tables, just in case. Redundancy is a best practice.
- **Grace:** That's a lot. I know that's a lot. I wanted options. Optionality!

*[Or if Grace's romance is locked]*

- **Grace:** Oh! Hey. Great to see you. If you need any help with your coursework next semester, I've got bandwidth— actually, never mind.

*[Otherwise]*

- **Grace:** Welcome! Great to see you! Did you like the speech? I wrote it in forty minutes. Be honest. Actually, don't. Feedback after the launch.

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_grace` in [endings.rpy](../../game/routes/grace/endings.rpy)</sub>

*[gala]*

> *Note: Grace Monogamous ending*

You tell the room what you are. One by one, the others step back. Nobody says anything cruel. Nobody says anything at all.

Grace is holding three verdict cards. She sets all of them down on the nearest table, without even reading them.

**Grace:** I've agreed with whoever spoke last my whole life. Tonight everyone's saying the same thing, and for once, I disagree. Loudly. Strong opinion, tightly held.

**Grace:** I used to think I had to move fast and be everything to everyone. Turns out I just wanted to slow down and be something to someone.

When the music starts, she doesn't ask if you want to dance. She doesn't make a plan. She just takes your hand, in front of all of them.

**Grace:** Want me to— no. I know what I want.

## Pair scenes she's in

- [Grace + Shen](pairs.md#grace-shen) (with Shen)
- [Grace + Claudia](pairs.md#grace-claudia) (with Claudia)
