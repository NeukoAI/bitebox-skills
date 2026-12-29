# Austin's series kit

These are the skills I'm using to build **Break Free**, my daily interactive anime series on Bitebox: one short episode a day, each ending on an audience vote that shapes the next one. They fit that kind of show. If you're making a one-off piece, you only need the core `bitebox-creator` skill.

| Skill | What it adds |
|---|---|
| [`bitebox-daily-series`](bitebox-daily-series/) | The series loop around `bitebox-creator`: writer's bible, canon ledger, episode boundaries, the vote, the daily routine, bench probes before the pilot |
| [`shonen-serial`](shonen-serial/) | Shonen structure for daily episodes: three goal clocks, arc rotation, episode shape, cast roles, powers with costs, where each kind of vote sits |
| [`serial-scripting`](serial-scripting/) | Our point of view on writing each episode: write order, blunt-about-stakes register, lines for animated mouths, narrator and announcer rules, cut density, one planned pause, captions, and a do/don't checklist to audit every script |
| [`castless-plate`](castless-plate/) | Blender grey-box plates and storyboard panel pages as camera guides for HappyWan. **Experimental and untested by us**: run its probes before you rely on it |

## What's specific to Break Free

Some lines are my calls for my show, tagged **Break Free** in the files. They're sound defaults, and you can change any of them in your own profile or just by telling the agent:

- One branching choice per episode, and that choice is the end-of-episode vote.
- Hybrid votes: most votes steer tomorrow's episode, and one per arc changes canon.
- No Bitebox series bible. Its validator wants 3 to 4 choices per episode, which clashes with one fork. The show runs on its own writer's bible.
- Episodes run 90 to 120 seconds on the main path, 8 to 12 clips.
- Mature themes, gore implied or stylized, no sexual content.
- The look is built in Midjourney first, then locked into on-model reference sheets.

What's not here: the Break Free bible, cast and look themselves, and NEUKO's internal house rules. The story is still being made.

## Install

Each skill needs `bitebox-creator` from this archive. See the [main README](../../README.md).
