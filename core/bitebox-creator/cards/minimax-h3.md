# Card: MiniMax H3 (`minimax-h3`, `minimax-h3-reference`, `minimax-h3-max`, `h3-max-reference`, `h3-max-turbo`)

Last checked 2026-12-10 (H3 Max research and live tile check added at the end). Evidence labels are defined in `references/models.md`. The tile's own rules outrank this card.

This family has the most counted evidence on this platform. **Measured** claims come from the team's test bench (October 2026), run on `h3-max-reference` at 768P and 5 seconds. **Observed** claims come from production, mostly on base H3. Check that a claim carries over before relying on it for another tier.

## Prompt format (observed, with reported support)

A timeline: opening state, ordered changes, camera in one sentence per shot, sound, ending state.

```
[Shot 1] Medium shot, camera locked. A small garage at night, lit by one work lamp on the floor. The woman from Image 1 lies on a creeper under a raised car and tightens a bolt with a wrench.
At 00:03.000, hard cut to a close shot of her face under the car. A metal roller door rattles behind her. She stops and turns her head toward the sound.
At 00:06.000, hard cut to a low wide shot from the floor. Two boots step into the lamp light and stop.
Ending state: the boots stand still in the lamp light. The woman is still under the car.
Audio: wrench clicks, a roller door rattling, boots on concrete. Nobody speaks.
```

- Set prompt expansion to `disabled` for a detailed prompt. Expansion rewrites it.
- `[Shot 1]` carries no timestamp. Later shots cut at timestamps: "At 00:03.000, hard cut to...".
- Timestamps control pacing here: a pause, a line, a hold, each in its own window.
- State the ending state.
- One dominant motion per time window. Stacked simultaneous effects turn to mush.
- Plain described action. No JSON.
- For a clip of 4 to 6 seconds, one strong shot beats three rushed cuts. Measured: a cut inside a 5-second clip breaks blocking (people swap sides, a figure appears).
- A run cannot exceed 15 seconds. Plan 12 to 14 and split at a natural seam.

## References and frames

- Tile: cite as "Image N", "Video N", "Audio N", counted within each medium in port order. Never by file name.
- Tile: a video reference is an `imageUrls` entry with `referenceMedia: 'video'`; 2 to 15 seconds each and 15 in total.
- Tile: `h3-max-reference` refuses video references. Use `minimax-h3-reference` for those. It takes audio references (2 to 15 s, at most 3).
- Measured: `h3-max-reference` will not run without at least one reference image.
- Observed: `minimax-h3-reference` refuses a first frame passed as `imageUrl`. Pass the still as another `imageUrls` entry and write "The shot opens exactly as Image 2."
- Tile: image routes on H3, H3 Max and H3 Max Turbo take their shape from the first frame. Make the still at 9:16.
- Observed: first-frame control enforces composition. Chaining clip A's last frame as clip B's first frame keeps a scene continuous. The start of a chained clip is slow: cut about a second from it in the edit.
- Observed: a video reference is treated as motion to reproduce. "Redo this with more force" returns the same clip. To change the motion, drop the video reference and use a still frame from it.
- Observed: feeding the previous clip as a video reference carries tone and look well.
- Observed: a still reference fixes the air it shows. A clear still gave clear air in a scene that needed thick ash.
- Measured: composition comes from the reference image. Position words are weak.

## People

- Tile: at most 4 characters in one shot.
- Measured: three people in one shot break (a doubled figure, half faces, position jumps). Two faces is the comfortable limit. Splitting a three-person scene into a single and a two-shot did not raise usable results, so do not split only for the rule.
- Measured: holds scripted dialogue cleanly on short lines, including a two-person exchange and an off-screen voice.
- Observed: holds a character's look across clips when given the reference.
- Measured: eyelines drift, and gaze instructions did not help.
- Measured: extra or missing hands in hand-heavy close action. "Two hands" in the prompt did not fix it.

## Dialogue (tile rules for `h3-max-reference`)

- Write a timeline and name the speaker by reference: `0 to 2 seconds: the man from Image 3 says one line, once: "Seems like a setup." His mouth moves only on those words. 2 to 5 seconds: nobody speaks.` Then say every other visible character keeps their lips pressed together.
- End with an audio sentence: `Audio: one <voice> says "<line>" once, in the first two seconds. After that there is no voice at all: only <room sound>. No other speech, no narration, no murmuring.`
- Measured: a line timed "0 to 3 seconds" starts at about 3.4 to 4.1 s. Leave room.
- A 5-second clip at 480P is enough to check lip sync. A 14-word line fills a 5-second clip.
- Audit every talking take by frames.

## Known weaknesses (measured unless marked)

- Invents readable text on props: brand names, labels, phone interfaces. Framing a branded prop out of shot removed most of it.
- A negation adds what it names.
- Props that must physically connect do not.
- Incidental sound is loud and ignores level words. Off-screen sounds come out generic. Plan to replace sound in post and keep the dialogue.
- Observed: weak on doors and room-to-room movement.
- Observed: entry directions and facings ("sprints in from the right") produce nonsense geometry. Write the action and let the model stage it.
- Observed: defaults to smooth motion in 2D styles. For hand-drawn looks, name the style stack at the top ("hand-drawn 2D cel animation, animated on twos, held poses, no motion blur").

## Working around it

- Plan several takes for hard shots. In labelled tests, 7 of 9 scenes had a usable take within 3.
- Keep the physical result of an action off screen: cut on the action and show the result in a new shot.
- Keep brands and text out of frame.

## With dialogue: example

```
[Shot 1] Close shot, camera locked. A small garage at night, lit by one work lamp on the floor. The woman from Image 1 lies under a raised car, her face toward the camera.
0 to 2 seconds: the woman from Image 1 says one line, once, in a low dry voice: "We're closed." Her mouth moves only on those words.
2 to 6 seconds: nobody speaks. She stays still and listens with her lips pressed together.
Ending state: she is still under the car, mouth closed, eyes toward the door.
Audio: one woman says "We're closed." once, in the first two seconds. After that there is no voice at all: only a roller door rattling. No other speech, no narration, no murmuring. No subtitles, captions or speech bubbles.
```

## Added 2026-12-10: H3 Max research

From a MiniMax H3 Max prompting study by the NEUKO team (December 2026). Everything here is **reported** or untested until the team's own runs confirm it. Where it conflicts with a **measured** or **tile** line above, the line above wins.

### H3 Max tiers

- Reported (vendor): H3 Max is fal's post-train of open-weight H3. MiniMax docs describe base H3; fal docs describe Max, Max Turbo, Max Reference and extend.
- Tile: Max, Max Reference and Max Turbo run 480P/768P only, 5 to 15 s. Use base H3 for 2K/4K.
- Reported (vendor): output can run about 0.7 s longer than the duration asked for.
- Reported (vendor): Turbo is about half the price and about 1.6x faster than Max on fal. Reported (creator): one host says Turbo takes no references; another says lighter tiers have no audio. Untested here: use Turbo for blocking drafts until a test clears it for finals.
- Reported (vendor): changing resolution changes the picture but not the audio latent, so the same prompt and seed at 768P can give different dialogue than at 480P. Re-audit the line on the 768P take.
- Untested inference: the first-frame route holds a 2D look better than the reference route, which re-composes the character. Test before relying on it.

### Extend

- Tile: wire a video to `minimax-h3-max`. Describe only what happens next. Duration is the new seconds; result is clip plus new footage.
- Reported (vendor): extend has no reference-image input; identity comes only from the source clip.
- Reported (creator): in early tests an extend moved a background character and added an unexplained prop.
- Untested inference: one extend per shot, then re-anchor with a fresh first frame or the reference route.

### Additions to Prompt format

- Reported (vendor and creator): camera in plain film words. Bracket commands like [Push in] belong to Hailuo 2.3 and earlier and are untested on H3 Max.
- Reported (creator): keep subject motion and camera motion in separate clauses.
- Reported (creator): a requested final beat was dropped on H3 Max. Put the key moment mid-clip, not in the last second.
- Reported (vendor): for a hand-drawn look, open the prompt with the medium ("A scene from a Japanese 2D cel-animated film"). Reported (creator): a production anime series on base H3 needed storyboard-grade reference frames; text alone scored poorly.

### Additions to Dialogue

- Reported (vendor): MiniMax's official dialogue syntax is `<d>[English] line.</d>` with `(S1)` speaker IDs; untested here against the tile timeline. Keep the tile format until the A/B test runs.
- Reported (vendor): end each line with one `.` `?` or `!`. No ellipses.
- Reported (creator): about 10 words per line, about 20 per clip.
- Reported (creator): lip sync holds best with camera locked, no head turns, mouth not covered by hair or collar.
- Reported (vendor): English and Japanese are both "stable" languages. Untested inference: English for lines, Japanese only for short flavour lines in their own slot.
- Reported (creator): without a voice reference, H3 leans toward a stock "anime voice".

### Additions to References and frames

- Reported (vendor and creator): a timbre-only audio reference (4 to 8 s, a different sentence than the line, trimmed short) is the documented way to hold a voice across clips. Reported (creator): open-weight users saw the reference leak (replayed or garbled in silences). Untested on hosted Max.
- Reported (creator): references carry their lighting. Shoot character refs flat, grey, evenly lit.
- Reported (creator): use the same identity sentence word for word in every prompt; synonyms drift.
- Reported (creator): first frame plus references on one call can silently drop an input and still bill.

### Additions to Sound

- Reported (vendor): a prompt silent on music tends to get music. Official form is a `non_diegetic_music: N/A` line; the tile's audio sentence ("only <room sound>") is the audited form here.
- Reported (creator): sounds listed only at the end land loosely. Write a key sound inline at its beat.


### Reference budget and the back of the head

- Reported (provider): reference images must have an aspect ratio between 0.4 and 2.5. Each request includes 4,096 free reference tokens; a square crop costs about 1,024 and a 16:9 crop about 1,824. Prefer square crops.
- Reported (provider): include a back view when the shot shows the back of the head, or the model invents it. This conflicts with the twins rule in `references/direction.md`: bench it before relying on it.
- Budget for a dialogue shot: 2 characters at 1 view each, 1 location plate, 1 prop, 1 style frame, and 1 voice anchor per speaker as Audio N.

### Anime

- Name the medium first: "A scene from a Japanese 2D cel-animated film" or the series style line. The first-frame route animates the exact pixels given and is the likelier way to hold a 2D look; the reference route re-composes the character and may slide toward smooth 3D shading (untested inference).
- A production anime series on base H3 needed storyboard-grade reference frames; text alone scored poorly (reported, creator).

### Bench probes worth running

All at 480P and 5 s, expansion `disabled`, three takes per arm, audited by frames. The full table is in the report. The ones that matter for the pilot: the anime style hold (first frame vs `h3-max-reference` with the same cel still), voice lock (a 5 s timbre-only `Audio 1` vs none), music suppression (tile audio sentence vs nothing), Turbo vs Max for finals, and whether a line changes between 480P and 768P.

