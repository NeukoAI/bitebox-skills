# Bitebox

Make a private interactive film with your own clips. Give viewers two endings, choose what happens if they wait, and play the saved cut before sharing. Built by NEUKO.

## Claude Code

Run these commands in Claude Code and start a fresh session.

```
/plugin marketplace add NeukoAI/bitebox-skills
/plugin install bitebox@bitebox-plugins
```

Open `/mcp`, select Bitebox and sign in. Choose the projects and permissions Claude may use.

## Codex

From a terminal with Codex installed, run

```sh
codex plugin marketplace add NeukoAI/bitebox-skills
codex plugin add bitebox@bitebox-codex
```

Open a new session and sign in to Bitebox when prompted.

## ChatGPT and Claude custom connections

Where your plan and workspace allow custom MCP connections, use the remote server below with OAuth. This connects the tools directly. The packaged story instructions require a plugin install. This repository is distributed independently of the official directories.

```
https://mcp.bitebox.gg/api/mcp?profile=codex
```

## Try it

- “List my projects and tell me what this connection can do. Don’t edit anything.”
- “Open my saved film and show me both endings and what happens if I wait.”
- “Compare one take per ending with three takes under 100 credits. Don’t generate anything.”

The available tools depend on your connection and rollout. If plan pricing is unavailable, ask for individual quotes. Estimates never authorize a charge. Each paid generation and each publication requires your approval in Bitebox. Disconnect from Bitebox Home → MCP.

[Getting started](https://bitebox.gg/docs/mcp) · [Help](https://bitebox.gg/docs/mcp/troubleshooting) · [Privacy](https://bitebox.gg/privacy) · [Terms](https://bitebox.gg/terms)
