# Example storyboard prompts

Three canonical examples of the **storyboard-sheet → Seedance 2.0** workflow.

| File | Genre | Panels | Aspect | Notes |
|------|-------|--------|--------|-------|
| [porsche_storyboard_prompt.md](porsche_storyboard_prompt.md) | Luxury motorsport day-in-the-life | 15 | 16:9 | Detailed style + character blocks, Netflix commercial aesthetic |
| [lego_football_storyboard_prompt.md](lego_football_storyboard_prompt.md) | LEGO World Cup Final | 12 | 16:9 | "Strictly follow the sequence" anchor; color-coded teams |
| [fitness_lifestyle_storyboard_prompt.md](fitness_lifestyle_storyboard_prompt.md) | Athletic woman workout day | 12 | 9:16 | Tonal progression (cool → warm) baked into mood description |

## Pattern

All three follow the same structure:

1. **Opening style/mood sentence(s)** — describes the overall aesthetic, era, lighting, and reference vibes.
2. **Character / subject definition** — who's in it, what they look like.
3. **`VISUAL STYLE:`** block — 8-12 adjectives anchoring the look.
4. **`STORYBOARD PANELS:`** numbered list — `[Shot type] of [subject] [action], [lighting], [mood].`
5. **`LAYOUT:`** block — describes grid format for the storyboard image generator.
6. **`COLOR GRADING:`** block — sets the post-production tonal direction.
7. **`KEYWORDS:`** block — anchors for searchability and style consistency.

## How to use

```bash
# 1. Generate the storyboard image using nano-banano-pro or gpt-image-2
#    with the full prompt from the example file.
#    Save as e.g. ./storyboard.png

# 2. Animate it with Seedance 2.0 via Runware, using a near-identical
#    prompt and the storyboard as a reference image:
python ../bin/runware_generate.py "<condensed animated version of the prompt>" \
  --ref-image ./storyboard.png \
  --model full \
  --resolution 720p \
  --aspect 16:9 \
  --duration 15
```
