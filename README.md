<div align="center">

# Bitebox Skills

**Agent skills for writing, directing and producing interactive video on [Bitebox](https://bitebox.gg).**

Built by NEUKO while making *Break Free*, a daily interactive anime series. Open source, MIT licensed.

[Get started](#get-started) · [The skills](#the-skills) · [Follow the production](#follow-the-production)

</div>

---

## What this is

Bitebox is a platform for interactive video: stories where the viewer taps, chooses and steers what happens next. These skills teach an AI agent to make that kind of work the way a production team would. The agent writes the story, plans every branch, picks the right video model for each shot, writes the prompts, assembles the experience and reviews it before anything is published.

The skills hold the craft. Story structure, dialogue, continuity, interactive design, look development and review are written down as steps and checklists the agent follows every time. Three review gates catch problems before money is spent on generation, once the footage exists, and once every path has been played start to finish.

## Get started

You need three things:

1. **An AI agent that reads skills.** Claude Code, the Claude apps, Codex, Cursor and others all work.
2. **The Bitebox MCP server** connected to that agent. The agent reads Bitebox's live tools and model catalog from it every session.
3. **`ffmpeg`** on your machine, for checking frames and cutting audio during review.

Then install:

```bash
git clone https://github.com/NeukoAI/bitebox-skills.git
cd bitebox-skills
mkdir -p ~/.claude/skills
cp -R core/bitebox-creator ~/.claude/skills/
```

Restart your agent and describe what you want in plain words, for example *"Plan a three-minute interactive heist on Bitebox."* The agent picks up the skill on its own.

For Codex, copy into `~/.agents/skills/` instead. In the Claude apps, zip a skill folder and upload it under Settings, Capabilities, Skills.

## The skills

The skills come in two layers. The first works for anything on Bitebox. The second is the kit used on *Break Free*, for anyone making a similar show.

### Core: for any Bitebox piece

| Skill | What it does |
|---|---|
| [`bitebox-creator`](core/bitebox-creator/) | Takes an idea to a published interactive piece: concept, world and continuity, branching design, script, look, model choice per shot, prompts, assembly, and three review gates |

### The *Break Free* kit: for a daily serialized show

| Skill | What it does |
|---|---|
| [`bitebox-daily-series`](austins-series-kit/bitebox-daily-series/) | Runs a show with a new episode every day: the series bible, a running record of what's canon, and an audience vote at the end of each episode that shapes the next one |
| [`shonen-serial`](austins-series-kit/shonen-serial/) | The story engine of battle anime adapted to short daily episodes: goals, arcs, rivals, powers with real costs, and where the audience votes go |
| [`castless-plate`](austins-series-kit/castless-plate/) | **Experimental.** Uses simple 3D layouts built in Blender to lock camera moves and screen direction before a shot is generated |

The kit builds on the core skill, so install `bitebox-creator` alongside it:

```bash
cp -R austins-series-kit/bitebox-daily-series austins-series-kit/shonen-serial austins-series-kit/castless-plate ~/.claude/skills/
```

Choices made for *Break Free* in particular, like one vote per episode or the show's content line, are labelled in the files so you can keep them or change them. More in the [kit's README](austins-series-kit/README.md).

## Follow the production

*Break Free* is being made in the open. These pages track it as it develops:

| | |
|---|---|
| **[Break Free: series bible](https://claude.ai/artifact/FcpSXLNDsWvys8jCRcpkW2)** | The living bible for the show: premise, world, cast and look. It updates as production moves forward. |
| **[Shonen series builder](https://claude.ai/artifact/Ddh9fS2RykbEEnAymCrirw)** | An interactive tool for shaping a battle-anime series: its goal, arcs, cast, powers and audience votes. |
| **[Anime style guide builder](https://claude.ai/artifact/Bm3LYfBJLR3QBsTBQGmJv3)** | An interactive tool for defining an anime look: palette, line, light and texture, written as prompt-ready style lines. |

## How it stays accurate

Bitebox adds tools and video models often. The skills tell the agent to trust what the platform reports today over anything written here. Each model guide labels every claim by its source: seen in our own production, stated by the platform, or reported by others. Everything was checked against the live platform on December 10, 2026.

These skills are new. They have been reviewed against research and real productions but not yet run end to end on a finished episode. Issues and pull requests are welcome.

## Make it yours

The core skill keeps a team's limits, like allowed models, budget, approvals and publishing rules, in a separate profile file, apart from the craft. It uses an open profile by default. To set your own, copy [`profiles/TEMPLATE.md`](core/bitebox-creator/profiles/TEMPLATE.md), fill it in, and tell the agent "Use profile `<name>`."

## License

[MIT](LICENSE). Made by [NEUKO](https://github.com/NeukoAI).
