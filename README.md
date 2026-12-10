# Bitebox skills

Agent skills for making interactive video on [Bitebox](https://bitebox.gg). They're the skills austin at NEUKO is using right now to build his interactive series, **Break Free**, published as he goes so you can use them for your own work.

They come in two layers. Install the first one for anything on Bitebox. Add pieces of the second only if you're making the same kind of show.

## The layers

| Layer | Skill | Use it for |
|---|---|---|
| **Core**: any Bitebox content | [`bitebox-creator`](core/bitebox-creator/) | Going from an idea to a published interactive piece: story, dialogue, continuity, interactive design, look, picking a model per shot, prompts, build, and three review gates |
| **Austin's series kit**: daily serialized shows | [`bitebox-daily-series`](austins-series-kit/bitebox-daily-series/) | Running a show with a new episode every day: writer's bible, canon ledger, an audience vote at the end of each episode that steers tomorrow |
| | [`shonen-serial`](austins-series-kit/shonen-serial/) | The story engine for a battle-anime show: goals, arcs, rivals, powers with costs, where votes go |
| | [`castless-plate`](austins-series-kit/castless-plate/) | **Experimental.** Blender grey-box camera plates that keep camera moves and screen direction steady on HappyWan |

The series kit leans on the core skill for every craft step, so install `bitebox-creator` with it. More on the kit, and on which calls are specific to Break Free, in [austins-series-kit/README.md](austins-series-kit/README.md).

## What you need

- An agent that reads `SKILL.md` skills: Claude Code, the Claude apps, Codex, Cursor and others.
- The Bitebox MCP server connected to that agent. The skills read the live node list and model catalog from it every session.
- `ffmpeg`, for pulling frames from takes during review and for cutting audio.
- For `castless-plate` only: Blender with its MCP add-on, on your own computer.

## Install

Clone the repo, then copy the skills you want into your skills folder.

```bash
git clone https://github.com/NeukoAI/bitebox-skills.git
cd bitebox-skills
mkdir -p ~/.claude/skills

# core, for anything on Bitebox
cp -R core/bitebox-creator ~/.claude/skills/

# add any of the series kit
cp -R austins-series-kit/bitebox-daily-series ~/.claude/skills/
cp -R austins-series-kit/shonen-serial ~/.claude/skills/
cp -R austins-series-kit/castless-plate ~/.claude/skills/
```

Restart Claude Code and type `/`. You should see the skills you copied. For Codex, copy into `~/.agents/skills/` instead. In the Claude apps, zip each skill folder and upload it under Settings, Capabilities, Skills.

Then just ask for what you want ("plan a 3-minute interactive heist on Bitebox", "write episode 7"). The agent picks the right skill from your request.

## Profiles

`bitebox-creator` keeps one team's limits (models allowed, budget, approvals, publishing) in a profile file, apart from the craft. With none named it uses `profiles/open.md`, which rules nothing out. To set your own, copy `profiles/TEMPLATE.md`, fill it in, and tell the agent "Use profile `<name>`."

## How current this is

Everything was checked against the live Bitebox platform on 2026-12-10. Bitebox ships new nodes and models often, so the skills tell the agent to trust what the platform says today over what's written here. The model cards in `core/bitebox-creator/cards/` label every claim by how well it's backed (measured on our test bench, seen in production, stated by the tile, or reported by others).

None of these skills has been run end to end on a new piece yet. Treat them as a strong starting point, and send fixes.

## License

MIT. See [LICENSE](LICENSE).
