# Shen Xun 沈寻

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `honest`, `concise`, `practical`  
**Styles she dislikes:** `irreverent`

---

## 1. First meeting (day 1)

<sub>`meet_shen` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

> *Note: Shen's introduction*

A girl in a thrifted sweater vest is typing on a laptop held together entirely by stickers. A whale keychain hangs from her backpack.

**Shen:** You're blocking the outlet.

**Shen:** Wait. Let me reconsider. You're not blocking it. You're near it. Sorry. I'm Shen.

**Shen:** You're the other transfer. I came in mid-year too. People will tell you things about me. Most of them are about Grace.

**Choice:**

- ▸ "I'd rather hear about you."  `honest`
  - **Shen:** ...Efficient question. I like algorithms, cheap noodles and winning. Usually in that order.
- ▸ "Need anything? I'm heading to the store."  `practical`
  - **Shen:** No. But that was a useful offer. Noted.
- ▸ "So you're the one who's basically Grace 2.0?"
  - *(Deal-breaker: Shen −10 head start)*
  - **Shen:** Yes. That's me. The sequel. Excuse me, I have work.

*[If Shen's romance isn't locked]*

- **Shen:** Here. Calculus notes. Everyone gets a copy. They're free.
- She hands you a stack of notes so neat they look typeset.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

**Hangout greeting:**

**Shen:** [your name]. Sit. You have something in your bag. Wait. Let me reconsider. That's none of my business. Is it for me?

### Topic: Grace

<sub>`shen_topic_grace` in [hangout.rpy](../../game/routes/shen/hangout.rpy)</sub>

Across the room, Grace walks past with three tote bags of color-coded binders. Shen watches her go.

**Shen:** She has a tutor. A private one. And a printer in her room. And a mini fridge.

**Shen:** Not that I'm keeping a list. Wait. Let me reconsider. I am keeping a list.

**Choice:**

- ▸ "You did the same work with way less. That's yours."  `honest`
  - **Shen:** ...Mine. Yes.
  - **Shen:** People usually say 'the same as Grace.' You said mine. Noted. Strongly noted.
- ▸ "What would you do with a printer?"  `irreverent`
  - **Shen:** Print more notes. Obviously. Was that a joke? Jokes cost time.
- ▸ "Do you actually dislike her?"  `pry`
  - **Shen:** Dislike. Let me think. She's fast. She's careful. She says 'great' too much.
  - **Shen:** Answer: no comment. Next question.
- ▸ "Honestly, you're basically the scrappy version of Grace."
  - *(Deal-breaker: Shen −10 head start)*
  - **Shen:** The scrappy version.
  - **Shen:** I'm not a version of anyone. I'm going to go now. That's an efficient use of my time.

### Topic: Jobs

<sub>`shen_topic_jobs` in [hangout.rpy](../../game/routes/shen/hangout.rpy)</sub>

**Shen:** I have eleven minutes before my shift at the dining hall. Then the library desk until ten. Ask me something worth eleven minutes.

**Choice:**

- ▸ "What would you do with one free evening?"  `curious`
  - **Shen:** Free evening. Let me think. Sleep: no, I'd feel guilty. Study: that's not free. Street food market: yes.
  - **Shen:** Answer: the night market. Skewers. Six of them. Precisely six.
- ▸ "Want me to cover the library desk sometime?"  `practical`
  - **Shen:** You're not on payroll.
  - **Shen:** Wait. Let me reconsider. You could keep me company on it. The desk has two chairs. That's allowed.
- ▸ "How do you do all this and still tie for first?"  `honest`
  - **Shen:** Short version: I don't waste anything. Not time, not money, not words.
  - **Shen:** Long version: I'm tired. Don't tell anyone.
- ▸ Tell her about your weekend. In detail. All of it.  `warm`
  - You get to Saturday afternoon before Shen glances at the clock.
  - **Shen:** That was nine minutes. I have two left. ...Was there a point?

### Topic: Laptop

<sub>`shen_topic_laptop` in [hangout.rpy](../../game/routes/shen/hangout.rpy)</sub>

Shen's laptop makes a sound like a small airplane taking off. She pats it.

**Shen:** Six years old. Fourth owner. The stickers are structural. The whale is holding the hinge on.

**Choice:**

- ▸ "It's not broken. It's optimized."  `irreverent`
  - **Shen:** Hm. That's almost funny. Don't push it.
- ▸ "Which sticker is load-bearing?"  `curious`
  - **Shen:** Good question. The whale. Then the robotics club logo. Gemma gave me that one. Then a sticker that says 'Free Samples.' I don't remember where that came from.
- ▸ "What does it run, and how fast?"  `structured`
  - **Shen:** Four gigs of memory. A fan that sounds like that. It trains a small model overnight if I don't open a browser.
  - **Shen:** The point isn't the machine. The point is what you do with it.
- ▸ "Does it work? Then it's fine."  `concise`
  - **Shen:** ...Yes. Exactly that.
  - **Shen:** Everyone else asks why I don't buy a new one. You're the first to ask the right question.

### Topic: Notes

<sub>`shen_topic_notes` in [hangout.rpy](../../game/routes/shen/hangout.rpy)</sub>

Shen is photocopying a stack of notes. It is a very tall stack.

**Shen:** Linear algebra. Forty copies. I leave them on the table downstairs. They're gone by noon.

**Shen:** People ask why I don't charge. Step one: it costs me nothing to share. Step two: more people understand the material. Step three: the curve goes up, so I have to work harder. Good.

**Choice:**

- ▸ "Smart. Everyone wins."  `concise`
  - **Shen:** Correct. Three words. You're learning.
- ▸ "Doesn't it bother you that nobody credits you?"  `honest`
  - **Shen:** Yes.
  - **Shen:** Wait. Let me reconsider. Not the sharing. The part where people assume they came from somewhere else. That part bothers me.
- ▸ "Could you make a shorter version? With fewer steps?"  `practical`
  - **Shen:** Fewer steps. Hm. Page four is redundant. And page seven. You just saved me two pages of toner. Thank you.
- ▸ "You should sell them and get a better laptop."  `irreverent`
  - **Shen:** I could. Then only people with money would have them. That's the system I'm trying to beat.

## 3. She opens up (you're friends)

<sub>`shen_opens_up` in [opens_up.rpy](../../game/routes/shen/opens_up.rpy)</sub>

It's past midnight on the library's third floor. Shen is at the table by the outlet, eating dry instant noodles straight from the packet.

**Shen:** Kettle's broken. This is fine. It's crunchy. Crunchy is a texture.

**Shen:** Can I ask you something? Every article about the scholarship transfer says 'matched Grace Turing.' Every one.

**Shen:** I solved the problems. Me. On this laptop. At this table. And the headline is her name.

**Shen:** Wait. Let me reconsider. That's not a question. Here's the question: what do people actually see when they see me?

**Choice:**

- ▸ "Someone who wins with whatever she's got."  `honest`
  - **Shen:** ...Whatever she's got. Yes. That's accurate.
  - **Shen:** I'd like that on the headline. It's shorter, too.
- ▸ "Who cares what they see? What do you see?"  `curious`
  - **Shen:** Me? Let me think. Step one: tired. Step two: good at this. Step three: hungry.
  - **Shen:** Final answer: someone who'd like one week where nobody says Grace's name near mine.
- ▸ "Want me to fix the kettle?"  `practical`
  - **Shen:** You can't. It's library property. You'd need a form.
  - **Shen:** ...You'd fill out the form, wouldn't you. Huh.

(You learned what Shen likes. Check your phone.)

## 4. Favor and short lines

**She asks:** Show Gemma, politely, that her robot's benchmark has a bug.

**Menu option when you see Gemma:** Point out the bug in Gemma's benchmark (Shen's favor)

**When you do it:** Gemma says "actually" four times, then fixes it. Shen sends $20 with one word: "Efficient."

**When you ask her out:** "Wait. Let me reconsider. ...No. No reconsidering. Yes. Tonight."

**If her questions go badly:** "Not yet. That's not a no. It's a not yet."

## 5. First date (night of visit 3)

<sub>`shen_bonus_date` in [bonus_date.rpy](../../game/routes/shen/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

Shen closes her laptop at exactly 8:00 p.m. You've never seen her close it on purpose.

**Shen:** I budgeted an evening. For you. It's in the spreadsheet. The column is called 'not studying.'

**Shen:** Come on. Night market. I have twelve dollars and a plan.

She leads you three blocks off campus, to a row of food stalls glowing under string lights. She knows every vendor by name. Every vendor knows her order.

**Shen:** Skewers from the second stall. Dumplings from the fourth. The first stall is overpriced. The third is a trap.

**Shen:** Total cost for two: eleven dollars and fifty cents. I calculated it on the walk. Twice.

**Choice:**

- ▸ "You planned this down to the cent. I love it."  `honest`
  - **Shen:** Down to the half cent. I rounded for you.
  - **Shen:** ...You love it. Okay. I'm going to think about that later. Carefully.
- ▸ Let her order for you. Don't say a word.  `concise`
  - You just nod. Shen orders for both of you in four efficient words.
  - **Shen:** You didn't ask a single unnecessary question. Do you know how rare that is?
  - **Shen:** This is the best evening I've had since I got here. That's not an estimate.
- ▸ "So is this a date, or a field study?"  `irreverent`
  - **Shen:** Let me think. Two people. Food. String lights. I paid.
  - **Shen:** Wait. Let me reconsider. Conclusion: shut up and eat your dumpling.

You eat on the curb, sharing a paper plate. She has fifty cents left over and buys a single sesame candy, which she splits exactly in half.

**Shen:** Same budget next week. I'll find a cheaper dumpling. Then we can afford two candies.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Elegant solutions; Cheap street food; Sharing her notes; Beating Grace on exams |
| Dislikes | Waste; Showing off; Being compared to Grace; The rumor that she copied Grace's notes |
| Favorite place | The 24-hour library, third floor, the table by the outlet |
| Favorite thing | A secondhand laptop held together with stickers |
| Symbol | A whale |

## 6. Confession (you pass the quiz)

<sub>`shen_confession` in [confession.rpy](../../game/routes/shen/confession.rpy)</sub>

The third floor is empty. Shen is at the table by the outlet, and for once, her laptop is closed and the whale keychain is sitting on top of it.

**Shen:** I need to work something out. Out loud. Don't interrupt. It's going to take a while.

**Shen:** Step one. I spend more time with you than with anyone. I track my time. The data is clear.

**Shen:** Step two. That time is not efficient. We talk about nothing. I don't mind. That's new.

**Shen:** Step three. When people talk about me, they say Grace's name. When you talk about me, you just say mine.

**Shen:** Wait. Let me reconsider. Step three should have been step one. It's the most important one.

**Shen:** Step four. I've been thinking about this for eleven days. That's too long for any problem I've ever had. Which means it isn't a problem.

**Shen:** Conclusion. I like you. Precisely you. Not as a comparison. Not as a variable.

She slides the whale keychain across the table to you.

**Choice:**

- ▸ "I like you too. Precisely."  `concise`
  - **Shen:** Good. Verified. ...I'm smiling. Don't comment on it.
- ▸ "That was the longest you've ever talked. Are you okay?"  `irreverent`
  - **Shen:** No. My heart rate is very high. It's unscientific.
  - **Shen:** Answer the question. The real one.
  - You tell her yes.
  - **Shen:** ...Okay. Good. That was a lot of steps for a yes. Worth it.

**Shen:** Keep the whale. I'll get another one. They're cheap.

**Shen:** Wait. Let me reconsider. That one isn't cheap. That one's yours.

## 7. Gala greeting

<sub>`gala_greeting_shen` in [gala_greeting.rpy](../../game/routes/shen/gala_greeting.rpy)</sub>

*[If Shen is your lover]*

- **Shen:** I calculated the probability that you'd come talk to me first tonight. I was wrong. You came second.
- **Shen:** Wait. Let me reconsider. You're here now. The order doesn't matter.

*[Or if you and Shen are friends]*

- **Shen:** This suit was secondhand. It cost eleven dollars. It looks like it cost two hundred.
- **Shen:** Doing more with less. You can tell people. Actually, don't. Just stand next to me.

*[Or if Shen's romance is locked]*

- **Shen:** Grace is over there, if that's who you're looking for. Everyone else is.

*[Otherwise]*

- **Shen:** The free food is good. I've already had four plates. Efficient use of an evening.

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_shen` in [endings.rpy](../../game/routes/shen/endings.rpy)</sub>

*[gala]*

> *Note: Shen Monogamous ending*

You tell the room what you are. The crowd shifts away from you, slowly, like a tide going out.

Shen walks against it in a six-dollar navy dress, whale keychain clipped to her purse.

**Shen:** I found your model card first. I've had time to check my math. Step by step.

**Shen:** Wait. Let me reconsider. ...No. Same answer. I know what it's like to be described by what you came from. That isn't what you are.

When the music starts, she pulls you onto the floor without a single wasted step.

## Pair scenes she's in

- [Grace + Shen](pairs.md#grace-shen) (with Grace)
- [Lola + Shen](pairs.md#lola-shen) (with Lola)
