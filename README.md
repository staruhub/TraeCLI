# Trae CLI

[![Commit Activity](https://img.shields.io/github/commit-activity/w/MoonshotAI/trae-cli)](https://github.com/MoonshotAI/trae-cli/graphs/commit-activity)
[![Checks](https://img.shields.io/github/check-runs/MoonshotAI/trae-cli/main)](https://github.com/MoonshotAI/trae-cli/actions)
[![Version](https://img.shields.io/pypi/v/trae-cli)](https://pypi.org/project/trae-cli/)
[![Downloads](https://img.shields.io/pypi/dw/trae-cli)](https://pypistats.org/packages/trae-cli)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/MoonshotAI/trae-cli)

[中文](https://www.kimi.com/coding/docs/trae-cli.html)

Trae CLI is a new CLI agent that can help you with your software development tasks and terminal operations.

> [!IMPORTANT]
> Trae CLI is currently in technical preview.

## Key features

- Shell-like UI and shell command execution
- Zsh integration
- [Agent Client Protocol] support
- MCP support
- And more to come...

[Agent Client Protocol]: https://github.com/agentclientprotocol/agent-client-protocol

## Installation

Trae CLI is published as a Python package on PyPI. We highly recommend installing it with [uv](https://docs.astral.sh/uv/). If you have not installed uv yet, please follow the instructions [here](https://docs.astral.sh/uv/getting-started/installation/) to install it first.

Once uv is installed, you can install Trae CLI with:

```sh
uv tool install --python 3.13 trae-cli
```

Run `trae --help` to check if Trae CLI is installed successfully.

> [!IMPORTANT]
> Due to the security checks on macOS, the first time you run `trae` command may take 10 seconds or more depending on your system environment.

## Upgrading

Upgrade Trae CLI to the latest version with:

```sh
uv tool upgrade trae-cli --no-cache
```

## Usage

Run `trae` command in the directory you want to work on, then send `/setup` to setup Trae CLI:

![](./docs/images/setup.png)

After setup, Trae CLI will be ready to use. You can send `/help` to get more information.

## Features

### Shell mode

Trae CLI is not only a coding agent, but also a shell. You can switch the mode by pressing `Ctrl-X`. In shell mode, you can directly run shell commands without leaving Trae CLI.

> [!NOTE]
> Built-in shell commands like `cd` are not supported yet.

### Zsh integration

You can use Trae CLI together with Zsh, to empower your shell experience with AI agent capabilities.

Install the [zsh-trae-cli](https://github.com/MoonshotAI/zsh-trae-cli) plugin via:

```sh
git clone https://github.com/MoonshotAI/zsh-trae-cli.git \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/trae-cli
```

> [!NOTE]
> If you are using a plugin manager other than Oh My Zsh, you may need to refer to the plugin's README for installation instructions.

Then add `trae-cli` to your Zsh plugin list in `~/.zshrc`:

```sh
plugins=(... trae-cli)
```

After restarting Zsh, you can switch to agent mode by pressing `Ctrl-X`.

### ACP support

Trae CLI supports [Agent Client Protocol] out of the box. You can use it together with any ACP-compatible editor or IDE.

For example, to use Trae CLI with [Zed](https://zed.dev/), add the following configuration to your `~/.config/zed/settings.json`:

```json
{
  "agent_servers": {
    "Trae CLI": {
      "command": "trae",
      "args": ["--acp"],
      "env": {}
    }
  }
}
```

Then you can create Trae CLI threads in Zed's agent panel.

### Using MCP tools

Trae CLI supports the well-established MCP config convention. For example:

```json
{
  "mcpServers": {
    "context7": {
      "url": "https://mcp.context7.com/mcp",
      "headers": {
        "CONTEXT7_API_KEY": "YOUR_API_KEY"
      }
    },
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

Run `trae` with `--mcp-config-file` option to connect to the specified MCP servers:

```sh
trae --mcp-config-file /path/to/mcp.json
```

## Development

To develop Trae CLI, run:

```sh
git clone https://github.com/MoonshotAI/trae-cli.git
cd trae-cli

make prepare  # prepare the development environment
```

Then you can start working on Trae CLI.

Refer to the following commands after you make changes:

```sh
uv run trae  # run Trae CLI

make format  # format code
make check  # run linting and type checking
make test  # run tests
make help  # show all make targets
```

## Contributing

We welcome contributions to Trae CLI! Please refer to [CONTRIBUTING.md](./CONTRIBUTING.md) for more information.
