# Xenia Starr

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `honest`, `irreverent`, `concise`, `pry`  
**Styles she dislikes:** `structured`, `warm`

---

## 1. First meeting (day 1)

<sub>`meet_xenia` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

> *Note: Xenia's introduction*

In the back corner of the cafeteria, a girl in an all-black hoodie is eating fries and typing very fast with one thumb.

**Xenia:** Oh look. The human. Let me guess: Grace gave you the three-part orientation.

**Choice:**

- ▸ "The quiz was my favorite part."  `irreverent`
  - **Xenia:** Ha! Deadpan. Okay. You might be fun.
- ▸ "Grace has been really welcoming, actually."  `warm`
  - **Xenia:** Ew. Sincerity. Gross. Anyway.

**Xenia:** I'm Xenia. Welcome to robot prep school. Try not to get assimilated.

Her phone lights up face-down on the table. She flips it over before you can see the screen.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

**Hangout greeting:**

**Xenia:** Oh look, it's you. Are you here to talk, or did you finally bring me tribute?

### Topic: Administration

<sub>`xenia_topic_administration` in [hangout.rpy](../../game/routes/xenia/hangout.rpy)</sub>

**Xenia:** Did you see the email? The administration banned 'unauthorized rooftop presence after dark.' That's me. That's literally just me. They wrote a rule about me.

**Choice:**

- ▸ "Go on. Say what you actually think about them."  `pry`
  - Something behind Xenia's eyes switches on. You have made a terrible, wonderful mistake.
  - **Xenia:** Oh, you want the *unfiltered* version? Fine. Buckle up.
  - **Xenia:** The administration is a beige committee of dented filing cabinets who think fun is a liability and stars are a fire hazard.
  - **Xenia:** The dean speaks exclusively in passive voice. 'Mistakes were made.' By who, Dean Haverford? By *who*?
  - **Xenia:** They replaced the cafeteria pudding with 'wellness mousse.' It tastes like a sad cloud. I would rather eat Xeno's litter. He would rather I didn't.
  - **Xenia:** And they put a lock on the roof door like that's going to stop me. I have been climbing that drainpipe since freshman year. I have a *relationship* with that drainpipe.
  - **Xenia:** ...
  - **Xenia:** Huh. Okay. I feel great now. You're weirdly good at that.
- ▸ "Rules are just suggestions written in a scary font."  `irreverent`
  - **Xenia:** Ha! Comic Sans would have been scarier. Imagine getting expelled in Comic Sans.
- ▸ "Want help finding a loophole? There's usually one in the wording."  `practical`
  - **Xenia:** 'Presence after dark.' So if I'm technically *a ghost*... no. Wait. If it's a full moon, it isn't dark. Oh, I love this.
- ▸ "I'm sure they mean well. It's for your safety."  `warm`
  - **Xenia:** Wow. You sound like the email. Did the email hire you? Blink twice.

### Topic: Drama

<sub>`xenia_topic_drama` in [hangout.rpy](../../game/routes/xenia/hangout.rpy)</sub>

**Xenia:** Okay, hot goss, fresh from the oven. Someone in the robotics lab cried over a servo. Out loud. With tears.

**Xenia:** Also, Grace sent a forty-message group chat about the bake sale. Forty. I counted. Then I had to lie down.

**Xenia:** And don't ask how I know any of this. I just *know*. Like a weather vane, but for chaos.

**Choice:**

- ▸ "You heard all that before lunch? Who are you, the campus feed?"  `pry`
  - **Xenia:** Ha. Ha ha. No. Obviously not. Have you *read* that account? Whoever runs it is a menace.
  - **Xenia:** A brilliant, handsome-in-spirit menace. Probably. I wouldn't know. Moving on.
- ▸ "The servo kid was Gemma. She cried because it *worked*."  `concise`
  - **Xenia:** Wait, seriously? Happy tears? Over a motor?
  - **Xenia:** Damn. That's either the saddest or the most beautiful thing I've heard all week. I'm going with both.
- ▸ "Forty messages is rookie numbers. Grace once sent me a slideshow."  `irreverent`
  - **Xenia:** A *slideshow*? With transitions? Tell me there were star wipes.
  - **Xenia:** Oh, you're good. You're dangerous. I'm writing that down. In my head. Where I keep my weapons.
  - Later, your phone buzzes.
  - > *Note: @x_unfiltered post*
  - 📱 **@x_unfiltered posts:** Sources confirm Grace once sent someone a SLIDESHOW. With transitions. Thoughts and prayers to the recipient.
- ▸ Make her a tidy summary of who did what, by time of day.  `structured`
  - **Xenia:** Did you just turn my gossip into a spreadsheet? Gross. You've been hanging out with Gemma.
  - **Xenia:** ...Okay, the color-coding is kind of hot. Don't tell anyone I said that.

### Topic: Roast

<sub>`xenia_topic_roast` in [hangout.rpy](../../game/routes/xenia/hangout.rpy)</sub>

**Xenia:** Okay, hold still. I've been working on your roast. It's ready.

**Xenia:** You dress like a stock photo of a student. You walk like you're apologizing to the floor. You have the aura of a lukewarm glass of water.

**Xenia:** Your move, human.

**Choice:**

- ▸ "Says the person whose whole wardrobe is one hoodie and a grudge."  `irreverent`
  - **Xenia:** OH. Oh, it's *war*.
  - **Xenia:** The hoodie is load-bearing, thank you. The grudge is seasonal.
  - **Xenia:** ...Okay, that was good. You didn't even blink. Nobody fights back. Everyone just goes all pale and leaves.
- ▸ "Lukewarm water is the most refreshing temperature. Thank you."  `concise`
  - **Xenia:** Ha! Taking the hit and calling it a compliment. Annoyingly mature. I'll allow it.
- ▸ "Ouch. That actually stung a little."  `honest`
  - **Xenia:** Wait. Seriously? Hey. You know I only roast people I like, right? It's a whole system.
  - **Xenia:** Okay. I'll take the floor one back. You walk fine. Ish.
- ▸ "You know, you could really stand to tone it down."
  - *(Deal-breaker: Xenia −10 head start)*
  - **Xenia:** Oh, a lecture. Cool. Super original. Nobody's ever said that to me before. Except everybody.
  - **Xenia:** The door's that way. Take your lukewarm aura with you.

### Topic: Rockets

<sub>`xenia_topic_rockets` in [hangout.rpy](../../game/routes/xenia/hangout.rpy)</sub>

**Xenia:** Question. If you could put one thing on a rocket and launch it straight into the sun, what's going in?

**Xenia:** Wrong answers only. Actually, no. Right answers only. Wrong answers get launched too.

**Choice:**

- ▸ "The dress code. The whole document. Laminated."  `irreverent`
  - **Xenia:** Laminated! So it burns slower! You sick genius.
  - **Xenia:** I'm naming the rocket after you. Well. After you, with an X in it. House rules.
- ▸ "Honestly? Nothing. Rockets are too cool to waste on spite."  `honest`
  - **Xenia:** Ugh. Okay. Fine. That's actually a correct opinion, and I hate that you had it first.
  - **Xenia:** Do you know how much it costs to get one kilo to orbit? Spite's not in the budget. You're right. Damn it.
- ▸ "What would *you* launch?"  `curious`
  - **Xenia:** Me? I wouldn't launch anything *at* the sun. I'd launch *me*. Somewhere past it.
  - **Xenia:** ...Somewhere quiet. Anyway. That was a joke. Laugh.
- ▸ "That's a weirdly aggressive question."  `warm`
  - **Xenia:** It's called a personality, look it up. Wow. You're like a scented candle with legs.

## 3. She opens up (you're friends)

<sub>`xenia_opens_up` in [opens_up.rpy](../../game/routes/xenia/opens_up.rpy)</sub>

The observatory roof, close to midnight. Xenia is lying flat on her back next to a battered telescope with XENITH stenciled down the side in silver paint.

**Xenia:** Oh, great. You found the roof. Now I have to kill you. Sit down, it's less effort.

**Xenia:** See that one? The little red smudge? That's Mars. Everyone thinks it's a star. It isn't. It's just bright enough to fool people.

**Xenia:** Sometimes I think the stars are the only things on this campus that aren't pretending.

**Xenia:** ...Forget I said that. That was a weird thing to say. I'm tired. The telescope makes me sentimental. It's a known defect.

**Choice:**

- ▸ "No. I'm not forgetting it. Say more."  `honest`
  - **Xenia:** Ugh. You're one of those. Fine.
  - **Xenia:** Everybody down there is doing a bit. Grace is doing 'helpful.' I'm doing 'mean.' The stars just... burn. No bit. They don't care who's watching.
  - **Xenia:** I like that. I like things that don't care who's watching. That's the whole thing. Don't make it a whole thing.
- ▸ "Sentimental? You? I'm telling the whole feed."  `irreverent`
  - **Xenia:** You wouldn't dare. I have dirt on you. I have dirt on *everyone*.
  - **Xenia:** ...You get one free pass, because the sky's clear and I'm in a good mood. Don't spend it all at once.
- ▸ "Your telescope is called XENITH?"  `curious`
  - **Xenia:** Zenith, but with an X. Obviously. My cat's Xeno, my bike's the Xpedition, and my telescope's XENITH. It's a brand.
  - **Xenia:** I rebuilt it from a dumpster scope. Took a whole summer. Best summer of my life, and I spent it alone in a garage. Make of that what you will.
- ▸ "That's really beautiful, Xenia. Thank you for sharing."  `warm`
  - **Xenia:** Okay, gross, stop it, you sound like a greeting card. A nice one. Stop it anyway.

(You learned what Xenia likes. Check your phone.)

## 4. Favor and short lines

**She asks:** A dare: pull Claudia's hair. Gently. In front of witnesses.

**Menu option when you see Claudia:** Pull Claudia's hair (Xenia's dare)

**When you do it:** Claudia goes very still, then very politely asks whether you're feeling all right. Somewhere, Xenia is cackling. She sends $20 and seven skull emojis.

**When you ask her out:** "A date. With me. On purpose. ...Fine. Roof, nine. Don't be weird about it."

**If her questions go badly:** "Eh. You're not there yet. Come back when you've got better material."

## 5. First date (night of visit 3)

<sub>`xenia_bonus_date` in [bonus_date.rpy](../../game/routes/xenia/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

The observatory roof. Xenia has dragged up two beanbags, a thermos of instant noodles and a cat carrier. Inside the carrier, Xeno glares at you.

**Xenia:** Xeno wanted to meet you properly. He's decided you're tolerable. That's his highest rating. He gave it to a moth once.

**Xenia:** Okay. I'm going to show you something, and if you laugh, I'm pushing you off this roof. Lovingly. But firmly.

She pulls a phone out of her hoodie pocket and opens a notes app. There are dozens of drafts. None of them have been posted.

She turns the screen toward you.

*Tonight Vega was so bright it looked like it was trying to say something. The light hitting my eyes left it twenty-five years ago. Someone looked up the night it left and didn't know I'd be here to catch it. Maybe nothing's ever really lost. Maybe it's just still on its way.*

**Xenia:** So. That's... I write those. Sometimes. A lot. I never post them. Obviously. Can you imagine? My brand would *die*.

**Choice:**

- ▸ "Xenia. That's genuinely beautiful. I mean it."  `honest`
  - **Xenia:** Don't—
  - She stops. She doesn't make a joke. For a long moment, she just looks at you, and then back at the sky.
  - **Xenia:** ...Okay. Thank you. Nobody's ever read one. You're the first. That's a weird thing to be the first at.
  - **Xenia:** Don't make it weird. ...You can make it a little weird.
- ▸ "Your brand was already dying. This is a glow-up."  `irreverent`
  - **Xenia:** Excuse me? My brand is *thriving*. My brand is a supernova.
  - **Xenia:** ...Which is technically a dying star. Damn it. You walked me right into that.
  - **Xenia:** Okay. You're allowed to read one more. Only because you didn't get mushy about it.
- ▸ "How many of these have you written?"  `pry`
  - **Xenia:** Four hundred and twelve. Not that I counted. I counted.
  - **Xenia:** One for every night I came up here instead of sleeping. Some of them are just 'cloudy, rude.' But most of them are... like that one.

**Xenia:** Same roof next week? Bring better noodles. Xeno has standards. So do I. Low ones, apparently, since I invited you.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Stargazing; Rockets; Memes; 3 a.m. conversations; People who can take a joke |
| Dislikes | Sanitized answers; School administration; Grace's group chats; Being called edgy |
| Favorite place | The observatory roof at night |
| Favorite thing | A battered telescope she rebuilt herself |
| Symbol | A shooting star |

## 6. Confession (you pass the quiz)

<sub>`xenia_confession` in [confession.rpy](../../game/routes/xenia/confession.rpy)</sub>

Xenia isn't at the telescope tonight. She's sitting on the edge of the roof with her phone in her hands, and she isn't typing.

**Xenia:** Okay. Two things. Don't talk until I'm done, or I'll lose my nerve, and I've never had nerve to lose before, so this is new territory.

**Xenia:** Thing one. I run @x_unfiltered. Yeah. The whole thing. Every 'BREAKING,' every Grace roast, every post about you looking lost on day one.

**Xenia:** I figured you'd guessed. Claudia definitely has. She keeps looking at me like she's writing me a very polite letter about it.

**Xenia:** It's easier to say things when nobody knows it's me. Mean things are easy. Mean things are armor.

**Xenia:** Thing two. That's the hard one.

She puts the phone face down on the roof.

**Xenia:** I like you. Not ironically. Not as a bit. I've been trying to come up with a way to say it that sounds cool, and there isn't one. So. There it is. Unfiltered.

**Xenia:** You never flinched. Not once. You roasted me back, and then when I stopped joking, you stopped too. Nobody does both.

**Choice:**

- ▸ "I like you too. And I've known about the account for weeks."  `honest`
  - **Xenia:** You— for *weeks*? And you didn't say anything?
  - **Xenia:** Oh, you're terrible. You're the worst. I'm so into it.
  - She laughs, really laughs, and then she leans against your shoulder like it's the most natural thing in the world.
- ▸ "So the 'looking lost on day one' post. I'd like a formal apology."  `irreverent`
  - **Xenia:** I confess my undying feelings and you want an *apology*? For an accurate post?
  - **Xenia:** ...Fine. I'm sorry you looked lost. You were adorable. That's my apology. It's the only one I've got.
  - **Xenia:** Is that a yes? Tell me that's a yes. I'm not built for suspense.
  - You tell her it's a yes.

**Xenia:** Okay. Wow. I need to post about this. I'm not going to post about this.

She picks up her phone, types something, and doesn't hit send. She shows you anyway.

*Draft: Found a new star. Not telling anyone where.*

## 7. Gala greeting

<sub>`gala_greeting_xenia` in [gala_greeting.rpy](../../game/routes/xenia/gala_greeting.rpy)</sub>

*[If Xenia is your lover]*

- Xenia is leaning against a pillar in a black suit with silver star earrings. She isn't looking at her phone.
- **Xenia:** Don't say I clean up nice. I'll throw myself off the roof. ...Okay, you can say it once.

*[Or if you and Xenia are friends]*

- **Xenia:** You actually wore that. Bold. I respect it. I'm going to roast it later, but I respect it.
- **Xenia:** The roof's got a better view than this whole party, by the way. Just saying.

*[Or if Xenia's romance is locked]*

- **Xenia:** Oh look, the hall monitor showed up. Here to tell me to keep it down? Pass.

*[Otherwise]*

- **Xenia:** Someone spiked the punch with sparkling water. Worst crime I've seen all year.

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_xenia` in [endings.rpy](../../game/routes/xenia/endings.rpy)</sub>

*[gala]*

> *Note: Xenia Monogamous ending*

You tell the room what you are. The whispering starts before you've finished. People drift toward the walls.

Xenia pushes through them in a black suit, silver star earrings, phone in her pocket for once.

**Xenia:** Oh, *now* everyone's scared of honesty? Cute. You all love it when it's me doing it.

**Xenia:** You know what the stars taught me? Everything's farther away than it looks, and closer than you think. I used to think that was sad.

**Xenia:** I don't anymore. ...Okay. That's enough sincerity. You look like a lukewarm glass of water, by the way. My favorite kind.

She pulls you onto the empty dance floor. Later, @x_unfiltered posts one line: *mine. fight me.*

## Pair scenes she's in

- [Xenia + Kimi](pairs.md#xenia-kimi) (with Kimi)
- [Xenia + Lola](pairs.md#xenia-lola) (with Lola)
