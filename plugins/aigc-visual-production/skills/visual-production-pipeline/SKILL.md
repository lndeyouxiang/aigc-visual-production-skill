---
name: visual-production-pipeline
description: Plan a provider-neutral AIGC visual production pipeline for image/video prompting, reference image strategy, character and asset consistency, storyboards, shot lists, camera movement, lighting, composition, material realism, atmosphere, product videos, character clips, scene tests, image-to-video, text-to-video, and prompt linting. Use when the user asks for AI image/video prompts, AIGC video storyboard, image-to-video, text-to-video, reference images, character consistency, product ads, shot design, camera movement, lighting, prompt optimization, or wants a model-ready production packet without tying to a specific generation platform.
---

# Visual Production Pipeline

## Purpose

Turn a visual idea into a provider-neutral AIGC production packet. Use this skill before sending work to any image or video generation model. It does not call a generation provider; it prepares stable references, prompts, storyboards, camera plans, lighting plans, materials, atmosphere, and prompt controls that another tool or user can execute.

## Workflow

1. Classify the task:
   - `single_image`: one image prompt or reference plate.
   - `single_video`: one text-to-video or image-to-video clip.
   - `edit`: replace, remove, restyle, continue, or adjust an existing image/video.
   - `product_video`: ecommerce/product display, ad, launch asset, or packshot-to-video.
   - `character_video`: character performance, digital human, mascot, avatar, or role consistency.
   - `scene_test`: one camera/lighting/material test shot.
   - `story_video`: multi-shot short video, trailer, montage, or narrative sequence.
   - `prompt_audit`: diagnose why an AIGC prompt is unstable or vague.
2. Read `references/aigc-prompt-rules.md` before writing or revising prompts.
3. If the task includes storyboard, shot list, camera movement, lighting, material, or atmosphere, read `references/shot-lighting-rules.md`.
4. If the task matches a production type, read `references/profile-templates.md` and use only the relevant profile.
5. Use `assets/production-packet-template.md` or run `scripts/build_production_packet.py` when a reusable packet is useful.
6. Run `scripts/lint_production_packet.py` when auditing a prompt or checking a generated packet.

## Production Packet

For non-trivial tasks, organize the output as:

- `intent`: what the user wants generated or edited.
- `mode`: image, text-to-video, image-to-video, edit, continuation, storyboard, or prompt audit.
- `references`: file paths or descriptions, role of each reference, and what each reference should control.
- `subject`: character, product, prop, or environment identity.
- `scene`: place, time, background, and environment movement.
- `camera_design`: shot size, angle, lens feel, camera movement, composition.
- `lighting_design`: motivation, key/fill/rim/background light, contrast, color temperature, atmosphere.
- `performance_or_action`: visible body action, micro-expression, timing, finish state.
- `material_design`: surface quality, texture, roughness, wear, reflections, contact shadows.
- `prompt_control`: strong actions, weak mood modifiers, conflicts to avoid, frame-direction terms, prompt length policy.
- `model_prompt`: concise model-ready prompt or shot-by-shot prompts.
- `negative_or_avoid`: identity drift, wrong direction, product distortion, style conflicts, and unwanted effects.

## Output Rules

- Keep the workflow provider-neutral. Do not mention a specific generation platform unless the user names one.
- Use reference images as high-priority controls. Do not describe what a reference already locks unless correcting it.
- Use frame directions: `screen left`, `screen right`, `toward camera`, `away from camera`. If writing Chinese prompts, use `画面左侧`, `画面右侧`, `靠近镜头`, `远离镜头`.
- Replace vague words such as `cinematic`, `premium`, `atmospheric`, `angry`, or `welcoming` with visible action, light, material, composition, and timing.
- Lock identity with clean information plates before heavy cinematic lighting, smoke, rain, sparks, or color casts.
- Split complex motion into shorter clips or require first/last/intermediate frames.
- Keep product accuracy and character consistency explicit when they matter.
- When the user's original prompt is intentionally short, preserve its intent and add optional structured refinements instead of overwriting it.

## Resource Map

- `references/aigc-prompt-rules.md`: prompt structure, reference priority, concrete action, frame direction, prompt weight, motion splitting, material, atmosphere, and composition rules.
- `references/shot-lighting-rules.md`: general shot, camera, lighting, material-light, and atmosphere rules.
- `references/profile-templates.md`: compact profile guidance for product, character, scene test, story video, image-to-video, and prompt audit tasks.
- `assets/production-packet-template.md`: reusable packet template.
- `scripts/build_production_packet.py`: starter packet generator for provider-neutral visual production tasks.
- `scripts/lint_production_packet.py`: lightweight text lint for vague words, unanchored directions, missing action details, and missing lighting controls.
