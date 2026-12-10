# Model routing: the right tile for each job

Read this when filling `shots.md`. The goal is a stated reason for every tile, drawn from what the shot needs.

No model is the favorite. A card in `cards/` means evidence exists for that tile. It does not mean the tile is preferred, and a tile with no card is not worse. Route by the job.

## Contents

- The routing procedure
- Describe the job
- Jobs and what they need
- The catalog as of 2026-12-10
- The series bible gate
- Evidence levels
- Bake-off
- Cost control
- Done when

## The routing procedure

1. **Read the live catalog.** `generate_models` for each medium. It returns every tile's purpose, settings and `promptingRules`. The list changes often. Never route from this file's snapshot alone.
2. **Describe the job** by what must be controlled (next section).
3. **Filter by capability.** Drop every tile that cannot take the inputs the job needs, reach the length, or produce sound when sound is needed.
4. **Apply the profile.** Drop tiles the profile denies. Keep to tiles it requires for a job.
5. **Choose among the rest by evidence**: the tile's own page (`patchwork://models/{definitionId}/prompting`), the card, `journal_list` and `benchmarks_get` for this account's past results. Where two tiles tie on a shot that matters, run a bake-off.
6. **Write the reason and a fallback** in `shots.md`. "Dialogue close-up, needs lip sync and an audio reference for the voice, 6 s. Tile X. Fallback tile Y with the line laid in afterward."

Keep one tile for all the clips of a scene where you can, so texture and motion match. Changing tiles between scenes is fine when references hold identity. Check the match in Gate C.

## Describe the job

Answer these for each shot:

- **Identity.** Which characters and places must match earlier clips? How many reference images does that need?
- **Composition.** Must the frame start in an exact arrangement (a decision hold, a Target Overlay, a join after a choice)? Then the tile needs a first frame, a last frame or keyframes.
- **Motion.** Simple or complex? Does it follow a motion from another clip (a video reference)?
- **Speech.** Is a line spoken on screen? By how many people? Must the voice match another clip (an audio reference, or a speech tile)?
- **Length.** How long is the beat? Does it need more than one shot inside one clip?
- **Sound.** Generated with the clip, added after, or silent?
- **Edit.** Is this a change to an existing image or clip?
- **Stakes.** A hero shot, or an insert nobody will study?

## Jobs and what they need

- **Character reference still.** An image tile that renders specific, textured faces and can edit from a reference, so later variants (new pose, wet, wounded) stay the same person.
- **Location plate.** An image tile with good light and material rendering. Text-to-image is enough.
- **Key frame (character in plate).** An image tile that takes several input images and edits one with another.
- **Insert or prop shot.** Any tile. Pick on cost.
- **Dialogue close-up.** A video tile with dependable lip sync, references for identity, and ideally an audio reference. Short clip, low resolution first to check the mouth.
- **Two-person exchange.** The hardest job. A tile measured to hold two speakers, or split into singles.
- **Physical action.** A tile with strong motion. Often several short shots.
- **Decision hold.** A tile with first-frame control, and a last frame if the tile offers it, so the pose is stable and the bottom quarter is clear.
- **Target Overlay clip.** First-frame control and a locked camera, so the object's position is known.
- **Branch opening after a choice.** First frame taken from the last frame of the decision clip.
- **A join between two existing clips.** First and last frame control.
- **Long continuous take.** A tile with the length, or chained clips, each opening on a new angle.
- **Draft of staging.** The cheapest tile at its lowest resolution, to test blocking before paying for the final.
- **Fix to an existing clip.** A video-edit route that takes a source clip. For sound alone, a tile that re-sounds a clip.
- **Voice for an off-screen or phone character.** A speech tile with one saved voice, reused for every line.
- **Subtitles.** A subtitle tile on the finished clip.
- **Soundtrack cue.** A music tile, chosen once for the series by a bake-off, then reused (`cards/audio.md`).
- **Battle cry or attack name.** A speech tile in the character's saved voice, cut in over the shot (`dialogue.md`).

## The catalog as of 2026-12-10

A snapshot of production, for orientation. Regenerate it from `generate_models`. Where a tile's input ports matter, read them from `schema_node`. A profile may rule tiles out.

Images:
- `nano-banana`, `nano-banana-pro`, `nano-banana-2`, `nano-banana-2-1`. Nano Banana 3 is due on production on 2026-12-10; read its id and limits from `generate_models` when it appears.
- `gpt-image-2`, `gpt-image-2-5`. GPT Image 2.6 is due the same day.
- `flux-2-klein`, `flux-2-pro`, `flux-2-klein-lora`, `flux-3-image`
- `seedream-5-lite`, `seedream-5-pro`
- `imagine-image-2`
- `imagen-4-ultra` (text-to-image only)
- Utility: `try-on`, `remove-background`, `depth-map`

Video:
- `happy-wan`: text, first/last frame, or up to 9 references (images, clips and sounds) that do not combine with frames; 2 to 45 s; 480P, 720P, 1080P; audio checkbox; no seed (`cards/happy-wan.md`)
- `minimax-h3`: first and last frame, up to 4K, up to 15 s
- `minimax-h3-reference`: up to 9 references including video
- `minimax-h3-max`: text or first/last frame, 480P or 768P, 5 to 15 s; wire a video to extend it
- `h3-max-reference`: up to 9 image references and 3 audio references, no video references; needs at least one image
- `h3-max-turbo`: faster, cheaper sibling of Max; untested for finals
- `kling-3`: sound, several shots in one clip, up to 15 s
- `kling-omni`: first and last frame, up to 4 reference stills, or a source clip to edit; sound off by default
- `kling-4`: new, no card yet
- `seedance-2-0`, `seedance-2-0-reference`, `seedance-2-5`, `seedance-2-5-reference`
- `flux-3`: sound, up to 20 s; `flux-3-max`: first and last frame, up to 20 s; `flux-3-max-keyframes`: up to 9 keyframe stills
- `wan-3` (up to 15 s), `wan-3-prime` (up to 30 s), `wan-2-5-fast` (cheap drafts)
- `gemini-omni-1-1`: up to 10 s
- `gen-4-5`: no sound
- `grok-imagine`: sound, up to 15 s
- `happy-horse`: lip sync in 7 languages
- Utility: `remove-video-background`
- No longer offered: `veo-3-1`.

Audio:
- Speech: `elevenlabs-speech`
- Sound effects: `mirelo-sfx-2-0` (re-sound a clip), `mirelo-sfx-2-0-text`
- Music: `elevenlabs-music`, `minimax-music-2-6`, `minimax-music-3`, `lyria-3-pro`, `mureka-v9-5`, `stable-audio-2-5`

Finishing: `auto-subtitle`, `styled-subtitles`. Toolbox: `composite` (layering, untested in the player).

## The series bible gate

For a series with an enforced Bitebox series bible, `generate_quote` and `generate_run` refuse any model the bible does not list (`model-not-in-bible`). Video tiles outside the H3 family and Kling Omni Reference, including `happy-wan` and `kling-4`, must be listed under `premiumModels` with a reason, and they count only after the owner approves that draft. Add a tile to the bible before routing a shot to it (`build.md`).

## Evidence levels

Every claim in a card carries a label. Weigh claims by it.

- **Measured**: counted in this team's own test runs.
- **Observed**: seen in this team's productions, not counted.
- **Tile**: stated by the tile's own `promptingRules` or page.
- **Reported**: from a vendor or outside guide. Unverified here.

Treat a reported claim as something to test. When your own take contradicts a card, the take is right: log it and record a journal entry.

## Bake-off

When two tiles both fit an important shot:

1. Same prompt content, formatted per each card. Same references.
2. Shortest length and lowest resolution that still shows the thing you are judging.
3. One run each. Audit both with the Gate B list.
4. Pick by the audit. Record the result with `journal_add` so the next production starts with it.

A bake-off is two paid runs. Use it for shots that carry the piece, and check the profile's spend rules first.

## Cost control

- `generate_quote` before every run. Record the quote in `shots.md`.
- Length is the main price lever. Never request more seconds than the beat.
- Draft at low resolution (480P on every tile that offers it). Re-roll only the take you keep at the tile's top resolution.
- A draft is a rehearsal, not a preview. HappyWan has no seed, so the final run is a new performance. H3 Max's dialogue at 480P does not carry to 768P. Re-audit the final take in full.
- A wired video reference is often billed by its length. Trim references to what is needed.
- Stop after three failed attempts on one approach and change the approach (`prompting.md`, "The retry ladder").

## Done when

Every row in `shots.md` has a tile, the reason in one sentence, a fallback, the inputs it will receive, the length, and a quote. The total is inside the budget with room for retakes: plan for two to three takes on hard shots.
