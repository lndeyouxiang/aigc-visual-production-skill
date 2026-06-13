# AIGC Visual Production Skill

Provider-neutral Claude Code skill for planning AI image and video production.

It helps an agent turn a rough idea into a production-ready packet with:

- prompt structure
- reference image strategy
- character and asset consistency
- storyboard and shot list
- camera movement
- lighting design
- material realism
- atmosphere and composition
- prompt linting

This package does not include any generation-provider integration, API key, upload command, or download workflow. It prepares prompts and production packets that can be used with any AIGC image/video tool.

## Install In Claude Code

### Option 1: Use This Repository As A Marketplace

After publishing this folder to GitHub, users can run:

```text
/plugin marketplace add lndeyouxiang/aigc-visual-production-skill
/plugin install aigc-visual-production@aigc-visual-production-skills
/reload-plugins
```

Then invoke:

```text
/aigc-visual-production:visual-production-pipeline
```

### Option 2: Test Locally As A Plugin

```bash
claude --plugin-dir ./plugins/aigc-visual-production
```

Then invoke:

```text
/aigc-visual-production:visual-production-pipeline
```

### Option 3: Copy As A Standalone Skill

Copy this folder:

```text
plugins/aigc-visual-production/skills/visual-production-pipeline
```

To a personal Claude Code skills directory:

```text
~/.claude/skills/visual-production-pipeline
```

Or to a project:

```text
.claude/skills/visual-production-pipeline
```

Then invoke:

```text
/visual-production-pipeline
```

## Example Prompts

```text
/aigc-visual-production:visual-production-pipeline Turn this product idea into a 9:16 image-to-video production packet with camera movement, lighting, material, and negative constraints.
```

```text
/aigc-visual-production:visual-production-pipeline Audit this prompt for vague words, direction conflicts, missing finish state, and missing lighting.
```

```text
/aigc-visual-production:visual-production-pipeline Create a 5-shot storyboard for a character reveal, preserving character consistency and controlled atmosphere.
```

## Development Checks

Validate the skill folder:

```bash
python path/to/quick_validate.py plugins/aigc-visual-production/skills/visual-production-pipeline
```

Build a starter packet:

```bash
python plugins/aigc-visual-production/skills/visual-production-pipeline/scripts/build_production_packet.py --task "clean product reveal" --output packet.md
```

Lint a packet:

```bash
python plugins/aigc-visual-production/skills/visual-production-pipeline/scripts/lint_production_packet.py packet.md
```

Validate the Claude plugin before marketplace submission:

```bash
claude plugin validate ./plugins/aigc-visual-production
```

## Notes For Publishing

- Bump `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` versions when releasing updates.
