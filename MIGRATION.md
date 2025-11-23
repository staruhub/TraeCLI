# Migration Guide: kimi-cli to trae-cli

This guide helps existing kimi-cli users migrate to trae-cli.

## Overview

The project has been renamed from `kimi-cli` to `trae-cli`. While the functionality remains the same, you'll need to update your installation and configuration.

## Migration Steps

### 1. Backup Your Configuration

Before migrating, backup your existing configuration:

```bash
cp -r ~/.kimi ~/.kimi.backup
```

### 2. Uninstall kimi-cli

Remove the old installation:

```bash
uv tool uninstall kimi-cli
# or if installed with pip:
pip uninstall kimi-cli
```

### 3. Install trae-cli

Install the new package:

```bash
uv tool install --python 3.13 trae-cli
```

### 4. Migrate Configuration

#### Option A: Manual Migration
Copy your existing configuration to the new location:

```bash
mkdir -p ~/.trae
cp ~/.kimi/config.json ~/.trae/
cp -r ~/.kimi/sessions ~/.trae/  # if you want to preserve sessions
```

#### Option B: Fresh Setup (Recommended)
Run the setup command to configure trae-cli from scratch:

```bash
trae setup
```

### 5. Migrate to Seed Authentication (Recommended)

**IMPORTANT**: Trae CLI now uses Seed-based authentication instead of API Key.

#### How to Obtain Your Seed

Visit the Trae platform dashboard to generate your Seed key. The Seed provides better security and is the recommended authentication method.

#### Update Environment Variables

Update your shell configuration file (`~/.bashrc`, `~/.zshrc`, etc.):

**Recommended (Seed-based):**
```bash
export TRAE_SEED="your-seed-key"
export TRAE_BASE_URL="https://ark.cn-beijing.volces.com/api/coding"
export TRAE_MODEL_NAME="your-model"
```

**Deprecated (API Key, for backwards compatibility):**
```bash
export TRAE_API_KEY="your-api-key"  # DEPRECATED: Please migrate to TRAE_SEED
export TRAE_BASE_URL="https://ark.cn-beijing.volces.com/api/coding"
export TRAE_MODEL_NAME="your-model"
```

**Note**: API Key authentication is deprecated and will be removed in a future version. Please migrate to Seed authentication as soon as possible.

### 6. Update Scripts and Aliases

Replace any references to `kimi` with `trae` in your scripts:

**Old:**
```bash
kimi --model gpt-4 "your task"
kimi --help
kimi setup
```

**New:**
```bash
trae --model gpt-4 "your task"
trae --help
trae setup
```

## Breaking Changes

- **Command name**: `kimi` → `trae`
- **Package name**: `kimi-cli` → `trae-cli`
- **Config directory**: `~/.kimi/` → `~/.trae/`
- **Environment variables**: `KIMI_*` → `TRAE_*`
- **Python imports**: `from kimi_cli` → `from trae_cli`
- **Class names**: `KimiCLI` → `TraeCLI`, `KimiSoul` → `TraeSoul`
- **Authentication**: API Key → Seed (API Key deprecated but still supported)
- **API Endpoint**: Provider type changed from "kimi" to "trae"
- **API Base URL**: Changed to `https://ark.cn-beijing.volces.com/api/coding`

## No Changes Required

The following remain unchanged:
- All command-line options and flags
- Configuration file format
- Tool implementations
- API patterns
- Session management

## Troubleshooting

### Command not found
If you get "command not found: trae", ensure the installation directory is in your PATH:

```bash
# For uv installations:
export PATH="$HOME/.local/bin:$PATH"
```

### Configuration not loading
Make sure your configuration is in the correct directory:

```bash
ls ~/.trae/config.json
```

### Seed/API key not recognized
Check that environment variables are updated:

```bash
echo $TRAE_SEED
# or if still using deprecated API Key:
echo $TRAE_API_KEY
```

### Migration from API Key to Seed

If you have an existing configuration using API Key:

1. The easiest way is to run `/setup` again within trae CLI and provide your new Seed key
2. Alternatively, manually edit `~/.trae/config.json`:
   - Change `"api_key"` field to `"seed"`
   - Update the value with your new Seed key
   - Ensure provider `"type"` is `"trae"` (not `"kimi"`)

### Deprecation Warning

If you see warnings about deprecated API Key authentication:
```
api_key authentication is deprecated and will be removed in a future version.
Please migrate to seed-based authentication by running /setup.
```

This means your configuration is using the old API Key method. Please migrate to Seed authentication by running `/setup` command.

## Support

For issues or questions about the migration, please open an issue on the GitHub repository.