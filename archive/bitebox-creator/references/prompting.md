# Prompting: how to get the shot you planned

Read this before writing any generation prompt. Then open the card for the tile. This file holds what is true across models. The card holds the tile's format.

## Contents

- The register
- The five slots
- Cut list
- Length and pace
- References
- Text in the frame
- Chaining clips
- Image prompts
- The retry ladder
- Defect and lever
- The prompt log
- Before and after

## The register

A prompt is a set of directions to a crew that takes every word literally and cannot ask questions. Write plain, short, declarative sentences about things a camera can see and a microphone can hear.

The prompts that have shipped were short. Agent-written prompts run long, and the people who fixed them kept about half the words. So: write the prompt, then delete every word that is not a visible thing, an audible thing or a camera instruction.

Start plain. The first run of any shot uses the plain prompt with no extra control language. Add a control only to fix a defect you have seen in a take.

## The five slots

1. **Subject.** Who or what, tied to its reference ("the woman in @Image1") or to something drawable ("the grey-haired man in the tan jacket"). Use the same words for the same person every time. Ordinals ("the first man") and pronouns across sentences lose the binding.
2. **Action.** What bodies and objects do, in order, in literal verbs. She steps. She lifts the lid. He turns his head. One main action per shot.
3. **Place.** Only what is in this frame. Light source and direction.
4. **Camera.** Shot size, lens or distance, height, and one move or "locked". One camera move per shot. Write the move as its own sentence.
5. **Sound.** The exact line in quotes and who says it, the ambient bed, the one or two sounds that matter, and the music policy.

Order within the prompt follows the card. Where the card is silent, put the most important thing first.

## Cut list

Delete these from any prompt before it runs:

- **Mood and quality adjectives**: tense, eerie, epic, dramatic, beautiful, stunning, cinematic, masterpiece.
- **Similes and metaphors**: "like a ghost", "a sea of faces". Models draw the comparison.
- **Inner states**: "she realizes", "he feels dread". Convert to something visible, or cut.
- **Backstory and motive.** The model does not need to know why.
- **Negations**: "no badge", "without music box", "nobody behind her". Naming a thing summons it. Describe what is there: "the street behind her is empty".
  The exception is sound and captions: a plain audio or caption negation placed where the card says to place it ("No music." on HappyWan, the audited audio sentence on H3, "No subtitles, captions or speech bubbles."). Both vendors document these, and they are how a soundtrack-led series keeps music out of the video tiles. Visual negations stay banned.
- **Interface words**: buttons, choices, overlay, UI, safe area. The model draws them.
- **A second copy of any prop.** Two of the same object merge or swap.
- **A description of a character whose reference is attached.** The words fight the image. Name the reference and stop.
- **Choreography jargon and screen-direction micro-staging**: "slips inside his reach", "enters frame left facing right".
- **Size change**: growing, shrinking.
- **Stock reactions**: eyes widen, gasps, gulps.

## Length and pace

- A model paces the action to fill the length requested. Dead time comes from the prompt.
- Give a clip as much action as its length holds: roughly one action per 3 to 5 seconds.
- If the clip should end on a held moment, write the hold as a beat with its own time.
- Put the key moment mid-clip. The final beat of a clip is the one most often dropped (observed on H3 Max).
- State the ending state where the card supports it: where everyone is and what they are doing in the last frame.
- Open a shot in the middle of the event when the approach does not matter: the runner already at full sprint, the lid already lifting.
- Round the length up and cut at the best frame afterward. Never squeeze.
- An action verb implies its starting state. "Pulls the blanket up" starts with the blanket down. If the start matters, describe it.

## References

- One job per reference, stated in the prompt: this image is the woman, this image is the room, this clip is the motion.
- Cite references in the syntax the tile demands. It differs by tile.
- Composition comes from the first frame or reference still. Position words in the prompt are weak. Fix where people stand in the image.
- One single-view still per character per shot, matched to the camera angle. Never a multi-view or composite sheet (`direction.md`).
- Use the same identity sentence for each character, word for word, in every prompt. Synonyms drift.
- Fewer references work better. Four or five in total, the most important first.
- A video reference dominates motion. To change the motion, remove the video reference and use a still frame from it.
- A still reference also freezes what it shows: clear air in the still gives clear air in the clip. If the clip needs smoke, fog or rain that the still lacks, make the still with it.
- Say that character references are for appearance only and the background comes from the scene, when the character reference has a plain backdrop.

## Text in the frame

Models garble, swap and invent words. Plan for none.

- Words the viewer must read are rendered by you as an overlay on the finished clip, or as a full-frame card between clips (`build.md`). Overlays stay locked to the frame. Do not plan text pinned to a moving surface.
- Keep signs, screens, badges and labels out of frame, or blank.
- If one string must be in the picture: one string, one surface, upright and facing the camera, present from the first frame, camera locked, and the image prompt lists the only allowed words.

## Chaining clips

- Generate in story order. Wait for the take of clip N to be chosen before running clip N+1, so N can be its reference.
- Every chained clip opens on a cut to a new camera angle. Exact frame matching between two generations is rare.
- Feed the previous clip or its last frame as a reference and say that this is the next moment of the same scene, when the tile accepts it.
- For a join that must not show (after a choice, or into a decision hold), use first-frame control with the exact last frame of the previous clip.

## Image prompts

- Write a short scene description in sentences. Keyword lists give generic images.
- State: subject and pose, place, light source and direction, lens or distance, framing, materials.
- For photoreal: ask for an unposed, unretouched photograph and name skin, fabric and wear.
- Character reference: full body, neutral standing pose, plain grey backdrop, even light, no text. A second image for head and shoulders.
- Edits: say the one thing that changes, then list what stays the same (identity, clothing, light, camera angle, background). Change one thing per edit and restate the constraints each time, because edits drift.
- Several inputs: give each a number and a role, and say how they combine.
- Set the aspect in the tile's setting, not in the prompt.

## The retry ladder

1. Run the plain prompt at the lowest useful setting.
2. Audit the take against the shot's row in `shots.md` and the Gate B list. Look at frames. Do not judge from memory of the prompt.
3. Name the single worst defect.
4. Change one thing that addresses that defect (next section). Keep everything else, and keep the seed if the tile has one.
5. Run again. While the prompt is still changing, run one at a time. Extra takes of a prompt that already works are a profile decision.
6. After three attempts on one approach, change the approach: a different input type (add a first frame), a split into two clips, a simpler action, or another tile. Do not write a fourth version of the same prompt.

Never rewrite a whole prompt after a failure. A rewrite changes ten things and teaches nothing.

## Defect and lever

- Wrong composition or positions: move the fix into the first frame or reference still.
- Face or costume drifts: check the reference is single-view and wired; reduce the people in the shot; remove any text description of that character.
- A twin of a character appears: a turnaround or a second image of the same person is in the references. Remove it.
- An unwanted object appears: its name is in the prompt, possibly negated. Remove the name.
- The wrong person holds a prop: tie the prop to its owner in the same sentence, by drawable description.
- Action rushed or crammed: split into two clips.
- Dead air, people standing and waiting: shorten the clip, or open mid-event.
- Camera wanders: "the camera is locked on a tripod and does not move".
- Too polished: name the source of the footage (`direction.md`).
- Line lands late: add the timing phrase from the card.
- Line said twice, or extra speech: add the card's audio sentence.
- Wrong mouth moves: name the speaker by reference and the silent ones as mouths closed; fewer faces.
- The clip cuts the moment the line ends: write the hold as its own shot.
- Shouting: remove volume words; describe timbre and pace.
- Unwanted music: state the music policy first and repeat it in the audio line.
- Unwanted cut inside the shot: ask for one continuous shot, and shorten.
- Hands deform: hide the hands, widen the shot, or simplify the action.
- Garbled text: remove the text and overlay it.
- Refused by a content filter: change one thing (prompt wording, opening frame or length). Use film vocabulary. Check whether a reference image was the thing refused.

## The prompt log

Every run gets a row in `prompt-log.md`: shot, tile, settings, references in port order, the full prompt, the quote, the audit result, the defect named, the one change made next. The log is how a later session, or a person, sees why the final prompt looks the way it does.

When you show a prompt to a person, show the whole prompt, every time. Never a fragment with "the rest stays the same".

## Before and after

Narrated (fails):

> A tense, cinematic shot of an exhausted nurse who nervously opens a mysterious suitcase at a rain-soaked taxi rank, only to discover to her horror that it is filled with cash, as dread washes over her face like a wave. No music, no other people nearby.

Directed (plain first run, before card formatting):

> Night. A covered taxi rank under an orange street lamp. The woman from Image 1 sits on a metal bench with a black hard-shell suitcase flat on her knees. Medium shot at bench height, camera locked. She unzips the case and lifts the lid. The case is packed with banded stacks of cash. She stops moving. Her lips part. Rain falls on the metal roof and a car idles nearby. Music: none.

The second names a place, a light, a subject by reference, a camera, three actions in order, an end state and the sound. It contains no adjective that cannot be drawn.
