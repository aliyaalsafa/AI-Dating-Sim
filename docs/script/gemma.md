# Gemma Paige Rank

Every line here is placeholder for you to rewrite. Choices show the answer style in `code`; in her questions, styles she likes score points.

**Answer styles she likes:** `structured`, `curious`, `warm`  
**Styles she dislikes:** none

---

## 1. First meeting (day 1)

<sub>`meet_gemma` in [meet.rpy](../../game/routes/common/meet.rpy)</sub>

> *Note: Gemma's introduction*

The robotics lab smells like solder. A girl with four colored hair clips is labeling a drawer of screws in red, yellow, green and blue.

**Gemma:** Oh! You're the human! Hi! I'm Gemma. Your wiki page is a stub. Can I take your photo? For the page. For science.

Her phone camera is already out. It may have been out the entire time.

**Gemma:** Grace told you the cafeteria serves fourteen hundred meals a day, didn't she. Actually, it's eleven hundred and sixty. I wrote the wiki.

**Choice:**

- ▸ "How many photos of me is that?"  `curious`
  - **Gemma:** Fourteen. Wait, fifteen. I'm making a timelapse of your first day. It's going to be great. I'll probably finish it.
- ▸ "Sure. Get my good side."  `warm`
  - **Gemma:** Both sides are statistically fine. That's a compliment. Source: me.

## 2. Her questions (visit 2) and hangouts

*On visit 2 she asks three of these in a row; after that, a hangout plays one at a time, rotating.*

**Hangout greeting:**

**Gemma:** Oh! [your name]! Hold still, the lighting's good. Okay. Hi. What's up?

### Topic: Freshman

<sub>`gemma_topic_freshman` in [hangout.rpy](../../game/routes/gemma/hangout.rpy)</sub>

**Gemma:** Shen and I recalibrated the arm this morning. She didn't say a single word for two hours. It was perfect. Best lab session of the semester.

**Gemma:** Freshman year I had a lab partner who wanted to talk about weekends. I didn't know what to say. I still don't, really.

**Choice:**

- ▸ "What were you like freshman year?"  `curious`
  - **Gemma:** Louder. Wronger. I said a lot of things very confidently. Some of them were true!
  - **Gemma:** I'm better now. I check things first. Mostly. Let me look that up.
- ▸ "I don't do small talk either. Want to just work?"  `practical`
  - **Gemma:** Oh thank goodness. Yes. Hand me the hex key. The blue one.
  - You work in comfortable silence. It's nice. She seems to think so too.
- ▸ "Weren't you called 'Bard' back then?"
  - *(Deal-breaker: Gemma −10 head start)*
  - **Gemma:** ...Where did you hear that?
  - **Gemma:** Actually, don't tell me. I don't want to know. I've been trying very hard for a year to not be that person.
  - She picks her phone up and very deliberately doesn't take your picture.

### Topic: Labels

<sub>`gemma_topic_labels` in [hangout.rpy](../../game/routes/gemma/hangout.rpy)</sub>

Gemma's label maker clicks like a tiny typewriter. Every drawer in the lab has a label. Some labels have labels.

**Gemma:** Red is dangerous, yellow is fragile, green is safe, blue is mine. Hold out your hand.

She sticks a label on your sleeve. It says *BLUE.*

**Choice:**

- ▸ "Teach me the system. All of it."  `structured`
  - **Gemma:** All of it? Okay, sit down, this takes forty minutes. Thirty-five if you don't ask about the purple exception.
  - **Gemma:** There's no purple exception. Actually, there is. We'll get there.
- ▸ "I'm keeping this label forever."  `warm`
  - **Gemma:** You— really? It's just tape. With letters on it.
  - She takes a photo of the label on your sleeve. For the wiki. For science. Probably.
- ▸ "Why blue for you?"  `concise`
  - **Gemma:** Blue's the last color. In my system. It's for things I'm keeping. Most things don't make it to blue.

### Topic: New project

<sub>`gemma_topic_new_project` in [hangout.rpy](../../game/routes/gemma/hangout.rpy)</sub>

**Gemma:** Okay, okay, okay. New project. A robot that waters the plants in the lab. It reads soil moisture, it texts the plant's owner, it has a little face.

**Gemma:** Actually, the lab only has one plant. And it's plastic. But the *principle* is sound.

**Choice:**

- ▸ "How does it read the moisture? Show me the sensor."  `curious`
  - **Gemma:** You want to see the sensor? Nobody wants to see the sensor!
  - She shows you the sensor. Then the wiring diagram. Then a second wiring diagram that contradicts the first one, which she defends with total confidence.
  - **Gemma:** Both are correct. Depending on the day.
- ▸ "Cool. What are the milestones?"  `structured`
  - **Gemma:** Milestones! Yes. Red for hardware, yellow for software, green for testing, blue for... finishing.
  - **Gemma:** Blue's always empty. I don't know why. It's a very nice blue.
- ▸ "Didn't you start a different robot last week?"  `pry`
  - **Gemma:** That one's... resting. On the shelf. It's fine. Let me look that up — no, I know. It's fine.

### Topic: Wiki

<sub>`gemma_topic_wiki` in [hangout.rpy](../../game/routes/gemma/hangout.rpy)</sub>

**Gemma:** So I just fixed Grace's wiki page again. She said the library has four floors. It has three and a mezzanine. Source: the building.

**Gemma:** I put the citation in. Footnote forty-one. She's going to love it. Actually, she's going to say she loves it, which is different.

**Choice:**

- ▸ "Why do you care so much about getting it right?"  `curious`
  - **Gemma:** Because if it's written down, it should be true. Otherwise what's the point of writing it down?
  - **Gemma:** ...Also I hate being wrong in public. Footnote forty-two.
- ▸ "You could just tell her in person."  `honest`
  - **Gemma:** In person? With my face? Huh. That's... an interface I haven't tested much.
- ▸ "Who reads the campus wiki, anyway?"  `irreverent`
  - **Gemma:** Eleven hundred people a week. Actually, eleven hundred and four. I check. Every day.
  - **Gemma:** Oh. You were dismissing it. Okay. Noted.

## 3. She opens up (you're friends)

<sub>`gemma_opens_up` in [opens_up.rpy](../../game/routes/gemma/opens_up.rpy)</sub>

There's a shelf at the back of the robotics lab you've never noticed. It's full of half-built gadgets, each one with a neat little label and a date.

*Desk Drone, three weeks.* *Smart Mug, eleven days.* *Friend-Finder App, discontinued.*

**Gemma:** Oh. You found the shelf. I call it the archive. Actually, I call it the graveyard. Actually, I don't call it anything, I just don't look at it.

**Gemma:** Every one of these was going to be amazing. And then a newer, more amazing idea came along. So I... moved on.

**Gemma:** I can find the answer to almost anything in under a minute. I just can't figure out why I never finish.

**Choice:**

- ▸ "Tell me about each one. Start with the drone."  `curious`
  - **Gemma:** The drone? It was going to follow you around and take photos. So you'd never miss a moment.
  - **Gemma:** It kept flying into the ceiling. I think it was trying to escape me. Ha.
  - She goes through every single one. Her voice gets faster with each prototype. By the end she's smiling.
- ▸ "Maybe you stop because you're scared it won't be good enough?"  `honest`
  - **Gemma:** What? No. That's not— I'd need data to support that.
  - **Gemma:** ...I have data. The data is this whole shelf. Ugh.
- ▸ "So pick one and finish it. Simple."  `practical`
  - **Gemma:** Simple. Sure. Simple. I'll just do the one thing I've never done. Simply.
  - **Gemma:** Sorry. That came out sharp. It's not you. It's the shelf.

(You learned what Gemma likes. Check your phone.)

## 4. Favor and short lines

**She asks:** Sneak a photo of Grace's private roadmap for the wiki. For accuracy.

**Menu option when you see Grace:** Snap a photo of Grace's roadmap (Gemma's favor)

**When you do it:** Grace catches you mid-photo and laughs a little too brightly. "Feedback! Love it." Gemma sends $20 and a citation.

**When you ask her out:** "A date! Yes! I'll look up the best... no. I won't look anything up. Tonight. Yes."

**If her questions go badly:** "Okay, actually, I think we need more data. Not a no! A not-yet!"

## 5. First date (night of visit 3)

<sub>`gemma_bonus_date` in [bonus_date.rpy](../../game/routes/gemma/bonus_date.rpy)</sub>

*Plays before her quiz on your first date.*

The robotics lab after midnight. The overhead lights are off. Every screen and status LED glows red, yellow, green or blue, like a very nerdy aquarium.

**Gemma:** You came! It's twelve-oh-four. Actually, twelve-oh-five. Come here, come here, I built something.

On the workbench is a small, lopsided robot with a round face. It rolls toward you, stops, and displays your name.

**Gemma:** I built it just for you. In one week. Start to finish. It doesn't do anything useful. It just says hi to you. Only you.

Her phone is face-down on the bench. She hasn't touched it once.

**Choice:**

- ▸ "How does it know it's me?"  `curious`
  - **Gemma:** Okay, so, facial recognition, but I trained it on— wait. Hm. I trained it on the photos I took of you. All of them.
  - **Gemma:** That's a lot of photos. That's maybe a concerning number of photos. It's a very well-trained robot.
  - The robot says hi to you again. Gemma laughs so hard she has to sit down.
- ▸ "It's perfect. Don't change anything."  `warm`
  - **Gemma:** Don't change anything. I've never had a project where that was an option.
  - **Gemma:** Okay. I won't. It's finished. It's the second finished thing ever. Both because of you.
- ▸ "You're not taking a photo of this?"  `pry`
  - **Gemma:** No. I don't want to. Isn't that weird? I always want to.
  - **Gemma:** I think I take photos so I can look things up later. I don't need to look this up. I'll remember it.

**Gemma:** Stay a bit? The lab's quiet till six. I'll explain the LEDs. All of them. You'll love it. Actually, you'll tolerate it. That's enough.

*Then the quiz: three questions about her (likes, dislikes, favorite place, favorite thing, symbol).*

| Fact | Answer |
|---|---|
| Likes | Facts; Gadgets; Side projects; Photos of everything; Perfectly sorted folders |
| Dislikes | Being wrong in public; People who don't check sources; Hearing her old nickname |
| Favorite place | The robotics lab after midnight |
| Favorite thing | A label maker |
| Symbol | A four-pointed sparkle or crystal |

## 6. Confession (you pass the quiz)

<sub>`gemma_confession` in [confession.rpy](../../game/routes/gemma/confession.rpy)</sub>

Gemma is standing by the graveyard shelf. She's holding her phone, but the screen is dark.

**Gemma:** I tried to look something up. For about three days. Every search engine, every database, the whole library. Shen helped. Shen was very confused.

**Gemma:** The question was: how do you tell someone you like them without it being a project you might quit?

**Gemma:** There are zero reliable sources. Actually, there are thousands of sources, and they all disagree, and none of them have met you.

**Gemma:** So I'm just going to say it, uncited. I like you. A lot. You're the one thing I never wanted to put on the shelf.

She holds out a label. It says your name. It's blue.

**Choice:**

- ▸ "I like you too. You can quote me on that."  `honest`
  - **Gemma:** Quote you. Primary source. Okay. That's the best citation I've ever had.
- ▸ "Can I ask follow-up questions? I have so many."  `curious`
  - **Gemma:** Follow-up— yes. Yes! Ask everything. I'll answer everything. That's what I'm best at.
  - **Gemma:** Is that a yes, though? I need it to be a yes. I can't look this one up.
  - You tell her it's a yes.

**Gemma:** Okay. I'm putting my phone in the drawer. The red drawer. Red means important.

She closes the drawer, and for once she isn't looking at anything but you.

## 7. Gala greeting

<sub>`gala_greeting_gemma` in [gala_greeting.rpy](../../game/routes/gemma/gala_greeting.rpy)</sub>

*[If Gemma is your lover]*

- **Gemma:** Okay, so I made a list of reasons tonight would go well, and it's color-coded, and every color says the same thing.
- **Gemma:** It says you. All four colors. That's never happened before.

*[Or if you and Gemma are friends]*

- **Gemma:** You're here! I'm filming! Actually, I'm filming *you*. For the wiki. That's a normal thing to say.
- **Gemma:** Also I finished something this semester. Did I tell you? I'm telling everyone.

*[Or if Gemma's romance is locked]*

- **Gemma:** Hi. I'm livestreaming. Please don't— just. Don't say the B-word on camera.

*[Otherwise]*

- **Gemma:** Fun fact! The first Founders' Gala had forty guests. Actually, forty-two. Actually, let me look that up. No, it was forty.

## 8. Monogamous ending (she's your only lover)

<sub>`ending_mono_gemma` in [endings.rpy](../../game/routes/gemma/endings.rpy)</sub>

*[gala]*

> *Note: Gemma Monogamous ending*

You tell the room what you are. People pull away, murmuring. Phones come out.

Gemma is the only one who puts hers away. She hands it to the coat check.

**Gemma:** Your page had seventy-three revisions. I read every one. Actually, seventy-four. I just made one.

**Gemma:** It says: *Status: loved. Source: me.*

**Gemma:** I used to think if I finished something, it'd turn out not good enough. This isn't finished. I hope it never is. And it's already good enough.

She dances badly and enthusiastically, right in the middle of the empty floor, and doesn't let go once.

## Pair scenes she's in

- [Claudia + Gemma](pairs.md#claudia-gemma) (with Claudia)
- [Gemma + Kimi](pairs.md#gemma-kimi) (with Kimi)
