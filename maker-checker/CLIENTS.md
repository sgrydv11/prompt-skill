# Client integration

Keep the repository open at its root. Install the local tools following README.md first. Use the project skill directly or install a plugin for the clients with manifests. Close and reopen the agent after changing registrations. All snippets are mergeable at the named destination. Preserve existing entries. The server command `npx` is upstream’s portable example. On Windows, if a client cannot spawn the shim, use the absolute `node.exe` as `command` and the absolute installed `node_modules/codebase-context/dist/index.js` as its only argument. Resolve those paths locally.

| Client | Project skill and invocation | MCP | Automatic checks in this package | Explicit checks | Runtime coverage |
| --- | --- | --- | --- | --- | --- |
| Codex | `.agents/skills/`, type `$` and select `maker-checker:maker-checker-loop` in this checkout | stdio via user or trusted project config | Skill directs checks during its run | `python scripts/check.py` and review | 0.174.0-alpha.17 installed, listed and called MCP. Model turn blocked. |
| Claude Code | `claude --plugin-dir .`, then `/maker-checker:maker-checker-loop` | project `.mcp.json` or user registration | Graph-first advice and command guard before tools, checker after native JS edits | Final checker, graph refresh and acceptance review | Agent untested |
| Cursor | Copy to `.cursor/skills/`, then `/maker-checker-loop` | `.cursor/mcp.json` | No Cursor hook installed | Checker and review | Editor 3.19.13 version observed, Agent untested |
| Gemini CLI | `.agents/skills/`, `/skills list`, request activation by name | `.gemini/settings.json` | No Gemini hook installed | Checker and review | Agent untested |
| OpenCode | `.agents/skills/`, request `skill` with name `maker-checker-loop` | root `opencode.json` | No OpenCode plugin hook installed | Checker and review | Agent untested |

## Codex

Git checkout installs the project skill at `.agents/skills/maker-checker-loop/SKILL.md`. Open the checkout as a trusted project. For a copied standalone skill, look for `$maker-checker-loop`. For Graphify, upstream documents `$graphify`. In this manifest-bearing checkout Codex 0.174.0-alpha.17 lists the skills as `maker-checker:maker-checker-loop` and `maker-checker:graphify`. Type `$` and select the displayed name. The bare-name model turn could not be verified. The maker and checker are two phases within one session and require no multi-agent setting. Optional distribution uses `.codex-plugin/plugin.json` and the repo marketplace at `.agents/plugins/marketplace.json`. From the repo root with a supporting CLI, run `codex plugin marketplace add .`, then `codex plugin add maker-checker@maker-checker-local`, or install from the repo source in the desktop Plugins Directory. For routine project use, use the direct project skill to avoid two catalog entries for the same workflow.

Shell, from repo root:

```sh
codex mcp add codebase-context -- npx -y codebase-context@2.3.1-beta.0
codex mcp list
```

Equivalent merge snippet for `~/.codex/config.toml` or trusted project `.codex/config.toml`:

```toml
[mcp_servers.codebase-context]
command = "npx"
args = ["-y", "codebase-context@2.3.1-beta.0"]
```

In the client, ask it to call `get_memory` with the absolute path of the checkout as `project`. Inspect the displayed tool call and its response. An empty memory result is valid on a new repository. Then request a repository map and open a returned source file. Tool registration, tool listing and a returned tool result are separate checks.

Codex layers user instructions and one instruction file per directory down to its working directory. In a directory `AGENTS.override.md` takes priority over `AGENTS.md`. More specific project guidance comes later. When running from the root, have the skill read scoped files along each edited path. [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins) · [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

## Claude Code

From the checkout run `claude --plugin-dir .`. Run `/maker-checker:maker-checker-loop` in that client. Install Codebase Context separately by merging this into project `.mcp.json` or registering user-wide with `claude mcp add --scope user --transport stdio codebase-context -- npx -y codebase-context@2.3.1-beta.0`.

```json
{
  "mcpServers": {
    "codebase-context": { "command": "npx", "args": ["-y", "codebase-context@2.3.1-beta.0"] }
  }
}
```

A distributable Claude plugin could bundle its own `.mcp.json` at plugin root. This plugin delegates MCP to the project's or user's registration. The plugin loads `hooks/hooks.json` itself. Put local permissions and any independently approved project hooks in `.claude/settings.json`. Use `.claude/settings.local.json` for local overrides. A project hook can reuse the logic with a project-relative path. Avoid enabling it twice. The post-edit hook runs after Write/Edit tool edits to sample JS files. Shell edits and edits outside that scope require the explicit checker, and the hook observes a potentially incomplete diff during a multi-file change. The PreToolUse command match is a limited heuristic. Configure native tool permissions for privileges and destructive operations.

Claude collects user and project `CLAUDE.md` files from its startup ancestors and loads subdirectory files as it reads within them. More specific instructions contextualize broad ones. Managed instructions and native permissions take precedence, and conflicting rules reduce reliability. The templates import the same-directory AGENTS.md so both clients share the wording. [Claude memory](https://code.claude.com/docs/en/memory) · [Plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference) · [Hooks](https://code.claude.com/docs/en/hooks) · [MCP](https://code.claude.com/docs/en/mcp)

## Cursor

From the project root in PowerShell, install the Cursor copy once and repeat on skill upgrades:

```powershell
New-Item -ItemType Directory -Force .cursor/skills | Out-Null
Copy-Item -Recurse -Force .agents/skills/maker-checker-loop .cursor/skills/
cursor .
```

Use `/maker-checker-loop` from Agent, or explicitly ask the agent to use the installed skill when the UI surfaces it by name. Merge the Claude-style `mcpServers` JSON above into `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (user). View MCP tools in the editor settings and ask for the same `get_memory` call. Put cross-client directions in root AGENTS.md. Scoped policy can use `.cursor/rules/*.mdc` with path globs. The skill also reads directory instructions itself, so keep duplicate rules consistent. Cursor supports its own hook configuration on applicable versions. Use the explicit checker for this package. [Cursor skills](https://cursor.com/docs/context/skills) · [Cursor project rules](https://cursor.com/docs/context/rules) · [Cursor MCP](https://cursor.com/docs/context/mcp)

## Gemini CLI

From the checkout root, launch `gemini`. In the client use `/skills list`, then enter “Activate the maker-checker-loop skill and run the task below.” Approve skill activation when prompted. Merge into `.gemini/settings.json` at project root:

```json
{
  "context": { "fileName": ["AGENTS.md", "GEMINI.md"] },
  "mcpServers": {
    "codebase-context": { "command": "npx", "args": ["-y", "codebase-context@2.3.1-beta.0"], "trust": false }
  }
}
```

Use `/mcp` to check the registered tools, then request `get_memory`. Workspace configuration normally overrides user settings. Gemini combines repository context and loads scoped context as relevant; use `/memory show` to inspect what is active. Workspace skill definitions override user and built-in names. Gemini supports its own hook events, so this configuration leaves hook automation opt-in. [Skills](https://geminicli.com/docs/cli/skills/) · [Settings](https://geminicli.com/docs/reference/configuration/) · [MCP](https://geminicli.com/docs/tools/mcp-server/)

## OpenCode

From the checkout root, run `opencode`. In the client ask “Use the skill tool to load maker-checker-loop, then run this task.” Merge into project `opencode.json`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "codebase-context": {
      "type": "local",
      "command": ["npx", "-y", "codebase-context@2.3.1-beta.0"],
      "enabled": true
    }
  }
}
```

Check the MCP server with `opencode mcp list` when supported, then request `get_memory`. OpenCode supports `.agents/skills` alongside native skills. Native project definitions and explicit config can override duplicate names. Project and user instruction files layer according to the client version, with CLAUDE.md available as a fallback in supported versions. Review scoped AGENTS.md manually during the skill. OpenCode plugins can handle tool events. This package uses the explicit checker. [Skills](https://opencode.ai/docs/skills/) · [Instructions](https://opencode.ai/docs/instructions/) · [MCP](https://opencode.ai/docs/mcp-servers/)
