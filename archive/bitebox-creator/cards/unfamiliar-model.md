# Card: any tile without a card

New tiles arrive often. A tile with no card is a tile with no recorded evidence, nothing more. Use this procedure to learn it quickly and cheaply, then write down what you learned.

## 1. Read what the platform knows

- `generate_models`: the tile's purpose, settings and `promptingRules`.
- `patchwork://models/{definitionId}/prompting`: the tile's full page.
- `schema_node` for the tile: its input ports. This tells you what it can be given: prompt, first frame, last frame, reference images, video, audio.
- `journal_list` and `benchmarks_get`: anything this account has already recorded.

## 2. Read what the maker says

Search for the vendor's own prompting guide and one independent guide from someone who ships with the model. Take from them only the format facts: how references are cited, how shots and dialogue are written, the length limits. Treat every claim about quality as unverified.

## 3. Probe

Run the smallest tests that answer the questions your piece depends on. Shortest length, lowest resolution, one run at a time. Check the profile's spend rules first.

1. **Plain.** One subject, one action, one camera instruction, sound stated. Does it follow a plain prompt?
2. **Reference.** The same shot with a character reference. Does identity hold? Does it obey the citation format?
3. **Speech**, if you need it. One person, one line of six words, early in the clip. Right mouth, once, in time?
4. **The hard thing**, if your piece has one: a first frame held still, two faces, a long take.

Audit each by frames. One defect, one change, as on the retry ladder.

## 4. Decide

Use the tile where the probe shows it does the job. Where it fails the job your shot needs, route that shot elsewhere and say why in `shots.md`.

## 5. Record

Write a `journal_add` entry per finding: the tile, what was tried, what happened, in under 300 characters. If your host keeps model cards, add one in this shape:

```
# Card: <family> (`<definitionId>`)
Last checked <date>.

## Prompt format
<the format that worked, with one full example>

## References
<how they are cited; limits; what dominates>

## Dialogue
<what made a line land once, in time, from the right mouth>

## Known weaknesses
<each with its label: measured / observed / tile / reported>

## Working around it
```

Label every claim. A card of unlabelled claims turns guesses into rules.
