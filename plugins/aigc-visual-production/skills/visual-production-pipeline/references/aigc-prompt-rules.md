# AIGC Prompt Rules

Use these rules when planning image generation, video generation, image-to-video, edits, continuation, storyboard packages, or prompt audits.

## Prompt Structure

Use this as a checklist:

1. Reference asset and its control role.
2. Scene and environment.
3. Subject identity and state.
4. Visible action, micro-expression, timing, and finish state.
5. Camera: shot size, angle, lens feel, movement, composition.
6. Lighting, material, and atmosphere.
7. Constraints: clear product, stable character, unchanged style, forbidden changes.

This is a planning structure, not a rigid sentence order. Models respond to competing visual signals, not just to the order of words.

## Reference Priority

- Treat reference images and videos as strong control signals.
- Avoid re-describing details already locked by a reference unless correcting a failure.
- If a detail repeatedly fails, make a cleaner detail reference or multi-view reference.
- Build identity with clean information plates before cinematic styling.
- For motion transfer, match subject proportion, aspect ratio, and framing to the reference video when possible.

## Concrete Action

Convert emotion and intent into visible behavior.

Weak:

```text
The character is welcoming, angry, tense, cinematic, premium.
```

Better:

```text
The character raises the right hand to head height in 0.5 seconds, pauses for 1 second, waves once toward screen left and once toward screen right, then lowers the hand back to a relaxed standing pose. Eyebrows soften and the mouth corners lift slightly.
```

Use four layers when performance matters:

- body action
- micro-expression
- timing
- finish state

When a clip has a minimum duration, specify what happens after the main action. Otherwise the model may continue the last action.

## Frame Direction

Use screen-space direction:

- `screen left`
- `screen right`
- `from screen left to screen right`
- `toward camera`
- `away from camera`

For Chinese prompts, use:

- `画面左侧`
- `画面右侧`
- `从画面左向画面右`
- `靠近镜头`
- `远离镜头`

Avoid unanchored `left`, `right`, `front`, `back`, especially in close-ups or cropped body shots.

## Prompt Weight

Treat prompts as competing signals:

- Strong visual actions usually dominate weak mood words.
- Easy-to-visualize words dominate abstract feeling words.
- Reference images can override text.
- Common visual patterns in training data can pull the result toward a stereotype.
- Conflicting requirements force the model to compromise.

Before finalizing, remove or rewrite:

- a strong action that fights body orientation
- a mood word without visible behavior
- camera direction that conflicts with expression visibility
- reference-image inertia that points the subject the wrong way
- repeated style adjectives that do not add control

## Motion Splitting

When a motion has multiple state changes, split it.

Use an intermediate reference or separate shots for:

- climb then sit
- turn then reveal face
- jump then land
- weapon draw then strike
- space transition or dreamlike transformation
- complex martial, dance, or acrobatic action

For large camera moves or space transitions, use first-frame/last-frame thinking: lock the first and last image states, then describe the transition path, rotation angle, and movement quality.

## Prompt Length

Prompt length depends on ambiguity.

- Simple scene, clear reference, one action: use a short prompt.
- Complex layers, ambiguous direction, multiple actions, important background dynamics: expand the prompt.
- Put strong concrete controls first in the working draft, then add weaker mood or rhythm modifiers only if they support the same direction.

## Information Plate Before Mood Plate

Lock content before style.

1. Generate clean reference plates with readable details, flat or soft light, and minimal atmosphere.
2. Confirm character, costume, product, prop, and scene identity.
3. Add cinematic lighting, high contrast, smoke, sparks, rain, or stylized color after identity is stable.
4. If a heavy lighting style corrupts identity, return to the information plate stage.

## Material And Realism

For metal, cloth, skin, weapon, machine, vehicle, packaging, and fantasy props, include material behavior when it matters:

- physical material response
- roughness variation across surfaces
- small real-world texture, not only large scratches
- dirt, aging, and wear with logical placement
- contact shadows or ambient occlusion in creases and joints
- bounced light when the scene needs spatial realism
- soft highlight rolloff, no pure digital plastic shine
- avoid absolute black and absolute white unless stylistically intentional

## Atmosphere

Atmosphere is controlled meaning, not effect stacking.

Useful controls:

- subject brighter than background, or background deliberately exposed for silhouette
- one beam or motivated light cutting darkness
- foreground shadow or obstruction proving spatial depth
- volumetric smoke/fog only when it makes light visible or adds depth
- sparks, rain, dust, embers, or particles only with a story or product reason

## Composition

Composition controls subject-space relationship.

Use when useful:

- foreground obstruction frames the subject
- partial body framing concentrates information
- asymmetrical balance with negative space
- center composition or near-symmetry for order, pressure, ritual, or icon feeling
- line directions from props, limbs, architecture, packaging edges, or shadows

## Stylized 3D/2D Animation

For high-end animated output, prefer controlled stylization:

- keep volume, light, material, and spatial depth
- add 2D aesthetic: exaggerated expression, hand-painted texture, soft color blocks, non-real proportions
- avoid toy-like smoothness, plastic highlights, and over-clean surfaces
