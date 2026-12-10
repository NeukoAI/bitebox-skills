# Interactive design on Bitebox

Read this after the world is built. Output: `branch-map.md` (format in `worksheets.md`).

The bare minimum on this platform is a film that stops twice to ask "left or right". Your job is the opposite: a story where the viewer's hand is part of how it is told, using the full set of interactive tools, each one where it fits.

## Contents

- Read the platform first
- What each tool means to the viewer
- The eight interaction tests
- Choices worth making
- Choices to cut
- Structure and branch cost
- When to merge
- The tools, one by one
- Episodes and the vote loop
- Patterns that combine tools
- Rhythm
- Staging the decision moment
- Labels
- When the platform gains memory
- Done when

## Read the platform first

Design with what is offered today. Call `workspace_context` and read `nodeFlags.offeredDefinitionIds`, then `schema_node` for each interactive node you plan to use.

As of 2026-12-10 on production:

- Storyline nodes offered: Choice Overlay (`choice-overlay`), Target Overlay (`hotspot`), Parallel Choices (`parallel-choices`, older; leave it out of new work).
- Toolbox nodes that touch the story: Transition (`fade`), Set (`set`). Router (`router`) shares one input with many nodes; it is a wiring helper and does not route the story.
- **No longer offered: Timestamp (`timer`).** Nothing cuts out of a clip at a set time. To leave a clip early, cut the file yourself and upload the shorter clip (`build.md`).
- Not offered: a node that branches on a saved value. Set can record what a viewer did, and nothing can read it back to change the route. **The player has no memory you can branch on**, inside an episode or across episodes.
- Not offered: generation during play. Every clip a viewer can reach exists before publish.
- Custom nodes: a few exist on some accounts in test tier (package developer mode). Before using one, read its schema and decide what it means to the viewer, as with any other tool. A profile may rule them out.

If the list has changed, the list wins. See "When the platform gains memory".

## What each tool means to the viewer

- **Choice Overlay**: the character stops to decide, and the viewer decides for them. Time holds, or presses.
- **Target Overlay**: the viewer reaches into the scene and touches a thing. It is physical and immediate.
- **No tap**: hesitation. The world moves on without asking. On Bitebox, doing nothing is always an available move, so design what it means.
- **Back**: the viewer steps back along the choices they took. It is theirs to press, with no wire.

Pick the tool by what the moment is. A decision between two courses of action is a Choice Overlay. Grabbing, noticing, dodging, opening or pointing at something is a Target Overlay.

## The eight interaction tests

Every interaction in the branch map passes all eight:

1. **Want.** A real viewer would pick each option. Both tempt, or both cost.
2. **Difference.** Each option leads to a different next clip, and the viewer sees the difference within 5 seconds.
3. **Informed.** The viewer has seen and heard what they need to choose. The key line or image lands before the options show. They do not know the outcome.
4. **True to character.** This person could do each option, given what they want and know.
5. **Born here.** The interaction comes from this moment on this branch. It could not be pasted onto another branch.
6. **Placed.** It comes at the end of a beat, in a held moment, with at least 3 seconds to decide, and nothing important under the bottom quarter of the frame.
7. **Idle answered.** You have decided what happens if nobody taps, and that route is a complete, intended path.
8. **Offered.** The platform can do it today.

## Choices worth making

- **Dilemma.** Two goods, or two costs. Take the gold or carry the child.
- **Risk or safety.** The fast road past the danger, or the slow road around it.
- **Trust.** Believe the stranger or not.
- **Loyalty.** Side with one person against another.
- **Method.** Talk, force or stealth. Each needs its own footage.
- **Sacrifice.** What to give up to keep going.
- **Curiosity.** Look inside, or keep moving.
- **Timing.** Now, or wait for a better moment that may not come.
- **Voice.** What to say. Use it when the reply changes what the other person does.

## Choices to cut

- Move on or do nothing: "Walk forward" / "Stay". One option is the story and the other is its absence.
- Yes or no to the plot: "Open the door" / "Don't", where "Don't" leads nowhere.
- The right answer and the stupid answer.
- A blind pick: left or right with nothing to tell them apart.
- A choice the story takes back: "You can't do that. Pick again."
- A cosmetic pick dressed as a weighty one, where both options reach the same clip.
- A moral quiz where one option is plainly the approved one.
- A choice about something the viewer has not been shown.
- A choice that interrupts the middle of an action.

## Structure and branch cost

Every reachable clip is generated and paid for. Count before you write.

Known shapes, with what they cost at three decisions deep:

- **Full tree** (every choice forks, nothing merges): 15 clips, 8 endings. Each replay is new. Cost doubles per level. Use it for very short pieces, two or three levels, where replaying is the point.
- **Gauntlet** (one spine, side exits to short endings): about 7 clips. Cheap. The risk is a guess-the-right-answer feel. Make the side endings rewards, and make the "wrong" option tempting.
- **Branch and bottleneck** (paths split, then rejoin at key beats): 9 to 10 clips, 3 or 4 endings. Good value. With no memory in the player, a rejoin erases the difference between paths, so pay each choice off before the rejoin.
- **Sorting** (an early choice sends the viewer down one of two or three separate tracks): each track is its own short film. Strongest replay. Each track needs its own decisions.
- **Hub** (a place the viewer returns to, with things to try): fits investigation. With no memory, the hub cannot mark what has been seen, so keep hubs small and give them a way out.
- **Loop** (the story returns to an earlier clip): allowed, as long as the loop passes through a clip. Fits retry-after-failure and time-loop stories.

Spend saved clips on longer, better paths. Do not spend them on more endings.

Sizes that work for a standalone piece: 3 to 5 interactions on a path. 3 to 6 endings. The first interaction within 15 seconds.

For a daily episode: one fork per episode, placed at the end of a beat after the stakes are clear, the cliffhanger vote. A non-branching Target Overlay "notice" tap can come earlier if it costs nothing. Count the season, not the episode, against the 3 to 5 guidance. Endings are per season; each episode reconverges.

**The viewer is the memory.** The player forgets, the viewer does not. Stories built on that need no state: a time loop where each pass teaches the viewer something to use on the next; a mystery where a detail seen on one path explains a choice on another; a hidden target that only someone who has seen an ending knows to tap.

## When to merge

Merging two branches into one clip saves generations. It is optional. Decide for each pair of branches:

Merge when all three are true:

1. Both branches end in the same place and time, with the same people, costume, props and knowledge, or the merge clip can hide the differences for everyone (`staging.md`, "Joins and merges").
2. The choice has already paid off inside its own branch. The viewer saw what their pick did.
3. The merge saves two or more clips.

Keep the branches apart when the viewer will expect the choice to matter later: a death, a betrayal, taking the money. If you cannot afford separate tails, move that choice later, after the last merge, so no ending pretends to depend on a choice the player forgot.

After any merge, the next interaction must make sense to every viewer arriving. If the natural next choice differs by path, the paths are not ready to merge.

Every branch earns its own decisions. A branch that continues with the same choice its sibling got is one branch drawn twice.

## The tools, one by one

### Choice Overlay

- Two or three options. Use three only when the third is as real as the other two. The node takes at most three (`add-option` stops at 3), even though the Bitebox series bible validator accepts a range up to 4.
- Labels show up to 22 characters.
- The options show during the active window on the owning clip. With no end set, the window is the whole clip. Set the window to the held moment at the end once the clip's length is known (`choice_add` with `windowMs`, or `/props/active/startMs` and `endMs`).
- Idle default: `autoplayDefault`. `fixed` takes one named option. `audience` takes the most-picked option once enough viewers have chosen. Set a fixed default on the option that keeps the story moving. A default that leads back to an earlier scene makes a passive viewer loop.
- Window length is a storytelling control. Five or six seconds for a decision that deserves thought. Three for pressure. Never under 2.5.
- Every option wired. An unwired option is a dead end the viewer can tap.

### Target Overlay

A timed, tappable region on a clip. It has a position and size, an active window, optional keyframes so it follows a moving thing, an optional marker image or video, and an optional hit area from a region. If nobody taps, the clip plays on to its own next scene. A clip can own more than one.

Story jobs it does better than a button:

- **Act.** Grab the keys, hit the alarm, catch the falling glass. The viewer does the thing with their thumb.
- **Notice.** Something in the frame matters and the character has not seen it. A tap makes them look. No tap, and they miss it.
- **Window.** A chance that exists for two or three seconds during an action: the guard looks away, the door is still swinging. Tap in time or the moment passes.
- **Inspect.** Tap an object to see it closely in a short side clip, then return.
- **Secret.** A target with no marker. It rewards the attentive viewer and the replaying one. The untapped path is the main path and is complete.
- **Track.** A moving target: pick the right figure in a crowd, follow the cup with the coin.

Rules:

- The thing must sit where the target is for the whole active window. Lock the camera on that clip, or keyframe the target to follow it. Measure positions from the frames of the final take, never from the prompt.
- Choose a model input that fixes composition for these clips: a first frame or a reference still (`models.md`).
- Size the region for a thumb. Add hit slop. Small, fast targets fail on phones.
- The viewer needs an invitation: the object is lit, moves, makes a sound, or carries a marker. The exception is a deliberate secret.
- Teach the mechanic once in a safe, generous moment before using it under pressure.
- A target that only means "continue" is a button in disguise. Cut it.
- Automated watch-through may not drive every interaction type. Check its notes, and prove target paths with `playthrough_simulate` and Preview.

### Leaving a clip early (no Timestamp)

The Timestamp node is no longer offered (2026-12-10). Edit nodes are skipped by the player. So:

- To end a clip at its best frame, cut the file locally and upload the shorter clip (`build.md`).
- To interrupt a line with the thing that interrupts it, cut the clip at that frame in the edit and start the next clip on the interruption.
- A Target Overlay window still pairs with the clip playing on: the tap is one outcome, no tap plays the clip to its end and on to its next scene.

### Transition

A fade between scenes. Use it to mark time passing or a change of place. A dip through black with the sky changed on the far side reads as "later". Do not use it to hide a join that does not match.

### Set

Saves a value for this viewer and continues. Nothing offered today reads it to change the route. Do not build a story that depends on it. Use it only if the profile asks for it.

### Loops and Back

- A story wire may point back to an earlier clip. The loop must pass through a clip.
- **Retry.** A failure ending wires back to the last decision. Failure becomes cheap and the viewer tries again.
- **Hub return.** A side clip wires back to the hub clip. Expect the hub clip to replay from its start, so keep it short (3 to 5 seconds) and confirm the behavior in Preview.
- Back belongs to the viewer and returns along the choices they took. A side clip with no route out is an ending the viewer can step back from.

## Episodes and the vote loop

A series is one project with one File per episode. The full series rules are in the `bitebox-daily-series` skill. What matters for interaction design:

### The episode boundary is a merge point

- The player has no memory across Files. Every path of an episode ends on **one canonical state**: who is where, holding what, knowing what. Choices change how the episode gets there, who saw it and what the viewer knows.
- No later episode may depend on what one viewer chose. Consequences travel forward only through the viewer's own memory, or through the audience's vote.
- Pay each choice off inside the episode, visibly, within 5 seconds of the pick.

### The fork as a vote

One plan that works: the episode's one fork is a Choice Overlay near the end that also counts as a vote. Each option plays a short payoff clip (5 to 15 s) so every viewer sees what their pick did today. The audience's majority then shapes the next episode.

How the vote shapes tomorrow (a hybrid):

- **Steering votes (most episodes).** The pick changes how tomorrow plays: the method, the tactic, who is in the scene, a line or a reaction. Both outcomes converge on the same story. Cheap to produce both.
- **Canon votes (about one per arc).** The pick changes where the story goes: spare or finish the rival, who to save. Outline both outcomes before the vote opens. Announce it in the moment ("tonight's vote decides"). Give the losing side a nod later (a line, a callback).

Rules for every vote:

- **Never vote on the hero's fixed core trait.** Votes steer skills, method, worldview and alliances. "Take the hit" versus "Strike first", never "Give up" versus "Fight".
- **Both options cost something** (for a battle show, the beat-to-choice map in the `shonen-serial` skill). If one is plainly right, it is a calculation and the vote is hollow.
- **Each option leads to its own payoff clip.** `analytics_paths` counts visits per node, so the payoff clip's visit count is the vote count.
- **Idle default.** Set `autoplayDefault` to `fixed` on the option that keeps canon safe. The `audience` default needs enough viewers who already picked, and on release day there are none. Check whether `analytics_paths` separates viewers who tapped from viewers who idled onto the default; until that is confirmed, treat the default option's count as inflated.
- **Counting limits.** `analytics_paths` reads published projects only, over the most recent 500 playthroughs per publication across 3 publications. Read it at a fixed hour before building tomorrow.
- **Publish the split** when it helps ("62% spared him"): in tomorrow's opener as an overlay, or in a line.
- **Keep a showrunner override** for an outcome that would break production.

Release rules are in `patchwork://guide/authoring`.

## Patterns that combine tools

Use these as starting points. Each is built only from what is offered today.

1. **Notice, then decide.** A Target Overlay early in the scene shows the viewer a detail (a side clip, then return). The Choice Overlay that follows reads differently for those who saw it. Both groups get the same options, and only one group knows what they mean.
2. **Window of opportunity.** A Target Overlay active for 2 to 3 seconds inside an action clip. Tapped: the bold outcome. Untapped: the clip plays on to the cautious one.
3. **Freeze.** A Choice Overlay with a short window whose idle default is the character failing to act. The viewer who hesitates gets the hesitation.
4. **Hidden door.** An unmarked Target Overlay on an early clip leads to an ending no choice reaches.
5. **Room search.** A short hub clip of a room with two or three targets, each a side clip that returns, and a Choice Overlay to leave.
6. **Second chance.** A failure ending that loops to the decision before it.
7. **Pick the one.** A keyframed Target Overlay on a moving figure among several.
8. **Whose side.** An early choice of which character to follow, each a separate track through the same events.
9. **Choice as cliffhanger.** The episode builds to a dilemma and ends on it. Each option plays a short payoff, and both payoffs land on the same final image: the cliffhanger. The pick counts as the audience's vote for tomorrow.

Use a pattern because the scene needs it. One mechanic used well in the right place beats five used to show they exist.

## Rhythm

- First interaction within 15 seconds in a standalone piece. In a daily episode, the fork comes after the turn (about 25 to 45 seconds in at the earliest) or at the end as the vote.
- No stretch over about 40 seconds with nothing to do.
- Story happens between interactions. Two decisions back to back with nothing between them read as a menu.
- Vary the tools across a path.
- Introduce one new mechanic at a time.

## Staging the decision moment

The clip that owns the choice does three things in order:

1. **Lands the key beat.** The line is finished, or the thing has been seen.
2. **Holds.** The character stays in a readable pose for the whole window, alive but not advancing: breathing, eyes moving between the options. Write the hold as its own shot or beat so the model does not fill it with new action.
3. **Shows the options in the picture where it can.** The door and the stairwell both in frame. The gold in one hand, the child's hand in the other.

Keep faces, hands and the options above the bottom quarter. Describe that part of the frame as plain set. Never mention buttons or interface in a prompt.

Each branch then opens from the held pose with the chosen action already under way. Use the last frame of the decision clip as the first frame or a reference for each branch.

## Labels

- Start with a verb. "Take the gold". "Leave it".
- Up to 22 characters. Count them.
- In the character's world and voice.
- Parallel in form. Two commands, or two lines of speech.
- No outcome in the label. "Trust him", not "Trust him (he lies)".
- Never "Continue", "Next", "Option A", "Yes", "No".

## When the platform gains memory

When `offeredDefinitionIds` includes a node that branches on a saved value, these open up: a callback to an early choice late in the story, a merge clip followed by a route that differs by what the viewer did, relationship or resource counters, and hubs that close off what has been seen. Until then, write stories that are complete without them. A story that would improve with memory is fine. A story that breaks without it is not ready. For a series, the ledger's state table and choice ledger (the `bitebox-daily-series` skill) are already the schema those nodes would read: callbacks designed into the ledger now become real branching the day the platform reads saved values.

## Done when

`branch-map.md` lists every clip with its length, every interaction with its type, options, labels, window and idle default, and every wire. Each interaction is marked against the eight tests. The file states the count of clips, total seconds to generate, paths and endings, and each merge names the three reasons it qualifies.
