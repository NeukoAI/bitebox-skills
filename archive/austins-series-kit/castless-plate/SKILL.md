---
name: castless-plate
description: Experimental previz for HappyWan on Bitebox - build a Blender grey-box of a location, render a castless camera plate or a storyboard panel page, and wire it as the video reference so camera, timing and screen direction hold. Use when a shot's camera move, screen direction or geography matters (fights, chases, standoffs, entrances), or when adding a location to a series library.
---

# Castless plates and storyboard panels

Use this at `bitebox-creator` step 5 when a series location goes into the library, and at step 7 for any shot where the camera move, screen direction or geography matters (fights, chases, standoffs, entrances). Output: a Blender set per location, and a castless plate or a panel page per shot, listed in `shots.md`.

Status: **untested by us as of 2026-12-10.** Adapted on 2026-12-10 from a public workflow by PJ Ace and Theo Dudley (Nexus, Genre.ai), built for Seedance. HappyWan research reports that a grey-box or rough Blender clip works as a camera and blocking guide (reported, XiaoHu.AI). Run the probes at the end of this file before using it in an episode.

## Why

A video model is good at look and weak at space. It picks its own angle, flips screen direction, resizes people and moves them around, and every miss is a paid take. A 3D blockout fixes size, position and facing, and every camera in it is a real lens at a real position. The plate carries the camera; the prompt carries the people.

## Who runs what

- **Blender step:** the person's computer, in Claude with the Blender connector (Blender MCP add-on running). A cloud agent cannot drive Blender: it writes the Blender asks below for the person to paste, or runs them on their machine if it has a session there.
- **Upload:** the plate MP4 or panel page goes to Bitebox media (`media_upload_url`), then into the tile as Video N or Image N.
- **Generate:** HappyWan (`happy-wan`) only. It takes video references. `h3-max-reference` refuses them, and base `minimax-h3-reference` copies a video ref as motion (card). Don't plate on H3.

## 1. Build each location once

A series reuses its locations every day, so build each library location once and keep it.

- Metres, Z up. One fixed orientation per set: compass outdoors (+X east, +Y north) or named walls indoors ("the window wall").
- Real sizes from a short scale sheet. Check side by side in a wide view: if it looks wrong here, it looks wrong in every take.
- Readable background: give every direction a landmark, so any camera's facing is obvious.
- Stand-ins: one plain coloured figure per character at real height, one colour per character, kept the same across the series (write the colour in the cast sheet). Position only, no posing.
- Animate only what moves, on simple paths at real speed. Leave smoke, fire, sparks and speed lines out; write those in the prompt.
- Save every change as a new version. Name the file after the location in the writer's bible.

Ask (the person pastes into Claude with Blender connected):

> Using the Blender connector, build a blockout of [location] at real-world scale (metres, Z up). Orientation: [compass or named walls]. Scale sheet: [list]. Layout: [where everything is and which way it faces]. Simple coloured stand-ins for people at real heights: [name = colour]. Save as a new version and tell me when it's ready to check.

## 2. Cameras for the shot

- One camera per shot, named (CAM_01_WIDE, CAM_02_MCU_KAITO), with a timeline marker at each so playback cuts like an edit.
- For each: shot size, lens, facing, height, angle and one move. Keyframe the move.
- **Output 9:16** (1080 x 1920). Keep faces and key action out of the bottom 25%: the choice band sits there on fork clips.
- Keep the 180-degree rule and one direction of travel through a sequence.
- Look through every camera before rendering. Fix anything unfaithful to the world table, illogical next to the other shots, or badly framed.

## 3. Render the castless plate

> Give me a castless Workbench render at 24fps, 1080 x 1920. Hide every character stand-in. Add a one-second static wide of the whole location at the start, from high and to the side, showing every landmark the scene uses. Keep the set, props, vehicles and every camera move exactly as built. Save it next to the previz with CASTLESS first in the file name.

Rules:

1. The plate is a guide for camera, timing and geography only. The look comes from the anime location plate (Nano Banana, from the look book), never from the grey render.
2. Every plate opens on the 1 s wide. Trim that second off the take in the edit.
3. Workbench (flat viewport colour), never a lit render.
4. Plate length = the take's length + 1 s. Keep takes to the card's 10 to 20 s. HappyWan allows 2 to 45 s per video ref and 45 s in total, and **bills video refs on top of the output**: quote with and without the plate.
5. One plate per call (Video 1).

## 4. Wire and prompt (HappyWan)

Wiring, 5 of 9 refs: Video 1 = castless plate. Image 1, Image 2 = single-view character refs matched to the camera angle. Image 3 = the anime location plate (no people, same light state). Audio 1 = voice anchor if someone speaks.

Prompt order: the card's style line first, then the plate paragraph, then placement, then timed beats with ADD SHOT lines in story order, then `Sound:` and the closing lines.

Plate paragraph, always right after the style line:

> Video 1 is a castless previz of this location. Use it for camera position, camera movement, timing and geography only. It contains no characters. Place the characters from Image 1 and Image 2 into the scene as described below, with full weight and physics. Match the look of Image 3 and the style line above, not the flat grey colours of Video 1.

Placement: one line per character, measured against the set. "Kaito stands within 1 metre of the water tank, camera left, facing the stairwell door." Never "near" or "beside". Write body facing and gaze separately when it matters.

Added shots, one line each, anchored to a beat:

> ADD SHOT: after Rin says "Give me the key", cut to a close-up of Kaito's hand closing on the key. Hold for 1 second. Then cut back to the previz camera exactly where it left off.

Use ADD SHOT for reactions, inserts and close-ups. Keep geography, light and who stands where unchanged inside it. Count ADD SHOT time inside the take length.

Close with the card's lines: `Sound:` ending "No music", and no subtitles, captions or speech bubbles.

## 5. Panel pages for fights (alternative)

For a beat with many fast cuts, skip the video. Render 2 to 4 stills per Blender camera (start, peak, end), lettered 1A, 1B, 1C, with the coloured stand-ins visible. Lay them on one 9:16 page with a shot number and one-line caption under each. Wire the page as an image ("Image 4 is the storyboard. Follow panels 1A to 3C in order; the coloured figures are stand-ins for blocking only; every look comes from Images 1 to 3"). A panel page is a staging guide, a different job from a character ref, so the one-subject rule for character refs doesn't apply to it. Probe P3 tests this.

## If a take comes back wrong

| Note | Cause | Fix (one per retry) |
|---|---|---|
| Characters slide or float | Plate read as performance | Restate "camera and timing only"; add weight and footfalls |
| Looks like grey blocks or 3D CG | Plate read as the look | Point the look at Image 3 and the style line; check no realism words |
| Added shot never returns | Return line missing | Add "Then cut back to the previz camera exactly where it left off." |
| Someone switched sides | Placement drifted | Restate each measured position, inside the ADD SHOT too |
| The 1 s wide has people in it | Model filled the establishing shot | Fine: it's trimmed. If it bleeds into the scene, say "the first second is empty" |
| Camera ignores the plate | Plate too weak against text | Cut camera words from the prompt; let Video 1 carry the camera |

## Probes before first use

Run these at 480P, one paid run at a time, quoting each first, before a plate goes into an episode:

- P1. Plate (HappyWan): one 10 s shot with a camera move in a library location, castless plate as Video 1 vs the same prompt text-only (does the camera and geography hold, and does the look stay 2D?). Quote both first.
- P2. Plate look (HappyWan): the winner of P1 with vs without Image 3, the anime location plate (does the grey render leak into the look?).
- P3. Panels (HappyWan): a 6 s fight beat from one 9:16 storyboard page with coloured stand-ins vs text-only (are staging and screen direction kept?).
