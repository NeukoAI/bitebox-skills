<div align="center">

# Bitebox Skills

**Agent skills for writing, directing and producing interactive video on [Bitebox](https://bitebox.gg).**

Built by NEUKO. The standalone skills are MIT licensed. The plugin packages in `plugins/` and `openai/` use the [Bitebox terms](https://bitebox.gg/terms).

[Get started](#get-started) · [The skill](#the-skill) · [Follow the production](#follow-the-production)

</div>

---

## Install the Bitebox plugin

[Claude Code and Codex installation instructions](PLUGIN.md) include the Bitebox connection and the interactive film skill. Sign in with your own account and choose which projects to share. The standalone director skill below remains available separately.

## What this is

Bitebox is a platform for interactive video: stories where the viewer taps, chooses and steers what happens next. This skill teaches one AI agent to direct that kind of story from idea to published.

The idea behind it: video models are good enough now to be treated as a cast and crew. The agent knows the story cold, describes each scene vividly, and lets the model fill in the lines. A person signs off three times: the script, the reference sheets, and the first finished clip.

## Get started

You need three things:

1. **An AI agent that reads skills.** Claude Code, the Claude apps, Codex, Cursor and others all work.
2. **The Bitebox MCP server** connected to that agent. The agent reads Bitebox's live tools and model catalog from it every session.
3. **`ffmpeg`** on your machine, for checking frames and trimming clips. An agent that can watch and listen to video will judge its own cuts far better.

Then install:

```bash
git clone https://github.com/NeukoAI/bitebox-skills.git
cd bitebox-skills
mkdir -p ~/.claude/skills
cp -R core/bitebox-director ~/.claude/skills/
```

Restart your agent and describe what you want in plain words, for example *"Make a 90-second interactive thriller on Bitebox."*

For Codex, copy into `~/.agents/skills/` instead. In the Claude apps, zip the skill folder and upload it under Settings, Capabilities, Skills.

## The skill

| Skill | What it does |
|---|---|
| [`bitebox-director`](core/bitebox-director/) | Directs an interactive film end to end with Muse Video 2: script, choices that leave a mark, reference sheets, clips, cut and preview |

It is one short file on purpose. It is new. It has been run from idea to a playable preview once, and it changes as we learn.

### Archive

The earlier, much larger toolkit is in [`archive/`](archive/): `bitebox-creator` and the series kit built for *Break Free*. It still reads fine, but it is no longer updated.

## Follow the production

Pages from *Break Free*, the series the archived kit was built for:

| | |
|---|---|
| **[Break Free: series bible](https://claude.ai/artifact/FcpSXLNDsWvys8jCRcpkW2)** | The living bible for the show: premise, world, cast and look. It updates as production moves forward. |
| **[Shonen series builder](https://claude.ai/artifact/Ddh9fS2RykbEEnAymCrirw)** | An interactive tool for shaping a battle-anime series: its goal, arcs, cast, powers and audience votes. |
| **[Anime style guide builder](https://claude.ai/artifact/Bm3LYfBJLR3QBsTBQGmJv3)** | An interactive tool for defining an anime look: palette, line, light and texture, written as prompt-ready style lines. |

## How it stays accurate

Bitebox adds tools and video models often. The skill tells the agent to trust what the platform reports today over anything written here. Checked against the live platform on December 29, 2026. Issues and pull requests are welcome.

## License

[MIT](LICENSE). Made by [NEUKO](https://github.com/NeukoAI).
