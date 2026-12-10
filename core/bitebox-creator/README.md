# bitebox-creator

For the people who install and maintain this skill. The agent starts at `SKILL.md`.

## What's in the folder

```
SKILL.md              the steps in order, three review gates, stop signs
profiles/             one team's limits, kept apart from the craft
  open.md               the default: nothing ruled out
  TEMPLATE.md           how to write your own
references/           the craft, one file per step, opened only when needed
  story.md              premise, hook, shape, time budget, endings and cliffhangers
  dialogue.md           lines people would say, and getting a model to say them
  staging.md            map, clock, who is where, who knows what, props, joins
  interactive.md        Bitebox's interactive tools and how to use each well, votes included
  direction.md          look, camera, character and reference design, soundtrack
  models.md             choosing a model for each job, with no favorite
  prompting.md          how to write and repair a prompt on any model
  build.md              assembling through the Bitebox MCP server, series tools included
  review.md             the fault list and the three gates
  worksheets.md         formats for the seven working files
  worked-example.md     one short piece taken from concept to prompts
cards/                per-model guidance, every claim labelled by evidence
  happy-wan.md  minimax-h3.md  kling.md  seedance.md  image-models.md  audio.md
  unfamiliar-model.md   the procedure for any model with no card
evals/
  briefs.md             eight paper briefs and how to score them
```

## How it's built

- **One entry point.** A single short `SKILL.md` names the exact reference to open at each step, so the agent reads the right page at the right time and nothing else.
- **Core and overlay.** Everything in `references/` and `cards/` holds for anyone making Bitebox content. One team's limits live in a profile. A kind of show lives in its own skill (see `austins-series-kit/`).
- **Gates, then guidance.** Story logic, dialogue, continuity and interaction design are hard gates: a fault fails the review. Model behavior is guidance with evidence labels, because models change.
- **Live platform over written platform.** The agent reads the node list and the model catalog from the MCP server every session and trusts those over this folder.

## Keeping it true

- **Cards.** When a production or a test shows something new about a model, add it to its card with its label and the date. When a new model ships, run `cards/unfamiliar-model.md` and write its card.
- **Snapshots.** The platform section at the top of `references/interactive.md` and the catalog in `references/models.md` are dated. Refresh them when nodes or models change.
- **The fault list** in `references/review.md` grows from real notes. When a reviewer catches something the list missed, add a code for it.
- **Test after every edit.** Run the briefs in `evals/briefs.md` and compare fault counts with the last run.
