# Build: assembling the experience through the Bitebox MCP server

Read this when the takes are chosen. The live guides outrank this file: `patchwork://guide/authoring` for the rules, `schema_node` for each node's fields, and the host's own authoring skill if it has one.

## Contents

- Order of work
- Clips
- Choice Overlay
- Target Overlay
- Leaving clips early, loops and endings
- Finishing done outside the models
- Checks before review
- Publish
- Series: episodes, bible and manifest
- Canvas hygiene

## Order of work

1. `workspace_context`, then `project_create` or `project_get`, then `document_get` for the head `revisionId`.
2. Every write returns a new `revisionId`. Pass it as `expectedRevisionId` on the next write.
3. Place reference media, generate tiles and their prompts on the canvas, so a person can see and rerun every input: `generate_quote` and `generate_run` with `nodeId`.
4. Add scenes with `scene_add` and decisions with `choice_add`. Use `dryRun: true` to read a batch before writing it.
5. Add Target Overlays with `document_apply` batches built from `schema_node`.
6. `document_validate`, then read `patchwork://project/{projectId}/summary`.
7. `playthrough_simulate` on every path. `preview_url` to watch.

Trust a rejection. It names the command to use.

## Clips

- The publish shape is 9:16. Several tiles take their shape from the first frame, so make stills at 9:16.
- Media passed to a generate tile must be hosted on Bitebox. Bring outside files in with `media_upload_url` and `media_complete`, or `media_import_url`.
- Keep reference images inside the size the provider accepts. Resize before upload.
- The player plays the clip file itself. Edit nodes (trim, crop, resize, color) do not bake through MCP and the player passes over them. To show a shorter or reframed clip: cut it yourself and upload the result, or generate it again. The Timestamp node is no longer offered. The `composite` node (new in 2026-12) is untested: check in Preview whether the player shows its result before relying on it for overlays.
- Name every scene by its beat ("S3A answers the phone"), so the summary reads as the story.

## Choice Overlay

- `choice_add` on the clip that owns the decision. Two or three options (the node takes at most three), labels of 22 characters or fewer.
- Set the window after the clip's length is known. Before that, the options show for the whole clip. Use `windowMs` for the last seconds, sized to the hold you staged.
- Set `idleDefault` to a fixed option on purpose. Check where it leads.
- Wire every option. Run `document_validate` and clear every `disconnected-story-destination`.

## Target Overlay

- Create a `hotspot` node owned by the clip. Wire its `branch` output to the scene a tap leads to. The clip's own next scene is the no-tap route.
- Position and size are fractions of the frame: `/props/position/x`, `/props/position/y`, `/props/rect/width`, `/props/rect/height`. Window: `/props/active/startMs` and `endMs`.
- **Measure from the chosen take.** Pull frames at the window's start, middle and end. Read the object's box in each. Set the region from those numbers, with margin.
- If the object moves, add keyframe samples (`/props/keyframes/samples/N/atMs`, `x`, `y`, `width`, `height`) at each measured frame.
- A marker image or video can be wired to the `file` input when the target needs a visible invitation. A hit area can come from a region node.
- After any regeneration of the clip, measure again. The position will have changed.

## Leaving clips early, loops and endings

- No node cuts out of a clip at a set time any more. Trim the file locally (ffmpeg), upload it with `media_upload_url` and `media_complete`, and use the trimmed clip on the story path. Keep the untrimmed original for references.
- A story wire may point back to an earlier clip. The loop must pass through a clip.
- A scene with no route out and no overlay is an ending. Mark the main one with `document_set_end`. The others need no marker.
- Check for accidental endings: a scene you meant to continue that has no wire.

## Finishing done outside the models

Do these yourself with local tools, then upload the finished file:

- **Readable text**: titles, captions, on-screen labels, location and time cards, a game-style HUD. Render them and lay them over the finished clip, locked to the frame, or cut them in as full-frame cards. Text pinned to a moving object in the footage is out of scope.
- **Cuts and speed**: trimming a slow start, removing a bad stretch, a small speed change, cutting out early at the best frame.
- **Music**: lay the series cues in on cuts, duck the music under dialogue, and cut fights and montages on the beat (`cards/audio.md`).
- **Sound**: replacing loud incidental sound, laying in an off-screen voice, a music cue.
- **Time transitions**: a dip through black between two clips.

Follow the profile on color and effects. Without an instruction, deliver clips ungraded.

Keep the clean, unprocessed clip. Only clean clips are used as references for later generations.

## Checks before review

- `document_validate`: no errors. Each warning read and either fixed or intended.
- The summary shows every scene reachable, every choice wired, every path ending or looping on purpose.
- `playthrough_simulate` for each path in `branch-map.md`, including every idle route.
- `media_review` on every clip with a line: the line said once, by the right speaker.
- If an automated watch-through is available, run it, and read its notes for interaction types it could not drive. Cover those by hand in Preview.

## Publish

- `publish_check`, then the page copy with `publish_copy_get` and `publish_copy_set`, then images, then `publish_request`. On 2026-12-10 the publish copy writer was switched off on production: read `workspace_context` availability first, and if it is still off, hand the copy to the creator to paste.
- The creator clicks to publish unless the grant says otherwise. Say that the request is waiting. Do not report it as published until `publish_status` says so.
- Write only what is true of the piece. No invented counts, awards or claims.
- The profile sets the format of the page copy.

## Series: episodes, bible and manifest

The rules are in the `bitebox-daily-series` skill. The mechanics:

- **One project, one File per episode.** Name Files by episode number and beat (`ep-07 the rooftop`).
- **Publish check across episodes.** `publish_check` takes up to 20 episode Files in page order.
- **Manifest.** After each episode publishes, `series_manifest_save` with every published release in order, the kind (series) and the status (ongoing or complete). It holds at most 100 releases, about three months of daily episodes: plan seasons or a new project before that. Title, premise, genres and artwork come from episode 1's page copy; changing them means updating episode 1's copy, republishing it and saving the manifest again.
- **The Bitebox series bible** is a projection of the writer's bible. The flow: `series_bible_validate`, `rights_note_check` until the rights note is complete, `series_bible_save` the draft with the rights note (first save `expectedVersion` 0, every save a higher `version`), post a review page, `series_bible_request_approval`, a person approves it outside the agent, then `series_bible_sync_approval` and `series_bible_get`. The agent never approves its own bible. Any edit voids approval, so re-version only at arc boundaries.
- **Skipping the Bitebox series bible.** Its validator requires 3 to 4 choice points per episode, so a show that runs one fork per episode can't use it and runs on the writer's bible alone. Checked 2026-12-10: a project with no Bitebox bible has no model gate, so `generate_quote` priced `happy-wan` with no premium entry. One side effect: ElevenLabs speech-to-speech (`audioUrl`) runs only in a series project with a complete rights note, so check it before relying on it; plain TTS is unaffected.
- **Model gate.** Once a bible is enforced, generate refuses any model not in it (`model-not-in-bible`). Video tiles outside the H3 family and Kling Omni (including `happy-wan`) go under `premiumModels` with a reason, and count only after approval.
- **Path data.** `analytics_paths` for the vote count (`interactive.md`, "The fork as a vote"). Where the account has it, `ledger_record` keeps per-episode production facts, including `topProblem` and `nextEpisodeRate`.

## Canvas hygiene

A person will open this canvas. Lay it out so they can read it:

- The storyline in one compact area, left to right in story order.
- Generation inputs next to the clip they feed.
- Rejected takes and old versions moved well away from the storyline, with their own copies of any references, so wires do not cross the board.
- No overlapping nodes. `document_arrange` helps.
