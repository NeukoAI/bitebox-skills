# Card: speech, sound and music

Last checked 2026-12-10. Evidence labels are defined in `references/models.md`. The tile's own rules outrank this card. Check the profile first: some teams keep music generation with a person.

## Sound generated with the clip

- Every video prompt states its sound: the line, the ambient bed, the one or two effects that matter, and the music policy. A prompt silent on sound gets an invented soundtrack.
- Measured (MiniMax H3 Max): incidental sound is loud, generic and ignores level words. Expect the same elsewhere until a take shows otherwise.
- Sound from a video tile arrives as one mixed track. Balance cannot be fixed inside it, only replaced.
- Keep the dialogue from the clip when lip sync depends on it. Replace the rest where it distracts.

## Speech (`elevenlabs-speech`)

Tile: supports voice tags, a dialogue mode and saved voices.

- One saved voice per character. Reuse it for every line that character speaks off screen, on a phone or in narration.
- Generate each line on its own, so one line can be redone without the others.
- Write the line as it is spoken: contractions, short sentences.
- Direct delivery with the tile's tags and with punctuation. Keep directions to timbre and pace.
- Listen to every result. Check names and uncommon words.
- An on-screen speaker still needs lip sync from the video tile. Supply the speech as an audio reference where the tile takes one, so the voice matches across clips.
- **For a series:** each core character has a voice sheet (the `bitebox-daily-series` skill) and a voice anchor clip: 10 to 15 s, clean, in the character's default delivery, kept as a master WAV. Attach it as the audio reference on every tile that takes one. Render key lines in the saved voice and lip-sync them, or lay them back in over the take, rather than trusting the video tile's re-voicing (both main video tiles re-perform an audio reference instead of pasting it).
- **Battle cries and attack names:** their own speech lines with the voice sheet's peak delivery note, cut in over the shot (`references/dialogue.md`). Bench first.

## Sound effects (`mirelo-sfx-2-0`, `mirelo-sfx-2-0-text`)

- `mirelo-sfx-2-0` makes sound for an existing clip. Use it to replace a clip's loud or generic incidental sound.
- `mirelo-sfx-2-0-text` makes a single effect from a description. Describe the source, the surface and the space: "a metal roller door rattling up in a small concrete garage".
- One effect per run.

## Music

### A series soundtrack

For a show where music carries the identity (a hip hop anime, for example), the soundtrack is a fixed set of cues, made once, approved by a person, and reused every episode, the way an anime original soundtrack works. One way that works: build it in ElevenLabs through the ElevenLabs connector, outside Bitebox, then bring the approved masters into the project's media (`media_upload_url` or `media_import_url`).

- About 8 to 12 instrumental cues: a main theme, a theme for each lead and the rival, a fight beat, a tension bed, a quiet bed, a victory cue, and 3 to 5 short stings (the turn, the reveal, the cut to black).
- ElevenLabs runs spend the person's ElevenLabs credits, not Bitebox credits: say what each batch is before running it, one generation per call, no silent retries. A Bitebox music tile also works; ask which the person wants.
- Write one shared style sentence (tempo range, drums, bass, instruments, texture) and paste it at the top of every cue prompt.
- No artist or song names in a music prompt. Describe the sound.
- Instrumental first. Vocal hooks and rap verses are the weakest output of current music models, and lyrics need writing and clearing.
- Keep the masters as files in the series' asset list; note each cue's source tile in the rights note.
- Video tiles always run with music off. Cues are laid in during the edit, on cuts, ducked under dialogue, with fights cut on the beat.
- New stings per arc are fine; the core cues stay.

### Cue craft


Observed, across several productions:

- One cue per scene. A single cue asked to cover several moods fails nearly every time.
- For a piece with several cues, write one shared sentence that fixes the rhythm, key feel and instruments, and paste it at the top of every cue prompt. Then one short cue per mood. Each can be redone alone.
- Naming a sound you do not want adds it. Leave it out of the prompt and use the tile's exclusion field if it has one.
- Era and genre tags bring their whole palette. "Animated feature" brings whimsy. Choose tags for the sound you want.
- Place the cue in the edit, on a cut. Do not let a video tile score the clip.

Music tiles in the catalog: `elevenlabs-music`, `minimax-music-2-6`, `minimax-music-3`, `lyria-3-pro`, `mureka-v9-5`, `stable-audio-2-5`. None has counted evidence here. Use `unfamiliar-model.md`.

## Subtitles (`auto-subtitle`, `styled-subtitles`)

Subtitles are baked onto a finished clip by these tiles. Add them last, after the take is final. Never ask a video model for captions.
