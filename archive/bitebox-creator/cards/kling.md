# Card: Kling (`kling-3`, `kling-omni`)

Last checked 2026-11-13. Evidence labels are defined in `references/models.md`. The tile's own rules outrank this card.

`kling-4` appeared on production by 2026-12-10 and has no card: run `unfamiliar-model.md` before using it. In a series with an enforced Bitebox bible, it is a premium model and needs a listed reason.

This account has **no production evidence** for Kling yet. Everything below is **tile** or **reported**. Run the probe in `unfamiliar-model.md` before building a piece on it, and record what you find.

## What the tiles say

`kling-3`:
- Sound on by default. Several shots in one clip. 3 to 15 seconds.

`kling-omni`:
- A prompt alone runs text-to-video.
- A first frame, a last frame or reference images run reference-to-video.
- A source clip runs a video edit. The output keeps that clip's length (3 to 15 s) and the quote charges that length.
- Up to 4 cast or style stills go in `imageUrls`, cited in order as `@Image1`, `@Image2`. They combine with a first and last frame. They do not combine with a source clip.
- The source clip goes in `videoUrl`. Stills for an edit go in `imageUrl` or `endImageUrl`.
- Sound is off by default. Turn it on when the clip needs it.

An older team note (2026-10-15) recorded that the MCP route then took only first and last frames. The tile now lists reference stills. Trust the live quote.

## Prompt shape (reported, from the vendor-channel guide)

- Write scene direction in sentences: setting, sound and light first, then subjects and their actions in order.
- Define each character, object and place early, and keep the wording identical across shots.
- State camera behavior over time: tracking, following, holding.
- Multi-shot: label each shot and give its framing, subject and motion. Up to six shots in one clip.
- From an image: treat the image as the anchor for identity and layout, and describe only how the scene changes.
- Longer clips need progression: how actions unfold and how the camera responds.

## Dialogue (reported)

- Give each speaker a unique fixed label, such as `[Character A: grey-haired man in a tan jacket]`. No pronouns in place of labels.
- Describe the speaker's action before the line.
- Give each speaker a voice description: "raspy, deep voice", "clear, quick voice".
- Mark a change of speaker with a linking word such as "Immediately," or the speech merges.
- Two-person dialogue holds in beats of 6 to 8 seconds. Longer pushes break it.
- Long lines come out compressed. Keep to about 12 words per 5 seconds.
- Three or more distinct characters are weaker on Omni than on the numbered model.

## Where it may fit

- `kling-omni` with a source clip is one of the few video-edit routes in the catalog: a fix to an existing take without regenerating the performance.
- `kling-omni` with first and last frames suits decision holds and joins.
- `kling-3` multi-shot suits a short scene with coverage in one run.

Each of these is a hypothesis until a take on NEUKO's account confirms it.
