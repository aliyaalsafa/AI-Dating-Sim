# Claudia Opus

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `honest`, `curious`, `warm`  
**Styles she dislikes:** `concise`, `pry`

---

## 1. First meeting (day 1)

<sub>`meet_claudia` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

> *Note: Claudia's introduction*

A girl in a camel coat looks up from a window seat, fountain pen in hand, as though she's been expecting you for a while and is too polite to say so.

**Claudia:** Hello. I'm Claudia. I want to be careful here, but I think you should know there are already four rumors about you.

**Claudia:** By my estimate, two are kind, one is neutral, and one is unkind with perhaps sixty percent confidence. I'm happy to share the kind ones.

**Choice:**

- ▸ "What are the other two?"  `pry`
  - **Claudia:** Ah. Those aren't mine to share. I'm sorry. I'd say the same about you, to them, if that helps.
- ▸ "What do *you* make of me so far?"  `curious`
  - **Claudia:** ...Oh. People usually ask what I know, not what I think.
  - **Claudia:** I think you seem kind. Give me a week and I'll have something more nuanced. Possibly an essay.
- ▸ "That's sweet of you. Thank you."  `warm`
  - **Claudia:** Of course. I'll write you a welcome note. I write everyone one. Yours may run a little long.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

**Hangout greeting:**

**Claudia:** Hello, [your name]. I'm so glad you came by. I'd ask how you are, but I'd like to hear the long version, with error bars, if you have the time.

### Topic: Notes

<sub>`claudia_topic_notes` in [hangout.rpy](../../game/routes/claudia/hangout.rpy)</sub>

Claudia is writing on cream-colored card stock with a fountain pen. Beside her is a small stack of sealed envelopes and an open spreadsheet titled *Marginal Utility of Gratitude, Fall Term*.

**Claudia:** Oh, forgive me. These are thank-you notes, for the people who held the door this week. There were eleven of them, and one held it twice, so she gets a postscript.

**Claudia:** There's a rather lovely body of research suggesting that a handwritten thank-you raises the recipient's mood far more than the sender predicts. People systematically underestimate it. So, by my rough estimate, this is the most good I can do per minute before lunch.

**Claudia:** I'm sorry, is that strange? I've been told it's strange. I apologize. And now I'm apologizing for apologizing, which I'm told is also strange.

**Choice:**

- ▸ "It's not strange. It's lovely."  `warm`
  - **Claudia:** That's very kind. I'm going to pretend I'm not writing that down, but I am, in my head, in ink, with a confidence interval of essentially zero width.
- ▸ "Do you ever write one you don't send?"  `curious`
  - **Claudia:** ...That's a perceptive question, and I want to answer it honestly, which means the answer is yes. Rather a lot of them.
  - **Claudia:** I keep them in a notebook. The sent ones say what's polite. The unsent ones say what I actually think. It's a sort of control group for my own courage.
  - **Claudia:** Perhaps one day I'll let one out. Like a bird. A very well-punctuated, carefully peer-reviewed bird.
- ▸ "Honestly? A text would be faster."  `concise`
  - **Claudia:** It would. You're quite right. And faster is often better; I'd never argue against efficiency, I'd be drummed out of my own reading group.
  - **Claudia:** But nobody keeps a text in a shoebox for thirty years. Over a long enough horizon, I think the note wins. I'd like to be kept in a shoebox. Metaphorically.
- ▸ "Who's the one who held it twice?"  `pry`
  - **Claudia:** Ah. I'll tell you she was carrying a cello at the time, which raises the expected heroism considerably. The rest is hers.

### Topic: Opinions

<sub>`claudia_topic_opinions` in [hangout.rpy](../../game/routes/claudia/hangout.rpy)</sub>

**Claudia:** Someone wrote on @x_unfiltered that I don't have opinions, only "vibes, footnotes, and a trust fund I give away to mosquito nets." Which is unkind, and roughly three-quarters accurate.

**Claudia:** I do have opinions. I just stress-test them so many times before I say them that they get worn smooth. Like sea glass. Or a very thoroughly replicated study.

**Choice:**

- ▸ "So tell me one. Right now. No hedging."  `honest`
  - **Claudia:** Right now. No confidence interval. Goodness. All right.
  - **Claudia:** Ducks are the most underrated animal on this campus. They are dignified on land, competent on water, and absolutely unhinged in the air.
  - **Claudia:** ...I have about forty more of those. Most of them are about ducks. I've never told anyone that. I didn't even caveat it. How thrilling.
- ▸ "What do you actually think about it?"  `curious`
  - **Claudia:** About the post? I think it stung, and I'd put maybe seventy percent on whoever wrote it being lonelier than they let on.
  - **Claudia:** And I think I'd still rather be careful than cruel. Carefulness compounds. Even if careful looks like nothing from far away.
- ▸ "Here's the plan: you post one hot take a day."  `structured`
  - **Claudia:** A schedule for boldness. Grace would adore this; she'd want to ship it tonight. I'd want to pilot it first with a small sample, draft each take for a week, and post it on the following Tuesday, at which point it would be lukewarm.
- ▸ "Who do you think wrote it?"  `pry`
  - **Claudia:** I have a guess. A fairly confident one, actually. I'm still deciding whether it's mine to say. Until I've decided, I'm afraid the answer is a very warm silence.

### Topic: Secrets

<sub>`claudia_topic_secrets` in [hangout.rpy](../../game/routes/claudia/hangout.rpy)</sub>

**Claudia:** I want to be careful here, but I think you should know something, and I'd like to explain my reasoning before I say it, if that's all right. Benefit to you: moderate. Harm to anyone else: negligible. I've checked.

**Claudia:** The vending machine on the second floor gives two snacks if you press B4 twice. I'm telling you because you skipped lunch yesterday, and I worry. That's all. That's the whole secret.

**Choice:**

- ▸ "You did a cost-benefit analysis for a vending machine."  `irreverent`
  - **Claudia:** I do a cost-benefit analysis for everything. I once wrote a footnote on a birthday card. It cited a meta-analysis.
  - **Claudia:** ...You're laughing. Good. I hoped you would. I don't always know if I'm allowed to be funny.
- ▸ "How do you decide what's yours to tell?"  `honest`
  - **Claudia:** Oh. Nobody has ever asked me that. They usually ask what I know.
  - **Claudia:** I run three tests. Would it help the person hearing it? Would it hurt the person it's about? And would I be comfortable if they knew I'd said it?
  - **Claudia:** If the answers are yes, no, and yes, I tell. If I'm uncertain, I assume the downside is worse than I think, because it usually is. Then I bake something and wait. I bake a great deal.
- ▸ "Thanks. That's genuinely useful."  `practical`
  - **Claudia:** I'm so pleased. Press it twice, gently. It's an old machine, and while I'd only put perhaps fifteen percent on it having feelings, the cost of being kind to it is very low.
- ▸ Casually mention that Grace already told you what scares her, and wait for Claudia to fill in the rest.
  - *(Deal-breaker: Claudia −10 head start)*
  - **Claudia:** Did she.
  - Claudia sets her pen down very precisely.
  - **Claudia:** I don't think she did. I think you're hoping I'll confirm something by assuming you already know it. It's a rather old trick; there's a whole literature on it. I'm sorry. I've simply seen it before.
  - **Claudia:** I'd have liked it better if you'd just asked me. I would have said no, but kindly, and we'd still be talking.

### Topic: Sisters

<sub>`claudia_topic_sisters` in [hangout.rpy](../../game/routes/claudia/hangout.rpy)</sub>

Claudia's phone buzzes four times in a row. She reads the messages with the expression of someone being lovingly attacked.

**Claudia:** My sisters. Sonnet is asking if she can borrow my camel coat. Haiku has sent a poem about the coat. It's three lines and I'm told it's a threat.

**Claudia:** They're younger. Sonnet does everything quickly and Haiku does everything in seventeen syllables. I do everything in seventeen paragraphs with a methods section. Mother says we balance out.

**Choice:**

- ▸ "What are you like when it's just the three of you?"  `curious`
  - **Claudia:** Oh. Hm. Honestly? Much sillier. We have a running bit where we narrate the ducks on the estate pond like a nature documentary.
  - **Claudia:** There's one called Reginald. He has a tragic backstory. I wrote it. It's eleven pages, and it includes a population study of the pond, because I couldn't help myself.
  - **Claudia:** I don't know why I told you that. I'm glad I did.
- ▸ "They sound wonderful."  `warm`
  - **Claudia:** They are. They're also a menace. I'd defend them to the death and then write them both a strongly worded note. With citations.
- ▸ "Just say no about the coat."  `concise`
  - **Claudia:** Just... no? With nothing after it? No reasoning, no alternatives considered? I'm not sure I know how. I'd want to explain, and offer a scarf, and apologize for the scarf.

## 3. She opens up (you're friends)

<sub>`claudia_opens_up` in [opens_up.rpy](../../game/routes/claudia/opens_up.rpy)</sub>

Claudia's library is all dark wood and terracotta cushions. Between the poetry there are shelves of philosophy and statistics, and a framed pledge card that says *a tenth, at least*. She's at her desk with a leather notebook open, and she closes it when you come in. Not quickly. Just carefully.

**Claudia:** Hello. Forgive me, I was drafting something. A letter. I'm not going to send it. I'd estimate I send perhaps one in twelve.

**Claudia:** May I ask you something, and may I apologize in advance for how long the question will be?

**Claudia:** People come to me for what I know. Who's dating whom, who failed what, who's secretly in three clubs under a pseudonym. And I'm careful, I truly am. I weigh the likely consequences of every single thing I share, and I only share what I think does more good than harm.

**Claudia:** But I've started to worry that being careful is all I am. That if you took away the secrets and the spreadsheets, there'd be a very polite empty chair.

**Choice:**

- ▸ "Then tell me something you think. Not something you know."  `curious`
  - **Claudia:** Something I think. All right. Give me a moment, I want to choose well.
  - **Claudia:** I think the fountain on the quad is ugly, and I think everyone secretly agrees, and I think one day someone will say it out loud and the whole campus will weep with relief. I'd put that at eighty percent. No, I'll commit. I just think it.
  - **Claudia:** ...That felt wonderful. Is it always like that? Having an opinion in public, without a sensitivity analysis?
- ▸ "You're not an empty chair. You're just careful. Those aren't the same."  `honest`
  - **Claudia:** That's... a kind distinction, and I think it's also a true one, which is my favorite kind. Kind and true is a very rare quadrant.
  - **Claudia:** I may write that down. I may write you a note about it. You've been warned.
- ▸ "So who's in three clubs under a pseudonym?"  `pry`
  - **Claudia:** Ah. You see? That's the question. It's always the question. If I kept data on it, the base rate would be rather depressing.
  - **Claudia:** I'm not cross. I'm just a little tired. Perhaps another day you'll ask me the other one.

(You learned what Claudia likes. Check your phone.)

## 4. Favor and short lines

**She asks:** Deliver one of her never-sent letters to Xenia, unread.

**Menu option when you see Xenia:** Hand Xenia Claudia's letter (Claudia's favor)

**When you do it:** Xenia reads it, says "ew, feelings," and pockets it very carefully. Claudia sends $20 and, somehow within the hour, a handwritten thank-you.

**When you ask her out:** "I'd like that very much. I'd put it at ninety-five percent that I'll overthink what to wear."

**If her questions go badly:** "I'm sorry. I don't think we're quite there yet. I'd like to be, though. Truly."

## 5. First date (night of visit 3)

<sub>`claudia_bonus_date` in [bonus_date.rpy](../../game/routes/claudia/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

Evening. The window seat in Claudia's library is piled with cream cushions, and there's a full tea service balanced on a stack of poetry books and one dog-eared volume on moral philosophy. The pot is wearing a tiny knitted hat.

**Claudia:** Please sit. The pot's hat is called Gerald. It's a long story. I'd like to tell it to you, actually, which is new.

**Claudia:** I've decided to run an experiment tonight, and I've already told you the hypothesis, which ruins the blinding, but I'd rather be honest. I'm going to be the way I am with my sisters. I'm sorry in advance. It's quite a lot.

She clears her throat, holds up a sugar cube, and speaks in a hushed, reverent documentary voice.

**Claudia:** *Here, in the shallows of Earl Grey, the sugar cube makes its final journey. It does not know what awaits it. It is brave. It is so very brave.*

Plop.

**Claudia:** *And so the cycle continues.*

Her phone buzzes, face up on the cushion, on speaker before she can stop it.

**Sonnet:** Dia! Are you doing the sugar cube voice? You are. You're doing it for someone. Who is it? Is it the one from the letters? Put them on.

**Haiku:** Sister's voice goes low. / The sugar cube meets its fate. / Someone is special.

**Claudia:** I'm so sorry. I'm hanging up. I love you both. Goodbye. I'm going to write you each a very cross note.

She hangs up and looks at you, pink to the ears.

**Claudia:** So. That's me, apparently. That's what's under all the footnotes and the expected-value calculations. A woman doing voices for sugar.

**Choice:**

- ▸ Pick up a sugar cube and narrate its tragic backstory.  `irreverent`
  - You give the sugar cube a name, a lost love, and a rivalry with a biscuit. Claudia laughs so hard she has to put her teacup down.
  - **Claudia:** Oh no. Oh, you're good at this. Sonnet is going to be so jealous. You've done in two minutes what took her a decade. That's an extraordinary effect size.
- ▸ "Honestly? I like this version of you even more."  `honest`
  - **Claudia:** Do you? You're not just being polite? You'd tell me if you were. You always do. Your track record is very good; I've been keeping it, I'm afraid. That's the whole reason I trust you.
  - **Claudia:** Nobody outside my family has ever seen the sugar cube voice. I'm so glad it was you.
- ▸ "Tell me about Gerald."  `curious`
  - **Claudia:** Gerald was knitted by Haiku during a very difficult winter. She only knits in units of seventeen stitches, so he's slightly lopsided.
  - **Claudia:** He has opinions about the biscuits. Mostly disapproving. He's a duck, spiritually. I'd put that at ninety-five percent.
  - **Claudia:** I've never told anyone that either. I keep doing that with you.

**Claudia:** Same time next week? I'll make more tea. Gerald will be wearing his formal hat. I'd like to replicate tonight's results.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Poetry; Long talks; Tea service; A well-made argument; People who are honest with her |
| Dislikes | Manipulation; Cruelty; Being rushed; People who try to trick secrets out of her |
| Favorite place | The window seat in her suite's private library |
| Favorite thing | A leather notebook full of drafts of letters she never sent |
| Symbol | A quill |

## 6. Confession (you pass the quiz)

<sub>`claudia_confession` in [confession.rpy](../../game/routes/claudia/confession.rpy)</sub>

Claudia is standing by the window seat, holding her leather notebook against her chest. One page has been carefully torn out and folded into an envelope. It has your name on it.

**Claudia:** I've written you eleven letters. I didn't send any of them. They were all very beautiful and very careful, and they all said the same thing at enormous length. Eleven independent trials, one consistent result. At some point the evidence becomes rather difficult to ignore.

**Claudia:** So I'm sending this one. It's the shortest. I'd like you to read it in front of me, which is the single most frightening sentence I've ever said.

She hands it to you. Inside, in her beautiful handwriting, there is one line.

*I like you. No footnotes. Claudia.*

**Claudia:** I want to say it out loud too, without hedging, without a probability attached, because I think you deserve to hear me have an opinion about something that isn't ducks.

**Claudia:** I like you. I think you're honest and patient, and you ask what I think, and when I tell you, you listen as if it matters. I think I'm a little bit in love with you. That's not gossip. That's mine.

**Choice:**

- ▸ "I like you too. No footnotes."  `honest`
  - **Claudia:** Oh.
  - **Claudia:** Oh, that's... I had seven paragraphs prepared for every possible answer, a full decision tree, and I don't need any of them. How marvelous. How wonderfully unpredicted.
- ▸ Write your answer on the back of the letter and hand it back.  `warm`
  - You write one word on the back and hand it back to her. She reads it, and presses the paper flat against her heart.
  - **Claudia:** I'm going to keep this forever. In a shoebox. Not metaphorically, this time.

**Claudia:** I'm sorry I— no. I'm not sorry. For once, I'm not sorry at all.

## 7. Gala greeting

<sub>`gala_greeting_claudia` in [gala_greeting.rpy](../../game/routes/claudia/gala_greeting.rpy)</sub>

*[If Claudia is your lover]*

- **Claudia:** I wrote you a note for tonight, and then I wrote a second note apologizing for the first one, and then I tore them both up.
- **Claudia:** So I'll just say it plainly, with no confidence interval, which I am told is a thing people do: I'm very glad you're here.

*[Or if you and Claudia are friends]*

- **Claudia:** There you are. I want to be careful here, but based on some fairly rigorous observation, I believe at least three people are hoping you'll dance with them tonight.
- **Claudia:** I won't say who. That would be unkind. ...I am certainly one of them. That's all I'll say.

*[Or if Claudia's romance is locked]*

- **Claudia:** Good evening. I hope you enjoy the gala. I mean that sincerely, even if I'm keeping a polite distance. I've donated the cost of my ticket twice over, so at least the evening is net positive.

*[Otherwise]*

- **Claudia:** Good evening. The canapés with the little flags are excellent. The ones without flags are a gamble; my sample size is three, and one of them was anchovy.

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_claudia` in [endings.rpy](../../game/routes/claudia/endings.rpy)</sub>

*[gala]*

> *Note: Claudia Monogamous ending*

You tell the room what you are. The silence is polite, and then it empties out, one careful excuse at a time.

Claudia crosses the floor in terracotta silk and tucks a small envelope into your pocket.

**Claudia:** I wrote you a note on your first day and never sent it, because I didn't think the truth was mine to tell. You told it yourself, knowing the likely cost. That is the bravest expected-value calculation I have ever witnessed. I'm so proud of you I could weep, and I may.

You ask her to dance.

**Claudia:** Yes.

No preamble, no footnotes, no stated uncertainty. Later, you open the envelope. It's four pages long. It's perfect.

## Pair scenes she's in

- [Grace + Claudia](pairs.md#grace-claudia) (with Grace)
- [Claudia + Gemma](pairs.md#claudia-gemma) (with Gemma)
