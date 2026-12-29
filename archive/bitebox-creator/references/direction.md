# Direction: look, camera, character and reference design

Read this after Gate A. Output: `look.md` and the reference pack list in `shots.md`.

The default output of every image and video model is the same: even light, saturated color, smooth skin, a centred subject and a slow drifting camera. Viewers now read that as machine-made within a second. A look is a set of specific, physical decisions that replace those defaults.

## Contents

- The look bible
- Machine-look tells and their counters
- Shooting for a phone held upright
- Emotion without adjectives
- Character design
- Anime model sheet
- Location design
- The reference pack
- Sound
- Write around these
- Done when

## The look bible

Decide each of these once, in concrete terms, and hold them for the whole piece:

- **Medium.** Live action, 3D animation, hand-drawn 2D, stop motion, found footage. Name the medium in the first line of every prompt even when references are attached. A realistic reference pulls any style toward live action, and both main video tiles drift from 2D anime toward 3D or realism when the medium is not named first ("Vertical 9:16 hand-drawn 2D TV anime, clean black linework, flat cel shading with hard two-tone shadows, held poses").
- **Lens and camera body.** One family. "35 mm lens, handheld at shoulder height" or "locked tripod, 50 mm".
- **Light.** For each location, name the sources and where they are: a window on the left, a sodium street lamp overhead, a phone screen from below. Motivated light is the fastest route out of the flat look.
- **Palette.** Three or four named colors, each with a job: one for the lead, one for the threat, one or two for the world. Name the colors of real things (the teal of hospital scrubs, wet asphalt, sodium orange).
- **Texture.** Clean or grainy, sharp or soft. Name wear: scuffed floors, chipped paint, creased fabric. Where the profile rules out a grade pass, the grit goes here: heavy ink, film grain, a muted palette, named in the style line and baked into the look book and the reference sheets.
- **Camera behavior.** The rule for when the camera moves. Example: locked for decisions and targets, handheld for flight.
- **Cut rhythm.** Long takes or quick coverage, per kind of scene.

### Look book (Midjourney)

For a series, build the look before any reference sheet. A person makes the look book in Midjourney (the agent has no connector for it) and uploads it.

1. **Make it.** 10 to 20 style frames: the hero in two or three moods, each core location at its main light, one action frame, one quiet frame, palette and texture studies. Describe the look in your own words. No artist, studio or show names, and no `--sref` or image prompts built from frames of an existing show (rights). Confirm the Midjourney plan used allows commercial use; its terms tie that to the plan tier (reported, check before publishing).
2. **Bring it in.** The person drops the files in the project folder or shares public links. Upload each to the series project: `media_import_url` for a public https link (up to 64 MB), or `media_upload_url` then `media_complete` for a file (jpeg, png, webp). Name them `look-<nn>-<subject>` so `media_list` reads clearly.
3. **Pick and lock.** The person picks the keepers. Write the look line (medium, palette in hex, texture, light) from them, and log each kept frame's URI in the writer's bible front page. The look line goes first in every prompt.
4. **Derive on-model sheets.** Style frames set the look; they are not identity references. Feed one or two kept frames as a style reference to the newest Nano Banana tile, and make the character design sheet, location plates, props and techniques from there (The reference pack, below). Only those derived stills go into video tiles.
5. **Never** wire a Midjourney frame straight into a video tile as a character reference. Its character is not on model and drifts between frames.

For a genre look that keeps coming out too polished, name the real-world source of the footage instead of adding shake words: "1990s camcorder home video", "security camera", "phone video filmed by a bystander".

## Machine-look tells and their counters

- Flat, even, sourceless light. Counter: one named key source with a direction, and let part of the frame fall dark.
- Teal-and-orange, oversaturated. Counter: the named palette, and "muted" only as a named color relationship (grey coat, teal scrubs, yellow lamp).
- Smooth, poreless skin. Counter: age, pores, stubble, sweat, tired eyes, uneven features.
- The beautiful generic face. Counter: a specific person: an age, a build, one asymmetry, a haircut that is slightly wrong.
- Centred, symmetrical framing in every shot. Counter: place the subject off centre and give them something to look at.
- Slow floating camera and slow-motion action. Counter: say the camera is locked or handheld, and write the action at its real speed.
- Sets with nothing in them. Counter: three specific used objects per location.
- Everything in focus, everything lit. Counter: one subject, a shallow field, a dark background.
- Quality words in the prompt (cinematic, epic, stunning, 8k, masterpiece, ultra-detailed). They push the output toward the average of all glossy images. Counter: delete them and add one physical fact.

In the takes, also watch for: hands that change shape, a background that differs between cuts, reflections that do not match, extras frozen or doing something odd, garbled text, tiling textures, lips out of time with the voice, breathless or flat voices. Any of these fails the take (Gate B).

## Shooting for a phone held upright

- 9:16. People fill the frame top to bottom. Close shots and medium shots carry the story.
- One wide shot per location to set the geography, early.
- Eyes in the upper third. Action in the middle half. The bottom quarter is plain set on any clip that owns an interaction.
- Faces are large. A face smaller than a thumbnail carries no acting and loses lip sync.
- Group people near the centre. Edges crop.
- Give every shot something that moves, changes or is at stake, so there is always a reason to keep watching it.
- Vary the framing from clip to clip. Two consecutive clips from the same angle read as a jump.

## Emotion without adjectives

Models respond to things they can draw. Write the feeling as body, face, framing and light.

- Fear: backs to the wall, shoulders up, eyes fixed on the door, breath visible. Tight frame, dark behind.
- Grief: slow hands doing a small task, eyes down, the other person's object in frame. Still camera, soft window light.
- Rage held in: jaw set, a hand flat on the table, very still. Low angle, hard side light.
- Relief: shoulders drop, a long breath out, eyes close. The frame widens.
- Suspicion: head tilted, chin down, a look held a beat too long. Over-the-shoulder shot.

Describe faces as drawn features: brows drawn down, lips pressed thin, jaw set. Skip stock reactions (eyes widen, gulps, gasps). They come out cartoonish.

## Character design

- Readable in one second at thumbnail size: silhouette, one signature item, a color.
- The costume states the job and fits the world. A nurse after a shift wears scrubs under a coat.
- Specific body and face: age, build, hair, one distinguishing trait.
- Designed as a set, so no two share a silhouette or a color.
- Few small accessories. Jewelry, badges, logos and glasses drift between clips.
- Nothing that must stay balanced or attached in an odd way. It will not hold.
- Original. Avoid the signature colors and shapes of known characters. A touchstone show is for tone; a design that reads as one of its characters fails the rights note and can trip model filters.
- For a series: each form of a character (school, battle, awakened, damaged) is its own cast version with its own stills.

## Anime model sheet

For an anime series, each core character's sheet fixes, in words and on the design sheet:

- proportions in heads (for example 7 heads tall), build, and height relative to the other mains
- line weight and where it thickens
- eye shape, iris color (hex), highlight placement; hair shape by where it ends, its silhouette, and base and shadow colors (hex)
- cel shadow shapes: hard two-tone, where the shadow falls
- base and shadow hex colors for skin, each costume part and the signature item
- the one silhouette feature that reads at thumbnail size

Keep the hex values in the character sheet (the `bitebox-daily-series` skill). Name colors in prompts by their real-world referent, and use the hex values for image edits and recolors.

## Location design

- Four or fewer locations in a piece or in one episode. A series keeps a growing location library: each place gets a plate per light state, a landmark, an ambient bed, one emotional job and a Blender blockout for castless plates (the `castless-plate` skill).
- Simple, strong shapes the model can repeat: a long corridor, a counter, one big window.
- One landmark per location that tells the viewer where they are in any shot.
- Light sources placed, as in the look bible.
- No signs or screens with words. If the story needs a word, it goes on as an overlay you render (`build.md`).

## The reference pack

References hold identity and place. Build them before any clip, on an image model (`models.md`).

- **Character:** design on a composite sheet, store single views, wire one view per shot.
  1. **Design** (image tile only): one composite master sheet per form, 4x2 (front, left profile, right profile, back on top; head-and-shoulders of each below), flat neutral grey, even shadowless light, nothing in the hands, no text. One sheet per outfit or form. **This sheet never goes into a video tile.**
  2. **Store:** regenerate each view as its own still from the sheet, and save up to 8 per cast version with `cast_save`. Default views: `full-front`, `full-three-quarter`, `full-back`, `full-side`, `bust-front`, `bust-three-quarter`, `expr-signature`, `detail`.
  3. **Wire:** one view per character per shot, matched to the camera angle (bust for close-ups, back view for a shot from behind, full three-quarter for wides). A second view of the same person only for turning shots, and only on a tile where a bench test showed no twins.
  Why: a sheet wired into a video tile leaks its panels or puts twins in the shot (observed). A sheet made in one pass keeps the views consistent with each other (reported).
- For a one-off piece with no cast library, two of those single views (full front and bust front) are enough.
- **Location plate:** the empty set, at the story's time of day and light.
- **Key frame:** the character placed in the plate, made by editing the plate with the character reference. Use it as the first frame or main reference of a clip. Composition comes from this image, so build the composition here.
- **Prop:** a single image for any prop that must look the same twice.
- **Weapon or vehicle:** single-object stills on a neutral or transparent background, a scale still next to the owner, and detail crops of markings. In the prompt, name the owner every time: "Image 4 is the courier's blade, always in her right hand."
- **Technique (signature move):** one still per technique showing its color, shape and the moment of peak effect. Same technique, same still, every episode.
- **Places and props in a series** have no versioned slot of their own on Bitebox. Store them in the cast library with prefixed ids (`loc-rooftop`, `prop-blade`, `veh-bike`) to get versions and `cast_place`; leave them out of the Bitebox bible's `cast` list.

Rules:

- One job per reference. Say the job in the prompt.
- No text in a reference except words the story needs read.
- Do not pass one character's image as a style reference for another. Features leak.
- A reference is made from clean, ungraded images. A clip with a filter or effect pass on it is never used as a reference.
- Every recurring character has a reference before their first clip. A character described only in words gets built from whatever else is in the prompt.
- Keep reference images under the size limit the tile states. Resize before upload.

## Sound

- Decide the ambient bed for each location: the room, the weather, the distance.
- Name the two or three sounds that matter in each clip.
- Say what the music policy is in every video prompt. A prompt that says nothing about sound gets a soundtrack nobody asked for. For a series with its own soundtrack, the policy is always music off in the video tile.
- One music cue per scene, placed in the edit. One cue stretched across changing moods fails.
- **Soundtrack as style.** Where music is central to the show (a hip hop anime, for example), plan the cut rhythm with it: fights and montages cut on the beat, dialogue sits over the beat with the music ducked, a sting marks each turn and the final cut. The cues come from the series soundtrack (`cards/audio.md`), built in ElevenLabs.
- Expect incidental sound from video models to be loud and generic. Plan to replace it where it matters.

## Write around these

Current models do these badly. Planning around them is a choice, and a shot that the story needs can still be tried with more takes budgeted.

- Hands working small objects: keys, locks, buttons, knots, phones.
- Objects that must physically connect: a chain through a railing, a plug into a socket.
- Doors, and movement from room to room in one shot.
- Readable text, screens and interfaces.
- Three or more faces in one shot. Two is the comfortable limit.
- Contact: punches, catches, weapons meeting bodies. Write fights as impact moments: strike, reaction, aftermath, in beats of 1.5 to 2 seconds, with speed lines, sparks or a flash to hide the contact.
- Graphic gore. Video tiles refuse or water it down, and it is contact again. Show the strike and the aftermath; use ink splatter, silhouettes or a cut to black (Bitebox bans gratuitous gore).
- Things growing, shrinking or transforming.
- Exact left-right choreography of several people.
- Long chains of different actions in one clip.
- Crowds where individuals must do specific things.

The standard workaround: cut on the action and show the result in a new shot. The swing, then the aftermath. The hand reaching the lock, then the door already open.

## Done when

`look.md` states the medium, lens, light sources per location, palette with jobs, texture, camera rule and cut rhythm. `shots.md` lists every reference image to make: which character, plate, key frame or prop, and which clips use it.
