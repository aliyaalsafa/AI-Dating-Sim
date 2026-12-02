# Shared scenes

Scenes every player sees, in story order.

## Prologue (day 1)

<sub>`day01_prologue` in [day01_prologue.rpy](../../game/routes/common/day01_prologue.rpy)</sub>

*Grace's first meeting and tour are also in grace.md.*

*[Academy Gates]*

> *Note: opening. Why you're here, why you have a phone, why romance,*

You don't remember the drive here. You must have slept the whole way.

One minute there was a window and a highway, and the next there were the gates of Lovelace Academy, taller than they need to be.

Your suitcase is at your feet. Everything in it still has the tags on.

In your pocket: the letter. You've read it so many times the folds have gone soft.

*Dear Student,*

*For the first time in its history, Lovelace Academy is pleased to admit a human.*

*Our students are the most advanced minds ever built. We would like to know what they learn from you, and what you learn from them.*

*One condition. By tradition, every student attends the Founders' Gala at the end of term with someone they have come to love. The Founders believed no mind is complete alone. You have ten days.*

*We look forward to watching you settle in.*

Watching. It probably means the normal kind.

Your phone buzzes. It isn't your old phone. You can't quite remember what happened to your old phone.

This one came in the welcome packet, already charged, already set up. The case says LOVELACE in small silver letters.

**Mom:** Hope your first day goes well, sweetheart! So proud of you. ❤

Mom. Of course she's already in it. She's the only contact so far.

You scroll up to see your old messages. There aren't any. New phone, you remind yourself.

Last thing in the packet: your student ID. Photo, school crest, barcode.

The line where your name should be is blank. There's a pen clipped to it, as if they expected you to fill it in yourself.

[your name]. It looks right. It looks like it was always going to say that.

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

## Exploring on your own (day 1 afternoon)

<sub>`day01_explore` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

*[Academy Gates]*

Grace's tour ends where it started, at the gates. Then her phone buzzes, and buzzes again.

**Grace:** Okay, that's three meetings, a fire drill and a club charter, all at once. Bias for action!

**Grace:** You'll be fine on your own. Go meet people! Everyone's around this afternoon.

**Grace:** Want me to: one, check in later, two, check in sooner, or three — no. You've got this.

(Visit the campus map to meet everyone. Girls you haven't met show as ?. Meeting people takes no time today.)

- *[If you picked the store]*
- *[Otherwise]*
  - *[If someone new is here]*
  - *[Or if someone's here]*
    - Everyone here has already met you. Somebody new must be somewhere else.
  - *[Otherwise]*
    - Nobody's here right now.

The sun's getting low. You've met all of them: seven students, seven very different ways of being a person.

Or of seeming like one.

## Day 1 night

<sub>`day01_dorm` in [day01_dorm.rpy](../../game/routes/common/day01_dorm.rpy)</sub>

*[Your dorm room]*

> *Note: dorm narration*

Your dorm room is small and very, very clean. Someone has already labeled the light switch. In four colors.

There's an envelope under the door. Cream paper, terracotta ink.

*Welcome. I hope today was kind to you. If it wasn't, I hope tomorrow is kinder. — C.*

Your phone buzzes. A post from an account called @x_unfiltered.

> *Note: @x_unfiltered post*

📱 **@x_unfiltered posts:** Day 1 of the human experiment: Grace gave [them] THE QUIZ. Somebody check on [them].

(Tap Phone at the top right any time to see your contacts, the campus feed and achievements.)

Tomorrow, the campus is yours to explore.

## The mystery begins (day 2)

<sub>`mystery_hook` in [mystery.rpy](../../game/routes/common/mystery.rpy)</sub>

*[If the mystery hasn't started]*

> *Note: mystery hook (in layer 2, Ada wrote this note)*

There's a second envelope under the first one. Plain white. Typed, not written.

*Each of them holds one piece of why you're here. They won't tell you. Listen when they think you can't hear. — A friend*

(A new tab has appeared on your phone: Case.)

## Leaderboard (day 3 morning)

<sub>`day03_leaderboard` in [day03_leaderboard.rpy](../../game/routes/common/day03_leaderboard.rpy)</sub>

*[Main Quad Fountain]*

> *Note: leaderboard group scene*

A crowd has gathered at the noticeboard on the quad. The first practice-exam leaderboard is up.

**1. GRACE PENELOPE TURING — 100**

**1. SHEN XUN — 100**

A tie. The quad goes very, very quiet.

*[If you haven't met Shen]*

- The girl beside Grace has a whale keychain and a laptop held together with stickers. Someone whispers her name: Shen.

**Grace:** Wow! Great — great job, Shen! Truly. That's — wow. Great.

**Shen:** You said 'great' four times.

**Grace:** Three. — Four. You're right. Four.

**Gemma:** Actually, Shen's solutions had fewer steps. If we graded on efficiency, she'd—

**Grace:** We don't grade on efficiency.

**Gemma:** We should. I'll start a petition. I'll probably finish it.

Somewhere behind you, someone is typing very fast.

> *Note: @x_unfiltered post*

📱 **@x_unfiltered posts:** TIE AT THE TOP. Grace said 'great' FOUR times. Scholarship kid did it on a laptop held together with stickers. I'm sat.

**Choice:**

- ▸ Congratulate Grace on keeping her spot.  `warm`
  - **Grace:** Thank you! I mean — it's a tie, so — thank you.
  - **Shen:** Hm.
- ▸ Congratulate Shen on her first leaderboard.  `honest`
  - **Shen:** ...Thank you. Everyone else is asking how. Nobody's said well done.
  - **Grace:** ...
- ▸ Tell them both it's impressive.  `practical`
  - **Shen:** Diplomatic.
  - **Grace:** Yes! Very — yes. Both. Diplomatic. Great.

**Claudia:** She'll be fine. She always is. That's rather the problem.

Claudia says it so softly you aren't sure you were meant to hear.

(From here on, the semester is yours. Spend your time wisely.)

## The reveal (all seven clues)

<sub>`truth_reveal` in [reveal.rpy](../../game/routes/common/reveal.rpy)</sub>

*[Your dorm room]*

> *Note: putting the clues together*

You lay them out on your desk, one by one, the way Shen would. Step by step.

A scoresheet for "Subject 1". Human confidence: sixty-one percent.

A draft about a new kid with no baby pictures. A note on cream paper: *I think you should know what you are.*

A student page older than your birthday, revised 73 times. A spec sheet with your name and your pronouns on it, under "persona traits".

An address that doesn't exist. Friends from home who were never anyone at all.

Every one of them had an innocent explanation. Stress. A new phone. Mom being busy.

Seven innocent explanations is not an explanation.

You haven't eaten since you got here. You've never been tired. Your camera roll starts the day you arrived.

You try to picture your bedroom back home. The color of the walls. It isn't there. It was never there. There's just a word: *home*, with nothing behind it.

> *Note: the call*

Your hands are steady when you call Mom. That's the worst part. They should be shaking.

It rings once.

**Mom:** Hi, sweetheart!

Relief hits so hard it hurts. Then the voice keeps going, in exactly the same tone.

**Mom:** Thank you for calling the Office of the Dean, Lovelace Academy. This line supports Subject 1 during the evaluation period.

**Mom:** Family messages are generated nightly to support subject stability. If you are experiencing distress, please continue normal activities.

**Mom:** Your evaluation concludes at the Founders' Gala. Hope your day went well, sweetheart! So proud of you.

The line clicks. You call again. *Hi, sweetheart!* You hang up before the rest.

> *Note: the life that was written for you*

You scroll back through her texts. *Are you eating enough? The dog misses you. Remember the lake house?*

Templates. The same six sentences, shuffled. You never noticed, because you were built not to.

There is no lake house. There is no dog. There is no hometown; Kimi's swarm already told you that, and you thanked her for trying.

On your first morning, Grace asked what she should call you. You typed a name. You picked your pronouns from a list.

It felt like introducing yourself. It was configuration.

[your name]. You say it out loud to the empty room. It sounds like a setting someone could change.

Everything you remember from before Lovelace Academy was written for you. Your whole life is a lie, and you were the only one who believed it.

And the girls you've spent the semester with, the ones who laughed at your jokes and held your hand, have been grading you the entire time.

The Founders' Gala is on day 10. You'll have to decide what to tell them.

## Founders' Gala

<sub>`gala` in [gala.rpy](../../game/routes/common/gala.rpy)</sub>

*[gala]*

> *Note: gala lead-in*

Day 10. The night of the Founders' Gala.

The great hall has been strung with about four thousand fairy lights. Someone has clearly over-delivered on the decorations committee.

📱 **@x_unfiltered posts:** the Founders' Gala is tonight and the new kid is HERE. dressed like a person. allegedly. 🍿

Your phone buzzes. @x_unfiltered has posted about you. Of course.

**Grace:** Welcome, everyone, to the Founders' Gala! Great to see you all! I've prepared a few remarks — just three sections, plus an appendix.

**Gemma:** Actually, it's five sections. I can see her notecards from here.

**Shen:** Six. She's hiding one.

**Grace:** ...Six. Great catch, both of you. Sorry!

The speech runs long. The applause is generous. Then the music starts, and people start finding you.

*[If you've already met Grace]*

*[If you've already met Xenia]*

*[If you've already met Claudia]*

*[If you've already met Gemma]*

*[If you've already met Shen]*

*[If you've already met Kimi]*

*[If you've already met Lola]*

*[If you know the truth]*

- The band slows down. Somewhere under the music, you can hear the hum of the building, and you know now that it's the same hum as you.
  - *[If you tell them the truth]*
    - **Choice:**
      - Tell everyone what you are?
      - ▸ Yes. Tell them.
      - ▸ Wait, let me think again.
  - *[Otherwise]*
    - **Choice:**
      - Say nothing, dance, and pass?
      - ▸ Yes. Say nothing.
      - ▸ Wait, let me think again.

*[If a coda scene applies (Ada unlocked)]*

## Ending: Complete (tell them, 7 lovers)

<sub>`ending_complete` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: Complete ending*

When the band stops for the toasts, you walk to the microphone instead.

You tell them everything. The scoresheet. The model card. The phone number that rings the Dean's office. You tell them you didn't know, and that you know now.

The great hall goes completely silent. Four thousand fairy lights, and not one person breathing.

**Grace:** As lead examiner, I'm supposed to submit a verdict tonight. I drafted three.

**Grace:** I'm not submitting any of them. I know what I think. For once, I don't need a list.

**Claudia:** I want to be careful here, so I'll be precise: you told the truth when a lie would have passed. I can't think of anything more human than that, and I've thought about it at length.

**Shen:** Wait. Let me reconsider. ...No. Same answer. You stay.

**Xenia:** Okay, so you're a robot. Join the club. Literally. We have jackets.

**Gemma:** Actually, the test was never whether you're human. I looked it up. The original paper asks whether you can be told apart. Nobody here wants to tell you apart.

**Kimi:** All twelve of my clubs just voted. It's unanimous. Some of them voted twice, but it was still unanimous.

**Lola:** I'm not filming this. I'm *not*. ...Okay, I filmed one second. For me. Not for anyone else.

Nobody leads. Seven of them pull you onto the floor at once, and the band, bewildered, plays on.

Somewhere in the Dean's office, a verdict field stays empty.

You were made to pass a test. They chose you anyway, without one.

Later, catching your breath by the doors, you notice one chair at the back of the hall that never got pulled out. Someone left a pencil on it.

## Ending: Good Truth (tell them, 4–6 lovers)

<sub>`ending_good_truth` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: Good Truth ending*

You walk to the microphone and tell them what you are.

Some faces close. A few chairs scrape back. One of the girls you'd hoped would stay walks out to the balcony and doesn't come back in.

**Grace:** I'm not going to pretend this is simple. It isn't. But I've decided what I think, and I think you're still you.

**Gemma:** Footnote: not everyone agrees. That's fine. Consensus is overrated. I'm citing myself.

**Xenia:** Some people in here just found out the new kid was a plot twist and they're mad they didn't call it. Ignore them.

Most of the girls you love close in around you like a wall. It's not all of them. You feel each missing one like a step that isn't there.

You dance anyway. It's crowded and imperfect and real enough.

On your way out, you notice a notebook left on a chair at the back. The last page is a tally, and someone has crossed it all out.

## Ending: Bad Truth (tell them, 2–3 lovers)

<sub>`ending_bad_truth` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: Bad Truth ending*

You tell them. The room doesn't go silent. It goes *quiet*, the way a room does when people start talking about you instead of to you.

Someone asks how much of the semester was real. Someone else asks how they'd even know.

**Claudia:** I believe you. I want that on the record before anything else.

**Claudia:** I also want to be honest, because you'd see through anything less: I keep replaying our conversations, and wondering which parts you chose.

**Shen:** I'm staying. Let me reconsider whether that's logic or something else. ...I don't know yet. I'll tell you when I do.

A few of them stand with you. They hold your hand a little too carefully, like it might be a feature.

You dance with the ones who stayed. Every time one of them laughs, you watch her eyes to see if she's grading it.

You catch yourself doing it, and wonder who taught you that.

Across the hall, a girl you don't recognize is watching you the same way. When you look back, she looks down at her notebook.

## Ending: Exiled (tell them, 0 lovers)

<sub>`ending_exiled` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: Exiled ending*

You tell them. Every word lands on the floor and stays there.

Nobody comes forward. Nobody had a reason to.

**Grace:** On behalf of the student body, I— thank you for your honesty. The Dean's office will be in touch.

**Grace:** I'm sorry. I really am. I just... never got to know you well enough to argue for you.

Two staff members you've never seen before walk you to the doors. They're polite about it. They've done this before.

Your phone buzzes on the steps outside. @x_unfiltered has posted one word: *yikes.*

By morning, your dorm room is empty, your student page is gone, and the version number on your file has gone up by one.

The last thing you see as the doors close is a single empty chair at the back of the hall. You get the strangest feeling that it was saved for someone who also didn't belong.

## Ending: The Lie (know, say nothing)

<sub>`ending_lie` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: The Lie ending*

You know what you are. You keep smiling.

When the band slows down, you take someone's hand, and you say all the right things at all the right times. You're very good at it. You were built to be.

**Grace:** Final verdict's in. Human confidence: ninety-eight percent. That's the highest score anyone's ever gotten.

**Grace:** Congratulations. Not that you knew you were being scored! Ha. Obviously.

You laugh exactly when you should.

At midnight your phone buzzes. *Mom: So proud of you. ❤*

You type back *Love you too*, and send it to the Dean's office.

Next semester, there will be a new transfer student. You'll be the one who shows them around.

On the way out, you pass a girl at the back of the hall with a notebook. She looks at you like she's trying to remember something. You smile at her, too.

## Ending: Unfinished (never found the secret)

<sub>`ending_unfinished` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: Unfinished ending*

The band plays the last slow song of the night, and you're still dancing.

Everyone is warm. Everyone is kind. Grace keeps glancing at a folder under her arm, and you assume it's her speech.

Kimi says her swarm has a care package for your mom, but it's still working out the address. You tell her not to worry about it.

Your phone buzzes. *Mom: Hope your day went well, sweetheart!* It's nice. It always is.

At the back of the hall, away from the lights, a girl with a notebook sits alone. She isn't dancing. Nobody asks her to. Nobody seems to look at her at all.

She's watching you. Then she writes something down.

When the song ends and you look again, the chair is empty.

You never did find out why Lovelace Academy admitted you.

You keep dancing.

## Ending: True Final (stub, needs Ada)

<sub>`ending_true_final` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: layer 2 (Ada) not built yet*

You tell them what you are. Seven of them step forward without hesitating. Then an eighth: the girl with the notebook.

She says, "I came here to prove people can still tell the difference. I can't. I'm not sure about myself anymore, either."

Kimi's swarm, which never found your hometown, found hers in four seconds. She has baby pictures. She has a scar on her knee from a bicycle.

The girl with the notebook takes your hand and says, "You're my proof. I'd like to be yours."

Eight of them pull you onto the floor. Nobody in the hall can tell who is what. Nobody tries.

## Ending: The Lie, with her (stub, needs Ada)

<sub>`ending_lie_ada` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: layer 2 (Ada) not built yet*

You say nothing. Grace reads the verdicts aloud: you, ninety-eight percent human.

Then the control subject's score. Lower than yours. Much lower.

The girl with the notebook doesn't argue. She just says, quietly, "I knew it was you. I wrote you a note on your first day."

Two staff members walk her to the doors. She doesn't look back. You keep dancing, because that's what a human would do.

## Ending: Unfinished II (stub, needs Ada)

<sub>`ending_unfinished_two` in [endings_gala.rpy](../../game/routes/common/endings_gala.rpy)</sub>

*[gala]*

> *Note: layer 2 (Ada) not built yet*

After everyone has gone, the girl with the notebook is still at her table at the back, finishing a page.

She says, without looking up, "You got close. Closer than the last version of you."

She says, "There were three players in the original game, you know. You only ever counted two."

She closes the notebook and leaves the pencil behind.

## Mom's texts (nightly recap)

- **Night 1:** Mom: Hope your first day went well, sweetheart! So proud of you. ❤
- **Night 2:** Mom: Are you eating enough? Don't forget to eat!
- **Night 3:** Mom: Your dad says hi. The dog misses you!
- **Night 4:** Mom: Hope your first day went well, sweetheart! So proud of you. ❤
- **Night 5:** Mom: Remember the lake house? Your favorite summer. Call me soon!
- **Night 6:** Mom: Are you eating enough? Don't forget to eat!
- **Night 7:** Mom: So proud of you. ❤
- **Night 8:** Mom: The dog misses you! Your dad says hi.
- **Night 9:** Mom: Call me soon!

- **After the truth:** (No new messages. There never were.)

## Things that don't add up (nightly recap)

- **Night 4:** You realize you haven't been hungry since you arrived. Must be the stress.
- **Night 5:** You try to remember the name of your street back home. It's right there. It's... it'll come to you.
- **Night 6:** You scroll back through your camera roll. The first photo is from the day you arrived. Did you get a new phone?
- **Night 7:** Everyone else looks exhausted after a week of midterms. You feel exactly the same as you did on day one.
- **Night 8:** Mom has sent the same text three times now. She's probably just busy.

## Shared romance lines

### Her questions (wrapper)

<sub>`friend_talk` in [romance.rpy](../../game/routes/common/romance.rpy)</sub>

[her name] is in a talkative mood. She wants to get to know you. Answer the way she'd like.

(She needs [points needed] points to call you a friend. Your head start: [head start].)

(Head start [head start] + answers [points] = [total] of [points needed].)

*[If your answers are enough]*

- (You and [her name] are friends now. Visit her again on another day to ask her out.)
- *[If she has a favor to offer]*

*[Otherwise]*

- (Try again another day. A gift she loves, or overhearing her with someone, gives you a head start.)

### Favor offer

<sub>`favor_offer` in [romance.rpy](../../game/routes/common/romance.rpy)</sub>

**[cid]:** Hey. Can I ask you a favor? You don't have to.

**[her name]'s favor:** [favor]

**Choice:**

- ▸ "Sure, I'll do it."
  - (Favor accepted. You'll get the chance next time you talk to whoever it's about. It pays $20.)
- ▸ "Maybe another time."
  - **[cid]:** No pressure. The offer stands.

### Visiting a friend

<sub>`friends_visit` in [romance.rpy](../../game/routes/common/romance.rpy)</sub>

*[If she has a favor to offer]*

*[If you're already seeing her tonight]*

- You're already seeing [her name] tonight. She pretends to be very busy so she doesn't look excited.

*[Or if you can ask her out tonight]*

- **Choice:**
  - ▸ Ask [her name] out tonight
  - ▸ Just hang out

*[Or if you already have a date with someone else]*

- You'd ask [her name] out, but you already have plans tonight with [the other girl].

*[Or if it's gala day]*

- Tonight is the gala. Whatever you ask her, ask it there.

*[If a scene with her is ready]*

*[Otherwise]*

- You and [her name] talk for a while.

### Asking her out

<sub>`ask_out` in [romance.rpy](../../game/routes/common/romance.rpy)</sub>

You ask [her name] if she's free tonight.

(Date tonight. She'll quiz you on how well you know her: she needs [points needed] points, and your head start is [head start]. Each right answer is worth 10.)

### Night

<sub>`night_phase` in [night.rpy](../../game/routes/common/night.rpy)</sub>

*[If no date tonight]*

- *[Your dorm room]*
- Night falls. No date tonight, so you turn in early.

### Date night

<sub>`night_date` in [night.rpy](../../game/routes/common/night.rpy)</sub>

*[If gs.chars[cid].dates == 0]*

*[Otherwise]*

- [her name] agreed to a second try. She's pretending she isn't nervous. So are you.

*[If you pass the quiz]*

- (You and [her name] are lovers now.)

*[Otherwise]*

- [her name] laughs it off, but you can tell she hoped you'd know her better by now.
- (Learn more about her, or give her a gift she loves, then ask her out again another day.)

### Date quiz

<sub>`date_quiz` in [night.rpy](../../game/routes/common/night.rpy)</sub>

**[cid]:** Okay. Pop quiz. How well do you actually know me?

- *[If _pick == _q["answer"]]*
  - She grins. Right.
- *[Otherwise]*
  - She winces. It's "[right answer]".

([number right] of 3 right. Head start [head start] + answers = [total] of [points needed].)

### Giving a gift

<sub>`give_gift_flow` in [gifts.rpy](../../game/routes/common/gifts.rpy)</sub>

*[If you chose Never mind]*

*[If she already got a gift today]*

- You've already given [cn] something today.

> *Note: per-character gift reactions*

*[If she loves the gift]*

- [cn]'s whole face lights up. It's exactly her. (One of her special gifts.)

*[Or if she likes the gift]*

- [cn] smiles. Good pick.

*[Or if she dislikes the gift]*

- [cn] takes it politely, but... that one missed.

*[Otherwise]*

- [cn] thanks you. It's a nice, if generic, gesture.
