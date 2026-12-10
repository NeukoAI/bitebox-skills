# Card: Seedance (`seedance-2-0`, `seedance-2-0-reference`, `seedance-2-5`, `seedance-2-5-reference`)

Last checked 2026-11-13. Evidence labels are defined in `references/models.md`. The tile's own rules (`generate_models`, `patchwork://models/{definitionId}/prompting`) outrank this card.

Most claims here are **observed**: they come from several months of series and demo production on NEUKO's account, not from counted tests.

## Prompt format (observed: the format of the prompts that shipped)

```
NO MUSIC.
live action, 35mm, handheld at shoulder height. a small garage at night lit by one work lamp on the floor.
@Image1 is the mechanic. @Image2 is the garage. the character image is for her appearance only; the background comes from @Image2.
1. medium shot. the mechanic lies on a creeper under a raised car, tightening a bolt with a wrench.
2. close shot on her face under the car. a metal door rattles upward behind her. she stops and turns her head toward the sound.
3. low wide shot from the floor. two boots step into the lamp light and stop.
audio: wrench clicks, a roller door rattling, boots on concrete. no music.
8 seconds, 3 shots, 9:16. no music.
```

- First line `NO MUSIC.` in capitals. Repeat the music policy in the audio line and the closing line. The header alone has leaked music.
- Lowercase plain prose.
- One short style line that names the medium, even with references attached.
- One plain paragraph each for: reference bindings, any rule that holds for every shot (camera locked, how a creature behaves).
- Numbered shots. Each opens with the shot size. One camera move and one event per shot.
- Pace comes from verbs: bursts, snaps, drops.
- An `audio:` line. A closing line with seconds, shot count and shape.
- No timestamps, no `[Shot N]` tags, no soundscape fields. Sequence the shots; do not time them. (Observed and reported: timestamps are unstable on Seedance.)

## References

- Tile: cite as `@Image1`, `@Video1`, `@Audio1`, counted within each medium in port order.
- Tile: a video reference is passed as an `imageUrls` entry with `referenceMedia: 'video'` and is billed at 0.6 times its length plus the output length. Check each tile's limits on reference length.
- Tile: audio references need at least one image or video with them; at most 3.
- Tile: with a first frame, Seedance 2.5 accepts only `aspect_ratio: "auto"`, or the setting omitted.
- Reported: use 4 or 5 assets in total, one job each, the most important first.
- Reported and observed: character references are one head-and-shoulders image and one full-body image. A multi-angle sheet produces twins.
- Reported: more than four reference people gives wrong counts. For a larger group, make one grouped image.
- Reported: define each subject once by two or three stable features and reuse that exact label.
- Observed: feeding the previous clip as `@Video1` and saying this is the next moment of the scene carries continuity well.
- Observed: to change an existing clip, write "Strictly edit @Video1". "Reference @Video1" makes a lookalike.
- Observed: a polished video reference feeds its own look back in and can override style text.
- Observed: clips made by a MiniMax tile have been refused as video references. Seedance-made clips chain.

## Dialogue

- Tile (2.5 reference): name the one speaker, quote the line, and add "within the first two seconds" and "only <speaker> moves their mouth". In the audit, 7 of 9 clips then said the line once and correctly.
- Tile: check by frames. It sometimes voices a line with no mouth moving, and mispronounces uncommon words.
- Observed: the shot cuts the instant a line ends. Write the silence after the line as its own numbered shot.
- Observed: volume words produce shouting. Describe the voice: low, dry, quick.

## Motion and length

- Observed: lengths of 5 to 15 seconds with several shots per run work better than many single-shot runs.
- Observed: setting duration to auto lets the model size the clip to the action.
- Observed: 720p is enough for most work.
- Reported: small, slow, connected motion holds. Sprints, big jumps and violent action deform limbs.
- Observed: unrequested cuts appear inside shots meant to be continuous. Ask for one continuous shot and keep it short.

## Refusals

- Reported: moderation reads intent and context. Film vocabulary (shot size, lens, lighting terms) frames action as cinema.
- Reported: a refused reference image is a separate image check. Rewording the prompt cannot fix it. Change the image.
- Observed: a known character's signature costume written in words can be refused as a copyright match with no image attached. Design original characters.
- Change one thing per attempt, one attempt at a time.

## With dialogue: example

```
NO MUSIC.
live action, 35mm, handheld at shoulder height. a small garage at night lit by one work lamp on the floor.
@Image1 is the mechanic. @Image2 is the garage. the character image is for her appearance only; the background comes from @Image2.
1. close shot on the mechanic's face under a raised car. within the first two seconds she says in a low, dry voice: "we're closed." only the mechanic moves her mouth.
2. the same close shot. she stays still and listens, mouth closed.
audio: her one line, then a roller door rattling. no other speech. no music.
6 seconds, 2 shots, 9:16. no music. no subtitles or captions.
```
