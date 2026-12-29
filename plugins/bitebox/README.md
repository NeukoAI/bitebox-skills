# Bitebox for Claude Code

Build a private interactive film from your clips. Play both endings, revise a saved choice and ask Bitebox to publish when you are ready.

## Install

Extract the marketplace ZIP. In a terminal, open the extracted directory containing `.claude-plugin/marketplace.json`.

```sh
claude plugin marketplace add "$PWD"
claude plugin install bitebox@bitebox-plugins
```

Start a fresh Claude Code session. Open `/mcp`, select Bitebox and sign in through the browser. Choose the projects and permissions Claude may use. Installation alone grants no access. If Bitebox says the plugin is not open or the connection is unavailable, your account does not have access yet.

## Try it

Ask Claude to “Open my Bitebox draft, show the first choice and give me the private playback link.” Open the link in a browser signed into the same account. Try both paths. Then ask Claude to “Show that choice one second earlier, keep both endings and replay the change.”

This plugin uses one remote server and one skill. Uploads and AI media follow the permissions you chose. You approve every paid run and every publication in Bitebox. Review links expire. Saved drafts remain private in Bitebox.

Manage connections in Bitebox Home → MCP. See [Bitebox help](https://bitebox.gg/docs/mcp/troubleshooting).
