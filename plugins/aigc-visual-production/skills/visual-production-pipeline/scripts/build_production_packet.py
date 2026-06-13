from __future__ import annotations

import argparse
from pathlib import Path


def build_packet(task: str, mode: str, output_style: str, duration: str, ratio: str) -> str:
    return f"""# AIGC Visual Production Packet

## Intent

- Task: {task}
- Mode: {mode}
- Target duration: {duration}
- Aspect ratio: {ratio}
- Output style: {output_style}

## References

| ref_id | path_or_description | role | controls | notes |
| --- | --- | --- | --- | --- |

## Subject

- Identity:
- Do not change:
- Must show:

## Scene

- Location:
- Time:
- Background:
- Environment movement:

## Camera Design

- Shot size:
- Camera angle:
- Lens feel:
- Camera move:
- Composition:
- Frame direction terms:

## Lighting Design

- Motivation:
- Key light:
- Fill light:
- Rim/background light:
- Contrast:
- Color temperature:
- Atmosphere:

## Performance Or Action

- Body action:
- Micro-expression:
- Timing:
- Finish state:

## Material Design

- Surfaces:
- Roughness / texture:
- Wear / dirt logic:
- Contact shadow / reflection:

## Prompt Control

- Strong visual actions:
- Weak mood modifiers:
- Conflicts to avoid:
- Prompt length policy:
- Intermediate frame needed:

## Model Prompt


## Negative Or Avoid


"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a starter provider-neutral AIGC visual production packet.")
    parser.add_argument("--task", required=True, help="Generation, editing, storyboard, or prompt-audit task")
    parser.add_argument("--mode", default="text-to-video", help="image, text-to-video, image-to-video, edit, continuation, storyboard, prompt-audit")
    parser.add_argument("--style", default="concrete visual controls, stable subject identity, controlled lighting", help="Output style")
    parser.add_argument("--duration", default="5s", help="Target duration")
    parser.add_argument("--ratio", default="9:16", help="Aspect ratio")
    parser.add_argument("--output", required=True, help="Output markdown/txt path")
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_packet(args.task, args.mode, args.style, args.duration, args.ratio), encoding="utf-8")
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
