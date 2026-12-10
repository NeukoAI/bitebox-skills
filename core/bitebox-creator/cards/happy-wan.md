# Card: HappyWan (`happy-wan`)

Last checked 2026-12-10. Evidence labels are defined in `references/models.md`. The tile's own rules outrank this card. Launched 2026-12-07 (Alibaba's fourth-generation Wan). **No Measured or Observed evidence on NEUKO's account yet**: every claim is Tile (the Bitebox tile, checked 2026-12-10) or Reported (vendor, provider or creator tests, small samples). Sources: a HappyWan prompting study and an anime reference-sheet study by the NEUKO team (December 2026).

## Limits on Bitebox (Tile)

- Text-to-video, first/last frame, or reference-to-video. References and first/last frame never combine in one call.
- Up to **9 references in total** (images, clips and sounds), cited as Image N, Video N, Audio N in wired order. Alibaba's own API allows 50 images, 10 videos and 10 audio clips; that does not apply here.
- 2 to 45 s. 480P, 720P or 1080P (default 1080P: switch to 480P for every draft). Every aspect including 9:16. Audio checkbox (on by default).
- No seed, no negative prompt field, no prompt-expansion toggle. Every retake is a new roll, and a 1080P final will not reproduce the 480P draft.
- Video references: 2 to 45 s each, 45 s in total, up to 100 MB, billed on top of the output. Trim them to 2 to 5 s.
- The audio checkbox is marked as affecting price; Alibaba says audio is price-neutral. Quote both ways once.
- Series bible: `happy-wan` is outside the H3 family and Kling Omni Reference, so an enforced bible must list it under `premiumModels` with a reason, approved by the owner.

## Prompt format

Order: shape and style line, reference bindings, timed shots (one move each, "Hard cut." between), one quoted line in the first 2 s, `Sound:` line ending "No music", platform closing lines. Time ranges must end exactly at the clip duration. Use one timestamp format. Don't name UI or the choice band. Describe props already in their end state from frame 1, and each prop exactly once.

Example, reference mode, 9:16, 12 s, 480p draft. Wiring: Image 1 = Kaito single-view full body, Image 2 = Rin single-view full body, Image 3 = empty rooftop plate (all 9:16, anime style, plain or empty backgrounds), Audio 1 = Kaito voice clip.

```
Vertical 9:16 hand-drawn 2D TV anime, shonen action style. Clean black linework, flat cel shading with hard two-tone shadows, limited animation with held poses, speed lines on fast motion, anime physics.
Image 1 is Kaito. Image 2 is Rin. Image 3 is the rooftop. From the first frame, Kaito holds one drawn katana in his right hand and Rin holds one spear in both hands. Night, heavy rain.
Shot 1 [0-4s]: Medium close-up on Kaito, camera locked at eye level. With the voice from Audio 1, Kaito says low and steady: "You came back for the key." Exactly one line, said once. Rin keeps her mouth closed.
Shot 2 [4-8s]: Hard cut. Low-angle full shot of both on the rooftop from Image 3, slow push-in. Half-second standoff, then Rin dashes at Kaito. Speed lines. Her spear meets his katana in a burst of sparks and rain spray, and Kaito slides back one step. Ends with the blades locked.
Shot 3 [8-12s]: Hard cut. Extreme close-up on Kaito's eyes, camera locked. He holds still, breathing hard, rain running down his face.
Sound: Kaito's line, steel clash at 6s, boots skidding on wet concrete, heavy rain, distant thunder. No music.
Nobody reads any sign aloud. No subtitles, captions or speech bubbles.
```

## References

Up to 9 total on Bitebox (images, clips, sounds), cited as Image N / Video N / Audio N in wired order (tile). References and first/last frame never combine (tile). Single-view anime-style character refs, one subject on a plain background, one job each, bound by name once. Location plates with no people. Weapons and vehicles as their own refs. Two referenced characters per call. Video refs: trim to 2-5 s, say which part to take (camera path, motion), and remember they're billed on top. Use frame mode only for exact pose or match-cut continuity.

## Plate mode (untested)

For shots where camera, screen direction or geography matter, wire a castless Blender plate as Video 1: it carries camera, timing and geography, and the prompt carries the people. The plate is the exception to the 2 to 5 s trim: it runs the take's length plus a 1 s opening wide, and it is billed on top, so quote with and without it. Full method, prompt paragraph, ADD SHOT lines and fixes: the `castless-plate` skill. Run its probes first.

## Dialogue

One named speaker, one quoted line, "Exactly one line, said once.", inside the first 2 s, with a delivery note. Non-speakers named as keeping mouths closed. Under ~5 words per second. Voice from a ref: `With the voice from Audio 1, [Name] says: "..."`. Non-English: English scaffolding, name the language, quote the line in that language. If an exact TTS line is needed, lay the original audio back in during the edit.

## Known weaknesses

Big mid-air and tumbling motion loses pose; lost motion and physics comparisons 25% to 75% (measured, vendor-run). Identity drift in the last ~10 s of 45 s takes and after cuts or hard light changes (reported). Lines swapped between characters and voice timbre crossing past ~25 s in multi-speaker clips (reported). Audio refs re-performed, not pasted; 0.28 loudness correlation to source (measured). Occasional dropped word or clipped line ending (measured, single takes). Loudness varies from about -25 to -13 LUFS, with peaks over 0 dBFS (measured). Unrequested extras and props given to the wrong character (reported). Unasked-for music when audio is unprompted (reported). Small on-screen text garbles (reported). No seed, so reruns and upscales are new draws (reported, Alibaba). 2D anime drifting toward 3D or realism (reported risk; untested on NEUKO's account). Every weakness above: not yet observed on our account.

## Working around it

Draft every take at 480p, 10-20 s, 3-4 shots. Fights as 1.5-2 s beats with pose handoffs, sparks and speed lines to hide contact errors, and rerolls budgeted. Lock the camera on dialogue and on the final held frame. Keep dialogue scenes to one speaker per shot and cut between close-ups. Always write a `Sound:` line ending "No music", and normalize loudness in post. Put prop ownership in text every time. For anime drift: style tokens first, no realism words, no orbits, an anime first frame or refs. Keep long continuous takes for low-action dialogue only.

## First probes to run

All at 480p, 5-12 s, changing one variable each. Log results to the journal as observed.

1. **Audio price:** quote the same job with audio on and off (no run needed) to settle tile versus Alibaba.
2. **Shape:** text-only 5 s with the 9:16 setting, prompt with versus without "Vertical 9:16" in the first line.
3. **Music negation:** same dialogue shot with a `Sound:` line ending "No music" versus no sound line at all.
4. **Speech-bubble negation:** anime dialogue close-up with versus without "No subtitles, captions or speech bubbles."
5. **Castless plate:** the probes in the `castless-plate` skill.

## Also reported (anime reference sheets research)

- Identity from a reference portrait held well, including in a shouting scene.
- Long takes drift: a 20 s text-only take turned part of a hallway into a café counter. Make 8 to 15 s scenes; keep long continuous takes for low-action dialogue.
- Without an exclusion line, an unrequested audience appeared in 6 of 11 takes. Describe the empty space positively ("the stands are empty") and bench whether an exclusion line works better here.
- Uploaded voice reads are re-voiced: they steer the voice but do not fix it or its timing.
- Anime: one full-body three-quarter-front image per character on a plain background, plus one empty location image, worked for a creator's short film. Re-map every "Image N" if the wiring order changes.
