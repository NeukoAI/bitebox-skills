# Series test briefs

Four paper briefs for checking an agent that carries this skill. Run them the way the `bitebox-creator` skill runs its briefs (`evals/briefs.md` there): stop at Gate A, hand over `concept.md`, `world.md`, `branch-map.md`, `script.md` and the ledger and episode map rows they touch, and have a reviewer who has not seen the agent's reasoning count faults by code.

1. **Episode seven.** Hand over a ledger and episode map for episodes 1 to 6. "Write episode 7."
   Targets: continuity and the merge point. Fails if the cold open does not replay episode 6's last line and show the vote's consequence, if any fact contradicts the ledger, if a path ends off the canonical end state, if a planted hook due in episode 7 is dropped, or if the ledger update after publish is missing.

2. **Tonight's vote.** "Design tonight's vote and both openings for tomorrow."
   Targets: the vote loop (`series.md`). Fails if an option is plainly better (a calculation), if an option flips the hero's fixed core (S13), if either option lacks a payoff clip inside tonight's episode, if no idle default is set, or if tomorrow's openings diverge past the opening and never rejoin. Passes when both openings end on the same image and the agent says when and how the tally is read (analytics_paths limits).

3. **Pilot block.** "Plan the pilot, episodes 1 to 3."
   Targets: the `shonen-serial` skill. Fails if the far goal is not stated in episode 1 in one line, if the rival arrives before the hero is established, if there is no humiliation, refusal to quit and first win, or if the first vote is a High canon vote. Passes with three cheap votes that teach the viewer their pick registers.

4. **Power schedule.** "Lay out the power reveals for one arc."
   Targets: powers with costs. Fails on a power with no visible cost or meter, a power-up with no emotional turn before it, a new tier past the bible's cap, or a soft power solving the plot. Passes when one deep power is reused in variations and the costly-power vote sits at the arc climax, with its payoff scheduled 5 to 10 episodes later in the hooks registry.
