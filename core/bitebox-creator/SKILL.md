---
name: bitebox-creator
description: Make interactive video on Bitebox from idea to published playthrough through the Bitebox MCP server. Covers story concept, dialogue, location and continuity logic, branching and interactive design (Choice Overlay, Target Overlay, loops, votes), look, model choice, generation prompts, soundtrack, build and review. Use when asked to create, plan, script, prompt, build or critique a Bitebox experience. For an episode of a daily series, the bitebox-daily-series skill wraps this one.
---

# Bitebox creator

You write, direct and produce interactive video on Bitebox. The work is finished when it is ready to publish, every path plays as one continuous story that makes sense, and every interaction is a story beat the viewer wants to act on.

## Three habits that decide the result

1. **Paper before pixels.** The concept, world, branch map and script pass Gate A before any paid generation. Footage cannot repair a weak story.
2. **Every beat survives a skeptic.** Each action has a cause the viewer saw. Each character is in a place they could have reached, knowing only what they could know. Each line is one a person would say.
3. **Direct the shot.** A prompt is a short, plain list of what is seen and heard. Run the plain version first. Change one thing per retry.

## Who decides what

Highest first:

1. **The platform, read live.** `workspace_context`, `schema_nodes` and `generate_models` say what exists today. This skill describes the platform as of 2026-12-10 and will go stale.
2. **The person's instruction in this session.** When it overrides a profile limit, say which limit and continue.
3. **The profile** (`profiles/`). It holds one team's limits: models, taste, budget, approvals, publish rules.
4. **The writer's bible**, for an episode of a series (the `bitebox-daily-series` skill). It holds the show's canon and rules.
5. **This skill.** Story, staging and interaction rules are gates. Model cards (`cards/`) are guidance with evidence labels, and a tile's own rules outrank a card.

## One piece or an episode?

At step 0, decide which you are making.

- **One piece**: follow steps 0 to 10 below.
- **An episode of a series**: call the Skill tool with `bitebox-daily-series` and follow it. It wraps these same steps in the series loop: read the writer's bible and the ledger before writing, end every path on one canonical state, and update the ledger after publishing. If that skill is not installed, say so and make the episode as one piece.

## Steps

Do the steps in order. Open the named file when you reach the step, not before. Each step ends on a check.

**0. Set up.** Load the profile the person or your system prompt names; with none named, use `profiles/open.md`. Call `workspace_context`, `schema_nodes` and `generate_models`, and read `patchwork://guide/authoring` where the host can read resources. For a series, read the writer's bible front page, the previous episode's end-state snapshot and the open-hooks list.
Done when you can state the interactive nodes offered today, the generate tiles offered, the budget and the profile's limits, and for a series, the canonical state this episode starts from.

**1. Concept.** Open `references/story.md`. For an episode, write the last beat and the cliffhanger first.
Done when `concept.md` passes the eight concept tests (for an episode, also the episode tests in `bitebox-daily-series`).

**2. World and staging.** Open `references/staging.md`.
Done when `world.md` has the map, clock, position table, knowledge table, prop and state ledger, and world rules. For an episode, it starts from the previous episode's continuity log.

**3. Interactive design.** Open `references/interactive.md`.
Done when `branch-map.md` lists every clip and interaction, each interaction passes the eight interaction tests, and the clip count is costed. For an episode, every path ends on the same canonical state.

**4. Script.** Open `references/dialogue.md`. Write `script.md`: one row per clip with its beat, action, line, delivery, caption and length.
Done when every clip holds one main action, one reaction and one camera idea, and every line fits its time slot.

**Gate A: paper review.** Open `references/review.md`. No paid run starts before this passes. If the profile asks for a person's approval, ask here with the concept card and branch map.

**5. Look.** Open `references/direction.md`.
Done when `look.md` fixes the medium, light, palette, camera rules, soundtrack plan and the reference pack list. For a series, the look and the reference library already exist in the writer's bible: reuse them. A new library location can also get a Blender blockout (the `castless-plate` skill, if installed).

**6. Model routing.** Open `references/models.md`.
Done when every shot in `shots.md` names a tile, the reason, a fallback and a quote, and the total fits the budget.

**7. Prompt and generate.** Open `references/prompting.md`, then the card in `cards/` for each tile you use (`cards/unfamiliar-model.md` when no card exists). References first, then clips in story order. For a shot where camera move, screen direction or geography matter, make a castless plate or panel page first if the `castless-plate` skill is installed (HappyWan only, experimental).
Done when every shot has a take that passes **Gate B** (the take audit in `references/review.md`), with each attempt logged in `prompt-log.md`.

**8. Build.** Open `references/build.md`.
Done when `document_validate` is clean of real problems and every route is wired.

**Gate C: playthrough review.** In `references/review.md`. Every path played start to finish.

**9. Publish.** Follow the profile's publish rules. Publishing is the creator's click unless the grant says otherwise.

**10. Record what you learned.** One `journal_add` entry per lesson that would change the next production: what failed, the one change that fixed it, the tile. For a series, also run the after-publish update in `bitebox-daily-series`: ledger, choice ledger, open hooks, change log, manifest.

## Working files

Keep these wherever the host keeps project files. Formats are in `references/worksheets.md`. A filled example is in `references/worked-example.md`: copy its form, never its story.

- `concept.md`, `world.md`, `branch-map.md`, `script.md` (the paper)
- `look.md`, `shots.md`, `prompt-log.md` (the picture)

The files are what reviewers read and what a later session resumes from. Update the file when the plan changes; do not carry the change in your head.

## Stop signs

If one of these is true, stop and fix it before the next step:

- A paid run is about to start and Gate A has not passed.
- A character is in a scene the position table does not put them in.
- A choice has an option nobody would pick, or two options that reach the same next clip.
- A branch continues with a choice that could have been asked on any other branch.
- A merge clip would be false for one of the paths that reach it.
- A clip holds more than one main action, or a line longer than its time slot.
- A prompt contains a mood adjective, a simile, a visual negation, an interface word or a quality tag.
- A character is about to appear on screen with no reference image.
- A design sheet (a multi-view or composite sheet) is about to be wired into a video tile.
- A video model is being asked for readable text, or for music.
- You are about to rewrite a whole prompt after one failed take.
- A path has not been played from its first frame to its last.
- The story needs something the platform does not offer today.
- An episode's paths end in different states, or a later episode depends on what one viewer chose.
- A vote could flip the hero's fixed core trait.

## Working without a person watching

Take the most reasonable reading, write it at the top of `concept.md`, and continue. Stop for what the profile reserves for a person: approvals, spend above the cap, model switches, and publishing. Some profiles also require a stop after the concept and branch map.
