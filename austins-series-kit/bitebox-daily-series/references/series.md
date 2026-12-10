# Series: making a daily serialized show

Read this before any work on a series: before the bible, before each episode. It wraps the steps of the `bitebox-creator` skill in the series loop. Outputs: the writer's bible, `ledger.md` and one folder per episode (formats in `series-worksheets.md`).

Sources: studies of series bibles, microdrama scriptwriting and shonen craft done for Break Free (December 2026). Lines tagged **Break Free** are austin's calls for his show: keep them as defaults or change them for yours.

## Contents

- What a daily episode is
- Two bibles, one source
- Canon tiers
- The episode boundary is a merge point
- The vote loop
- Shape of a season
- The episode loop
- The daily routine
- Bench probes before the pilot
- Episode tests

## What a daily episode is

A feature film sliced for a thumb, released one slice a day. The viewer can leave with one swipe, arrives a day after the last episode with a fuzzy memory, and decides within seconds whether to stay.

- **Length.** A 90 to 120 second main path, 8 to 12 clips. Each branch adds 10 to 30 seconds.
- **Shape.** Hook (0 to 3 s), setup, one turn, escalation, the fork, the cliffhanger. Something changes every 15 to 30 seconds (`bitebox-creator`'s `references/story.md`).
- **One fork.** One branching decision per episode (Break Free). It is the end-of-episode vote. Non-branching Target Overlay taps are allowed elsewhere.
- **Faces.** Two to four per episode, even when the season cast is bigger.
- **Opens** on the last episode's final image and line, then a consequence by about 5 s. Episode 1 opens inside the conflict.
- **Ends** on a cliffhanger that opens a new problem, and on one canonical state.

## Two bibles, one source

A daily branching show needs two documents.

1. **The writer's bible** (yours). Rules, characters, powers, places, props, the season projection, arcs, the canon and state table, the choice ledger, open hooks and a change log. It is the source of truth. Template: `series-worksheets.md`.
2. **The Bitebox series bible** (`bitebox-series-bible/v1`). A strict control sheet that the platform approves and enforces: logline, premise, audience, one-line tone and look, cast name and role pinned to cast-library versions, places as name plus one line, interaction ranges, one line per episode, allowed models, budget and hard no's. It refuses every other key. It is a projection of the writer's bible: generate it, never hand-edit it.

Rules for the Bitebox bible:

- Approval is pinned to the exact draft. Any edit voids it and needs approval again. So write the whole arc's projection (20 to 30 episode lines) up front, approve once, and re-version only at arc boundaries. Keep the changing detail in the writer's bible.
- Once enforced, it refuses any model it does not list. Add `happy-wan` and other premium tiles with a reason before routing shots to them (`bitebox-creator`'s `references/models.md`).
- **Break Free skips the Bitebox bible.** Its validator requires 3 to 4 choice points per episode and Break Free runs one fork, so the series runs on the writer's bible alone. Without a Bitebox bible there is no `model-not-in-bible` gate, so HappyWan and other non-H3 tiles run with no premium entry (checked with `generate_quote`, 2026-12-10). The notes on the Bitebox bible stay as reference in case this changes.
- The flow and the tool calls are in `bitebox-creator`'s `references/build.md`.

Character look and voice live in the cast library (`cast_save`: up to 8 stills per version, look notes, a voice id). Places and props have no versioned slot: store them in the cast library with `loc-` and `prop-` prefixes (`bitebox-creator`'s `references/direction.md`).

## Canon tiers

Tag every fact in the writer's bible with one tier:

- **Hard canon**: true on every path, forever (world rules, backstory, core personality).
- **Bottleneck canon**: true on every path from episode N on (the result of a canon vote, an injury, a death).
- **Branch state**: true only on one path inside one episode. It dies at the episode's end.
- **Open**: deliberately undecided until the story needs it.

Store relationships as ordered stages (stranger, ally, trusted, or hostile), not piles of yes/no flags. Character death is the biggest cost multiplier for video, because it changes the cast and the reference set in every later shot: converge it, or give each mortal character a function another character can inherit.

Hidden truths the audience must not see yet go in the lore vault, a separate section that is not read while writing ordinary episodes, so they do not leak into scripts early.

## The episode boundary is a merge point

The player has no memory across Files, so:

- Every episode starts from one canonical state and ends on one canonical state. Choices change how the episode gets there, who saw it and what the viewer knows.
- Each choice pays off inside the episode, visibly, within 5 seconds.
- No later episode depends on what one viewer chose. Consequences travel forward only through the viewer's own memory, or through the audience vote.
- The `reconvergence` line in the Bitebox bible says this in one sentence: "Every episode reconverges to one canonical end state before the cliffhanger; choices change how we get there, who saw it, and what the viewer knows."

## The vote loop

The episode's fork is a Choice Overlay near the end that also counts as a vote. Each option plays a short payoff clip, so every viewer gets their consequence today, and both payoffs land on the same final cliffhanger image. `analytics_paths` counts visits to each payoff clip. The majority shapes tomorrow. Mechanics and rules for every vote: `bitebox-creator`'s `references/interactive.md`, "The fork as a vote".

**Cadence** (Break Free: hybrid):

- **Steering votes** on most days: the method, the tactic, who is in the scene, a line. Tomorrow plays differently and the story converges anyway.
- **Canon votes** about once per arc, at the arc climax: mercy, loyalty, paying a power's price. Both outcomes outlined before the vote opens; the vote announced in the moment; the losing side gets a nod later.
- About 70 to 80% of all choices cheap (steering, nods), one high-stakes choice per arc (the `shonen-serial` skill).

**Turnaround** (Break Free):

- Steering vote: make both versions of tomorrow's opening ahead of time (usually the first one or two clips differ), read the tally at a fixed hour, publish the winner.
- Canon vote: allow a two-day gap between the vote and the episode it changes, so the winning branch can be written, generated and reviewed one paid run at a time.
- Keep a showrunner override for an outcome that would break production.

**Telling the audience.** Publish the split when it helps ("62% spared him"). Refer to what "most of you" chose in later episodes. For a serial, the community is the memory.

## Shape of a season

- **Blocks of about ten episodes.** Each block ends on a bigger cliffhanger. The strongest cliffhanger and the first truly consequential canon vote sit around episode 10, after cheaper votes have taught viewers that their vote registers.
- **Pilot block (episodes 1 to 3).** The wrong or humiliation, the refusal to quit, the first win, the first vote.
- **First reversal by episode 3 to 5.** No surprise by episode four is a bad sign.
- **Payoff cadence.** A small payoff every episode, a reveal every 3 to 5 episodes, a big payoff around every 10.
- **Arcs** rotate type (training, tournament, rival, rescue, mystery) and run a known number of episodes (the `shonen-serial` skill).
- **Cap.** The Bitebox manifest holds 100 episodes, about three months of daily release. Plan seasons, or a new project, before that.

## The episode loop

For each episode, inside steps 0 to 10 of the `bitebox-creator` skill:

1. **Read** (about 10 minutes): the bible front page, the previous episode's end-state snapshot, the open-hooks list, the episode map rows for this episode and the next six.
2. **Decide the end first**: the canonical end state, the cliffhanger type (different from the last two), which hooks this episode pays and which it opens, and the vote (steering or canon, both outcomes).
3. **Write** concept, world, branch map and script in the episode folder. Pull character appearance text and cast versions for the right forms.
4. **Gate A** with the series lens (`bitebox-creator`'s `references/review.md`). Stop and walk the person through the concept and branch map before any paid run.
5. **Generate, build, Gate B and Gate C** as for any piece. Gate B compares frames with the original reference library, not the last episode.
6. **Publish** (creator's click), then the after-publish update.

## The daily routine

- **After publish (10 to 15 minutes).** Append to "established on screen". Update the state table's current values and the continuity log's closing state. Write the choice ledger rows. Update open hooks (paid, opened, abandoned). Add any newly approved assets to the reference library. Write the change-log line. Save the manifest with the new release.
- **At the vote's fixed hour.** Read `analytics_paths`, record the tally in the choice ledger, mark the canon outcome, and pick the version of tomorrow's opening.
- **Weekly.** Firm up the breakdown about a week ahead; keep the season projection loose. Read path data (drop-offs per node, completion) and note what to fix.
- **About every 10 episodes.** Review the block: which choices drew votes, where viewers dropped, which side character to promote, and whether the arc needs a fix (a new rival, a format change, a sharper villain).
- **At arc boundaries only (if the show uses a Bitebox series bible).** Regenerate it from the writer's bible, bump the version, and run the approval flow. Re-check the live node list, option ranges and approval status.

## Bench probes before the pilot

Run before the first paid episode, at 480P and 5 s where the tile allows, one paid run at a time, the total quoted first, with the person watching (not run yet as of 2026-12-10). Log every result with `journal_add` and in the cards.

1. HappyWan: a dialogue shot with a `Sound:` line ending "No music" vs no sound line (does music appear?).
2. HappyWan: an anime close-up with vs without "No subtitles, captions or speech bubbles" (does it draw bubbles?).
3. HappyWan: quote the same job with audio on and off (free).
4. H3 Max: the same cel still as a first frame vs as a reference on `h3-max-reference` (which holds the 2D look?).
5. Twins: one view vs front plus back of one character, on `happy-wan` and `h3-max-reference`.
6. Voice: the same voice anchor as the audio reference across three separate clips (does the voice hold?).
7. Battle cry: a yell from the speech tile laid over the shot vs asked of the video tile.
8. 2D motion: "animated on twos, held poses" on each tile (does it default to smooth motion?).
9. Music tiles: one cue from the shared style sentence on two or three music tiles (which does the soundtrack best?).
10. Resolution: one H3 Max dialogue prompt at 480P then 768P (does the line change?).

## Episode tests

An episode's `concept.md` is done when all are true:

1. The last beat, the cliffhanger type and the canonical end state are written first.
2. The cliffhanger opens a new problem, and its type differs from the last two episodes.
3. The opener replays the last image and line and shows a consequence by about 5 s (or, for episode 1, opens inside the conflict).
4. Something changes every 15 to 30 seconds; one small thing pays off.
5. One fork, placed after the stakes are clear, with both options costing something, a payoff clip each, and no option that flips the hero's core.
6. Every path ends on the canonical state, and nothing later depends on one viewer's pick.
7. Every fact used is in the ledger, or the episode adds it.
8. Producible: two to four faces, four or fewer locations, references for everyone on screen, and it fits the profile.
