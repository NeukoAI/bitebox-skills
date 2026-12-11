# Dialogue

Read this when writing `script.md`. Dialogue fails twice: once on the page, once in the model's mouth. This file covers both.

## Contents

- Use fewer lines
- The serial register
- Rules for a line
- Shapes to cut on sight
- Before and after
- Narration and voice-over
- Sound-off viewing
- Time slots
- Getting a model to say it
- Acting in the prompt
- Voices across episodes
- Battle cries and shouts

## Use fewer lines

Tell the story in action. Add a line only where a picture cannot do the job. In a standalone piece, a path with four good lines beats a path with fourteen. Silence, a look and a sound often carry a beat better than speech, and they cost no lip sync.

## The serial register

For an episode of a series. Microdrama and shonen run on confrontation, so a daily episode carries more talk than a standalone piece, and states intent out loud.

- **Density.** About 8 to 16 short lines per 90-second episode. Keep silent beats for payoffs and reactions.
- **Blunt intent is allowed.** Threats, vows, challenges, accusations: "I'm taking your seat on the team." "You'll be on your knees by Friday." A stated threat is a promise the show must keep, and that promise is the hook.
- **Named feelings stay banned.** "I feel so betrayed" is still weak writing. Let the face carry the feeling.
- **Every line works.** Each one reveals something, shifts power or raises the stakes. Characters accuse, hide, bargain, provoke or confess.
- **Each main has a catchphrase and a signature gesture**, from the character's voice sheet (the `bitebox-daily-series` skill). Use the catchphrase sparingly: at payoffs, not every episode.
- **Every rule below still applies to each line**: one breath, 12 words or fewer, a reply answers what was said, one speaker per clip.

## Rules for a line

1. **Sayable in one breath.** Twelve words or fewer. One thought.
2. **Spoken, not written.** Contractions. Fragments. People trail off, interrupt and answer a question with a question.
3. **Practical on top, feeling underneath.** People in trouble talk about the thing in front of them. "Is the car unlocked?" carries more fear than "I'm so scared."
4. **Nobody says what both people know.** If the listener already knows it, the line is there for the audience, and the audience can tell.
5. **A reply answers what was just said.** Trace each exchange: line, then the response a person would give to that line. A skipped step is the clearest mark of machine dialogue.
6. **Each voice is its own.** Cover the names. If you cannot tell who is speaking from word choice and rhythm, rewrite.
7. **Plain register for any period.** In a historical or fantasy setting, use neutral modern speech with no slang. Fake-archaic speech reads as parody.
8. **Common words.** Models mispronounce rare words and names. If a line needs one, choose another word.
9. **Read it aloud.** Time it at about 2.5 words per second. If it sounds like an advert, a greeting card or a film trailer, rewrite it.

## Shapes to cut on sight

- Announcing the plot: "We have to reach the harbor before the mountain erupts!" (A character stating what they intend to do to someone is allowed in the serial register. Narrating the plot to the audience is not.)
- Announcing a feeling: "I feel so betrayed." "I'm terrified."
- The briefing: "As you know, the vault closes at midnight."
- Contrast framing: "This isn't about the money. It's about trust."
- Lists of three: "I gave you my time, my trust and my heart."
- A question the speaker then answers: "You know what the worst part is? The worst part is..."
- Stock lines: "We've got company." "You don't understand." "I have a bad feeling about this." "What could possibly go wrong?" "It's quiet. Too quiet." "Let's do this." "You're going to want to see this."
- Using the other person's name in every line.
- Complete, balanced sentences from a person who is running, hurt or lying.
- A character explaining their own joke, or anyone reacting with "Really?" to mark that a joke happened.
- A closing line that states the lesson.

## Before and after

Situation: two cousins in a flooding basement. One wants to save boxes of their late father's records.

Before:
- "We need to get out of here, Maya! The water is rising fast and it's too dangerous!"
- "I can't leave Dad's records, Tom. They're all we have left of him."
- "They're just things. He would want you to be safe."

After:
- "Leave them."
- "Get the other end."
- "Maya."
- "Get the other end, Tom."

The second version is a third of the length. Nobody names a feeling or mentions their father. She answers his plea by repeating an order, and that refusal carries the grief. The water rising is in the picture, so nobody says it.

## Narration and voice-over

Use a narrator only when the form has one: a fairy tale, a documentary, a diary, a retrospective hero telling his own story. A narrator never describes what the picture already shows and never explains what a character feels. If narration is doing the job of a missing clip, write the clip.

- **Write narration last.** Draft the piece without it, then add only the lines that carry hidden knowledge, irony against the picture, or the hook. If the piece plays the same without a line, cut it.
- **Never in the first 3 seconds**, never over a choice hold, never inside a fight.
- **Cooler than the image.** The narrator's delivery doesn't rise with the action.
- **Fair play.** A narrator may leave things out. He never states anything false and never voices surprise he didn't feel.

Serials have one more form: **first-person inner monologue**, used only for hidden knowledge or a decision. "They have no idea what I learned in that cave." It lets the audience in on a secret before the other characters, which is what makes the later payoff land. It never narrates what the face already shows.

An **in-world announcer** (a PA, a commentator) gets one line at most per piece: a rule, a time, a score, or warm menace against the picture. Give it a speaker icon and its own caption look.

Phones, recordings and memories carry off-screen voice (VO). **Off-mouth lines are also the cheapest fix for lip sync**: put long or key lines on a voice from off screen, a back to camera, or the listener's face, and keep on-camera lines to 2 to 8 words.

For a daily anime series, the `serial-scripting` skill sets the full house rules.

## Sound-off viewing

Most phone viewing starts muted, and microdrama captions every line.

- Every beat reads from face plus caption alone.
- A key reveal fits one or two caption lines: 7 to 12 words.
- Captions are burned in after the take is final, by a subtitle tile or in the edit. Never by the video model.
- Captions and choice labels share the bottom quarter of the frame. The setup line before a choice finishes, and its caption clears, before the choice window opens. The held moment under a choice carries no dialogue.
- Texts, letters and documents the viewer must read are inserts made in post (`build.md`).

## Time slots

Speech needs room on both sides. Leave at least one second after a line before the clip ends.

- 5-second clip: one line, up to 8 words.
- 8-second clip: one line up to 14 words, or two lines of up to 6.
- 10-second clip: up to 18 words across two lines.
- 15-second clip: up to 28 words across three lines.

A line that will not fit is two clips, or a shorter line.

## Getting a model to say it

These hold across the video models tested so far. The card for each tile adds its own rules.

- **Write the exact line in the prompt, in quotes.** A described conversation ("they argue about the records") produces mush.
- **One speaker per clip where you can.** A two-person exchange is the hardest thing to get clean. When you need one, keep it to two faces and short lines, and name each speaker by something drawable.
- **Put the line early**, then give the model something silent to do for the rest of the clip. Lines drift late on several models.
- **Write the hold after the line as its own shot or beat.** Some models cut the instant a line ends.
- **Direct the voice by timbre and pace**: low, dry, quick, breathy, flat. Volume words (shouts, loud, yells) push the whole clip into shouting. Emotion labels (deadpan, sarcastic) get ignored or overplayed.
- **Name the people who do not speak** and say their mouths stay closed.
- **Say that nobody reads signs aloud** when any text is in frame.
- **Subtitles are added after**, never by the video model.
- **Off-screen and phone voices** work best made once with a speech tile from one saved voice, then supplied as an audio reference or laid in afterward. The same voice across clips is otherwise luck.
- **Audit by frames.** Check that the right mouth moved, the line was said once, and nothing else was said. An audio-only check misidentifies the speaker when the speaker is small in frame.

## Acting in the prompt

A character plays a goal against an obstacle. Write what they do about the feeling, in visible behavior; an emotion named in the prompt gets ignored or overplayed (see the cut list in `prompting.md`).

- **Goal and tactic, shown.** Pick the tactic and write its action. "He wants the key back" becomes "he steps in close and holds out his open hand, waiting".
- **Beat changes show in the body.** When the tactic fails or the balance shifts, write the change: a pause, a posture change, a new tempo, the eyes moving to a new target.
- **Give hands a task.** Wrapping a fist, counting knots on the cord, wiping a blade. The moment the hands stop is the accent of the beat.
- **Reactions start before the line ends.** The listener's face moves while the speaker is still talking.
- **Eyes in close-ups.** One short clause: where the eyes go, and the blink. "His eyes flick to the door, then back; he doesn't blink." Eyes reach the target a beat before the head turns.

Keep it to one or two of these per shot. The prompt-length rule in `prompting.md` still wins: delete what the shot doesn't need.

## Voices across episodes

Neither main video tile keeps a voice from clip to clip (`cards/happy-wan.md`, `cards/minimax-h3.md`). For a series:

- Each main has one locked speech voice (a saved voice id) and a 10 to 15 second **voice anchor clip** in their default delivery, kept as a master file. Both live on the character's voice sheet.
- Wire the anchor as the audio reference on every tile that takes one.
- Lines that carry the episode are rendered with the speech tile in the saved voice and lip-synced, or laid back in over the take in the edit, rather than trusting the video tile's re-voicing.
- Heightened delivery is written as pace and texture ("clipped, fast, low"), never volume.
- Each main has one **fixed prompt voice line** on the voice sheet, written once and pasted word for word into every video prompt where they speak: "A [age]-year-old [accent]. [Timbre and pace]; [how it shifts under pressure]." Never reworded per episode. It steers the video tile's re-voicing toward the locked voice.

## Battle cries and shouts

Shonen needs controlled shouts: attack names, power-up yells, battle cries. The volume-word rule above still holds for video prompts, because volume words push a whole clip into shouting.

- Render each attack name or yell as its own speech line, using the "peak" delivery note from the character's voice sheet, and cut it in over the shot.
- In the video prompt, the character's mouth opens wide on the beat; the sound is laid in after.
- This is reported practice, not yet tested here: bench it on one character before relying on it.
