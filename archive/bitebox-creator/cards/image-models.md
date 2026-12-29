# Card: image models

Last checked 2026-12-10. Evidence labels are defined in `references/models.md`. The tile's own rules outrank this card.

Covers the Nano Banana family and the GPT Image family, which have evidence. Nano Banana 3 and GPT Image 2.6 are due on production on 2026-12-10; use them as reference-image tiles once they appear in `generate_models`. Read their ids and limits from the live catalog before the first run and correct the sections below. The other image tiles (Flux 2, Seedream 5, Imagine Image, Imagen 4 Ultra) have no card: use `unfamiliar-model.md`. No card is not a mark against a tile.

## For every image tile

- Stills that will start a clip are made at 9:16. Set the shape in the tile's setting.
- Character reference: full body, neutral standing pose, plain grey backdrop, even light, no text. A second, separate image for head and shoulders. No multi-view sheets as a video reference. A composite master sheet is allowed at the design stage (`references/direction.md`).
- Location plate: the empty set first, at the story's hour and light. Then place the character by editing the plate with the character reference. Made this way, costume and light match the scene.
- Give the prompt a closed list of allowed words when any text is permitted, and "no text" when none is. Image models invent text on props, and that text carries into the video.
- Keep references under the provider's size limit (a 5760-pixel side has been refused). Resize before upload.
- Check every image at full size before it becomes a reference: hands, eyes, text, the costume against the ledger.

## Nano Banana family (`nano-banana`, `nano-banana-pro`, `nano-banana-2`, `nano-banana-2-1`)

Tile: `nano-banana-2-1` is the newest of the family, up to 4K, with optional web search.

Prompt shape (reported, vendor guide; matches observed use):

- Describe the scene in sentences. A keyword list gives a generic image.
- A new image: subject, action, place, composition, style.
- From references: say what each reference is, how they relate, and the new situation.
- An edit: say what changes, and say that everything else stays exactly the same.
- State positively what the image contains.
- Name materials and light.
- Put exact text in quotes.

Behavior:

- Observed: makes a usable character reference from a description in about two takes.
- Observed: sometimes adds an item that shows from one side only (a bag seen only from the back). Check each view.
- Observed: drifts from length words ("close-cropped" came out as a bob). Describe hair by where it ends.
- Observed: passing one character's image as a style reference for another leaks features.
- Reported: accepts many inputs and holds several people; works best with six or fewer.
- Reported: renders readable text well. That is a risk when the image feeds a video model that invents text.
- Reported: identity drifts across stacked edits and large pose changes. Edit from the original reference each time, not from the last edit.
- Reported: identity does not carry into video on its own. The video tile needs the reference too.

## GPT Image family (`gpt-image-2`, `gpt-image-2-5`)

No production evidence on NEUKO's account. All **reported**, from the vendor's prompting guide.

- Say what the output is and how it is framed first. For a complex image, use labelled sections: scene, subject, details, constraints.
- Describe what is visible: materials, light, colors, medium.
- People: body framing, gaze, pose, and how they touch objects.
- For realism, ask for an unposed, unretouched photograph and describe skin, fabric and natural light. If results look overly cinematic, ask for an unstyled real moment.
- Several inputs: give each a number and a role (subject, clothing, background), and say how they combine.
- Edits: name the one thing to change, then list what must stay fixed: identity, geometry, layout, light, camera angle, surrounding objects. One change per edit. Restate the constraints every time, because repeated edits drift.
- Character across scenes: fix outfit, proportions and palette in a reference, change only place and action, and add "do not redesign the character" and "no text".
- Text: quote the exact words, say where they go and how many times, and add "no extra text". Check spelling in every output.
- A cutout: ask for a transparent background and check the result has one.

## Nano Banana 3 (tile id to confirm)

Announced 2026-12-08. **Reported** (vendor launch posts): keeps characters recognizable across scenes, holds style across a set from several references, splits images into layers, makes transparent backgrounds, recolors by hex code, native 1K and 2K with upscaling to 4K and 8K.
Unconfirmed: reference count, aspect ratios, model id. Until the tile states them, plan for the Nano Banana Pro limits (up to 5 character, 6 object and 3 style references) and read the tile's own rules.

- Make sheets at native 2K. Upscale only final picks: 4K and 8K are upscales, not new detail.
- Use transparent cutouts for prop, weapon and vehicle references.
- Use hex recolor for colorway and light variants of an approved still.
- Start a fresh session per sheet and re-attach the canonical references; long edit chains drift.

## GPT Image 2.6 (Sunburst, Flare; tile id to confirm)

**Reported** (vendor): Sunburst gives more consistency across edits at medium or high quality; Flare is faster. `complexity` defaults to high, and high can add unwanted changes, so lower it for small edits. Masks are prompt-based and imprecise.

- Sunburst for canon sheets, Flare for drafts.
- Reference cap unconfirmed.

## Anime sheets on any image tile

- One source portrait: pick one of about four candidates and discard the rest. A second source face leads to drift.
- Style block: one fixed sentence in every image and video prompt ("2D anime cel animation, clean black lineart of uniform weight, flat two-tone cel shading, limited palette"). Never edit it per shot.
- Flat neutral grey, even shadowless light, nothing in the hands, no text, margins for cropping.
- Separate sheets per outfit or form. Never mix wardrobe in one sheet.
- Close-up panels for scars, trims and emblems. Call out the hair part side and which side a scar or earring is on, and check every output for mirroring.
- Characters one tone brighter than backgrounds, so they read on a phone.
- Light variants (day, dusk, night, interior): edit the approved still to change only the light, then approve once.
- Regenerate rather than hand-fix. Log each recurring defect as a reject check.

## Choosing between image tiles

Route by the job (`references/models.md`). When two tiles fit a reference that the whole piece depends on, make the lead character on both from the same prompt and keep the one that looks like a specific person in specific light. Record the result with `journal_add`.
