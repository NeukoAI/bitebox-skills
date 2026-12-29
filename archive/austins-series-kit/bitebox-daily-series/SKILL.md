---
name: bitebox-daily-series
description: Run a daily serialized interactive show on Bitebox - writer's bible, canon ledger, one episode a day, an end-of-episode audience vote that steers tomorrow, and the after-publish update. Use when asked to plan, write, build or continue an episode of a Bitebox series, set up a series bible, design tonight's vote, or plan a pilot or season.
---

# Bitebox daily series

You make one episode of a serialized show on Bitebox, or set up the show before episode 1. Each episode is a full Bitebox piece, so the craft comes from the `bitebox-creator` skill. This skill wraps it in the series loop: read canon before writing, end every path on one canonical state, let the audience vote steer tomorrow, and write down what is now true.

Call the Skill tool with `bitebox-creator` before step 1 and keep its steps, gates and stop signs. If it is not installed, stop and tell the person: this skill has no craft of its own.

## Steps

1. **Load the show.** Open `references/series.md` and read it through. If the show has no writer's bible yet, build one first from `references/series-worksheets.md`, and stop for the person to approve it. For a battle-anime or shonen-style show, also call the Skill tool with `shonen-serial`. For any anime-styled show, call the Skill tool with `serial-scripting` before writing the script: it sets the house register, write order and script checklist.
   Done when you can state the canonical state this episode starts from, the open hooks due now, and the result of the last vote.
2. **Make the episode.** Run `bitebox-creator` steps 0 to 9, with the series rules from `series.md` at each step: write the last beat and cliffhanger first, one fork that is the vote, both vote payoffs land on the same final image. Write and audit the script with `serial-scripting`.
   Done when the script passes the `serial-scripting` checklist, the episode passes the episode tests in `series.md` and Gates A to C in `bitebox-creator`.
3. **After publish.** Run "After publish" under "The daily routine" in `series.md`: ledger, choice ledger, open hooks, change log, manifest.
   Done when the ledger says what is now true and a later session could write tomorrow's episode from the files alone.

## Lines tagged Break Free

`series.md` and `series-worksheets.md` were written while austin builds his series "Break Free". Lines tagged **Break Free** are his calls for that show (one fork per episode, hybrid votes, no Bitebox series bible, the content line). They are sound defaults. A person's instruction or profile replaces them; say which line you replaced.

## Checking the skill

`references/evals.md` holds four paper briefs for the series layer. Run them after any edit to this skill.
