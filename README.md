# AIGC Visual Production Skill

Provider-neutral Claude skill for planning AI image and video production. It can be uploaded to Claude.ai as a custom skill or installed in Claude Code as a plugin/skill.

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

## Install In Claude.ai Web

Download the release asset:

```text
visual-production-pipeline.zip
```

Then in Claude.ai:

1. Open `Customize > Skills`.
2. Click the `+` button, then `Create skill`.
3. Choose `Upload a skill`.
4. Upload `visual-production-pipeline.zip`.
5. Enable the skill.

The ZIP contains this structure:

```text
visual-production-pipeline/
  SKILL.md
  references/
  assets/
  scripts/
```

Use normal prompts such as:

```text
Use the visual production pipeline skill to turn this product idea into an image-to-video prompt packet with camera movement, lighting, material, and negative constraints.
```

Claude.ai can load the skill instructions and reference files. Script execution depends on the Claude feature surface available to the user and may not behave the same as Claude Code.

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
- Rebuild the web upload ZIP after skill changes:

```powershell
Compress-Archive -Path .\plugins\aigc-visual-production\skills\visual-production-pipeline -DestinationPath .\dist\visual-production-pipeline.zip -Force
```
